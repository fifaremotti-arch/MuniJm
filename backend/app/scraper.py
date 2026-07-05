"""
Scraper Playwright para las obras públicas de la Municipalidad Distrital de
Jesús María (id_entidad=10061) en el Portal de Transparencia del Estado Peruano.

IMPORTANTE — estado de esta implementación:
Las páginas objetivo (transparencia.gob.pe, contraloria.gob.pe, seace.gob.pe)
NO pudieron inspeccionarse en vivo durante el desarrollo porque el entorno de
build tenía bloqueado por política de red el egress a dominios *.gob.pe
(403 a nivel de proxy de salida). Por lo tanto los selectores CSS de abajo son
la mejor aproximación posible para páginas ASP.NET WebForms típicas del
Portal de Transparencia (GridView renderizado dentro de un <iframe>), pero
DEBEN verificarse y ajustarse la primera vez que este script corra en un
entorno con acceso real, usando `--debug` (ver más abajo).

Uso:
    python -m app.scraper                  # scrapea y guarda en SQLite
    python -m app.scraper --debug          # además vuelca HTML + screenshot
                                            # de cada página en backend/data/debug/
                                            # para poder ajustar los selectores

Requiere: pip install playwright && playwright install chromium
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

from .db import init_db, replace_obras, set_meta

ID_ENTIDAD = 10061

URL_INFOBRAS = (
    "https://www.transparencia.gob.pe/reportes_directos/"
    f"pep_transparencia_infoObras.aspx?id_entidad={ID_ENTIDAD}&id_tema=200&ver=1"
)
URL_PROYECTOS_INVERSION = (
    "https://www.transparencia.gob.pe/reportes_directos/"
    f"pte_transparencia_pro_inv.aspx?id_entidad={ID_ENTIDAD}&id_tema=26&ver=1"
)
URL_CONTRALORIA_MAPA = "https://apps.contraloria.gob.pe/ciudadano/wfm_mapa2.aspx"

DEBUG_DIR = Path(__file__).resolve().parent.parent / "data" / "debug"

# Palabras clave para inferir el "tipo" de obra a partir del nombre, usadas
# para elegir el ícono/placeholder correcto en el frontend.
TIPO_KEYWORDS = {
    "saneamiento": ["agua", "alcantarillado", "saneamiento", "desague", "desagüe"],
    "pistas_veredas": ["pista", "vereda", "vial", "berma", "calzada"],
    "parques": ["parque", "jardin", "jardín", "area verde", "área verde", "recreacion", "recreación"],
    "edificacion": ["local", "edificio", "centro", "losa", "coliseo", "mercado", "institucion educativa", "colegio"],
}

ESTADO_KEYWORDS = {
    "en_ejecucion": ["ejecucion", "ejecución", "en proceso"],
    "concluida": ["concluid", "culminad", "finalizad", "entregad"],
    "paralizada": ["paraliz", "suspendid"],
    "convocatoria": ["convocatoria", "buena pro", "proceso de seleccion", "proceso de selección"],
}


def inferir_tipo(nombre: str) -> str:
    n = nombre.lower()
    for tipo, palabras in TIPO_KEYWORDS.items():
        if any(p in n for p in palabras):
            return tipo
    return "otro"


def inferir_estado(texto: str) -> str:
    t = texto.lower()
    for estado, palabras in ESTADO_KEYWORDS.items():
        if any(p in t for p in palabras):
            return estado
    return "convocatoria"


def parse_monto(texto: str) -> float | None:
    if not texto:
        return None
    limpio = re.sub(r"[^\d.,]", "", texto)
    limpio = limpio.replace(",", "")
    try:
        return float(limpio)
    except ValueError:
        return None


def _dump_debug(page: Page, nombre: str):
    DEBUG_DIR.mkdir(parents=True, exist_ok=True)
    (DEBUG_DIR / f"{nombre}.html").write_text(page.content(), encoding="utf-8")
    page.screenshot(path=str(DEBUG_DIR / f"{nombre}.png"), full_page=True)
    for i, frame in enumerate(page.frames):
        try:
            (DEBUG_DIR / f"{nombre}_frame{i}.html").write_text(frame.content(), encoding="utf-8")
        except Exception:
            pass


def _find_data_frame(page: Page) -> Page:
    """El Portal de Transparencia suele incrustar el reporte en un <iframe>."""
    for frame in page.frames:
        if frame != page.main_frame:
            return frame  # type: ignore[return-value]
    return page


def extraer_tabla_generica(frame, debug: bool = False) -> list[dict]:
    """
    Busca la primera tabla con pinta de GridView de ASP.NET (table con filas
    <tr> y celdas <td>) y la convierte en una lista de dicts usando la fila
    de cabecera como keys. Best-effort: verificar con --debug en un entorno
    con acceso real y ajustar el selector si la estructura difiere.
    """
    tablas = frame.locator("table").all()
    for tabla in tablas:
        filas = tabla.locator("tr")
        n_filas = filas.count()
        if n_filas < 2:
            continue
        cabecera = [c.strip() for c in filas.nth(0).locator("th, td").all_inner_texts()]
        if not cabecera or all(not c for c in cabecera):
            continue
        resultados = []
        for i in range(1, n_filas):
            celdas = filas.nth(i).locator("td").all_inner_texts()
            if not celdas:
                continue
            fila_dict = {cabecera[j]: celdas[j].strip() for j in range(min(len(cabecera), len(celdas)))}
            if any(fila_dict.values()):
                resultados.append(fila_dict)
        if resultados:
            return resultados
    return []


def mapear_fila_a_obra(fila: dict, fuente_tipo: str) -> dict | None:
    """Convierte una fila cruda extraída de la tabla al esquema interno de obras."""
    nombre = None
    monto = None
    estado_txt = ""
    avance = None
    for clave, valor in fila.items():
        ck = clave.lower()
        if not nombre and any(k in ck for k in ["obra", "proyecto", "denominacion", "denominación", "descripcion", "descripción"]):
            nombre = valor
        if any(k in ck for k in ["monto", "inversion", "inversión", "presupuesto", "costo"]):
            monto = parse_monto(valor)
        if any(k in ck for k in ["estado", "situacion", "situación"]):
            estado_txt = valor
        if any(k in ck for k in ["avance", "%", "porcentaje"]):
            try:
                avance = float(re.sub(r"[^\d.]", "", valor) or 0)
            except ValueError:
                avance = None
    if not nombre:
        return None
    return {
        "nombre": nombre,
        "tipo": inferir_tipo(nombre),
        "estado": inferir_estado(estado_txt or nombre),
        "monto_inversion": monto,
        "avance_pct": avance,
        "ubicacion": "Jesús María, Lima",
        "lat": None,
        "lng": None,
        "imagen_url": None,
        "fuente_url": URL_INFOBRAS if fuente_tipo == "infobras" else URL_PROYECTOS_INVERSION,
        "fuente_tipo": fuente_tipo,
        "actualizado_en": dt.datetime.utcnow().isoformat(),
    }


def scrape_url(page: Page, url: str, fuente_tipo: str, debug: bool = False) -> list[dict]:
    page.goto(url, wait_until="networkidle", timeout=45000)
    page.wait_for_timeout(2000)
    if debug:
        _dump_debug(page, fuente_tipo)
    frame = _find_data_frame(page)
    filas = extraer_tabla_generica(frame, debug=debug)
    obras = [mapear_fila_a_obra(f, fuente_tipo) for f in filas]
    return [o for o in obras if o]


def run(debug: bool = False) -> int:
    init_db()
    obras: list[dict] = []
    errores: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for url, fuente_tipo in [
            (URL_INFOBRAS, "infobras"),
            (URL_PROYECTOS_INVERSION, "proyecto_inversion"),
        ]:
            try:
                obras.extend(scrape_url(page, url, fuente_tipo, debug=debug))
            except Exception as e:
                errores.append(f"{fuente_tipo}: {e}")
        browser.close()

    if obras:
        replace_obras(obras, es_ejemplo=False)
        set_meta("ultima_actualizacion", dt.datetime.utcnow().isoformat())
        set_meta("fuente_estado", "ok")
        print(f"OK: {len(obras)} obras guardadas.")
        return 0

    set_meta("fuente_estado", "error")
    set_meta("ultimo_error", "; ".join(errores) or "sin filas detectadas")
    print("No se pudo extraer ninguna obra.", file=sys.stderr)
    for e in errores:
        print(f"  - {e}", file=sys.stderr)
    print(
        "Revisa backend/data/debug/*.html y *.png (corre con --debug) para "
        "ajustar los selectores en extraer_tabla_generica().",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--debug", action="store_true", help="Vuelca HTML/screenshot de cada página para depurar selectores")
    args = parser.parse_args()
    sys.exit(run(debug=args.debug))
