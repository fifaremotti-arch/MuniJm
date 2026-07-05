"""
Importador CSV de respaldo. Úsalo cuando el scraping automático no sea viable:
carga a mano una planilla con las obras y reemplaza los datos reales (no los
de ejemplo) en la base.

Uso: python -m app.import_csv ruta/al/archivo.csv

Columnas esperadas (ver data/plantilla_obras.csv):
nombre,tipo,estado,monto_inversion,avance_pct,ubicacion,lat,lng,imagen_url,fuente_url,fuente_tipo
"""
import csv
import datetime as dt
import sys
from pathlib import Path

from .db import ESTADOS_VALIDOS, TIPOS_VALIDOS, init_db, replace_obras, set_meta


def _float_or_none(v: str):
    v = (v or "").strip()
    if not v:
        return None
    try:
        return float(v)
    except ValueError:
        return None


def cargar(csv_path: str) -> list[dict]:
    obras = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tipo = (row.get("tipo") or "otro").strip()
            estado = (row.get("estado") or "convocatoria").strip()
            obras.append(
                {
                    "nombre": row["nombre"].strip(),
                    "tipo": tipo if tipo in TIPOS_VALIDOS else "otro",
                    "estado": estado if estado in ESTADOS_VALIDOS else "convocatoria",
                    "monto_inversion": _float_or_none(row.get("monto_inversion")),
                    "avance_pct": _float_or_none(row.get("avance_pct")),
                    "ubicacion": (row.get("ubicacion") or "").strip() or None,
                    "lat": _float_or_none(row.get("lat")),
                    "lng": _float_or_none(row.get("lng")),
                    "imagen_url": (row.get("imagen_url") or "").strip() or None,
                    "fuente_url": (row.get("fuente_url") or "").strip() or None,
                    "fuente_tipo": (row.get("fuente_tipo") or "").strip() or None,
                    "actualizado_en": dt.datetime.utcnow().isoformat(),
                }
            )
    return obras


def run(csv_path: str):
    init_db()
    obras = cargar(csv_path)
    if not obras:
        print("El CSV no tiene filas.", file=sys.stderr)
        sys.exit(1)
    replace_obras(obras, es_ejemplo=False)
    set_meta("ultima_actualizacion", dt.datetime.utcnow().isoformat())
    set_meta("fuente_estado", "csv_manual")
    print(f"OK: {len(obras)} obras importadas desde {csv_path}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python -m app.import_csv ruta/al/archivo.csv", file=sys.stderr)
        sys.exit(1)
    run(sys.argv[1])
