"""
Carga datos de EJEMPLO (ficticios, no reales) para poder desarrollar y probar
el dashboard mientras se valida el scraping real contra transparencia.gob.pe.

Todas las obras se guardan con es_ejemplo=1 y el prefijo "[DEMO]" en el
nombre para que nunca se puedan confundir con datos oficiales reales.

Uso: python -m app.seed_ejemplo
"""
import datetime as dt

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

AHORA = dt.datetime.utcnow().isoformat()

OBRAS_EJEMPLO = [
    {
        "nombre": "[DEMO] Mejoramiento de pistas y veredas - Urb. Ejemplo",
        "tipo": "pistas_veredas",
        "estado": "en_ejecucion",
        "monto_inversion": 2_500_000,
        "avance_pct": 45,
        "ubicacion": "Jesús María, Lima (ejemplo)",
        "lat": -12.0761,
        "lng": -77.0498,
        "imagen_url": None,
        "fuente_url": URL_INFOBRAS,
        "fuente_tipo": "infobras",
        "actualizado_en": AHORA,
    },
    {
        "nombre": "[DEMO] Renovación del Parque Ejemplo",
        "tipo": "parques",
        "estado": "concluida",
        "monto_inversion": 850_000,
        "avance_pct": 100,
        "ubicacion": "Jesús María, Lima (ejemplo)",
        "lat": -12.0729,
        "lng": -77.0472,
        "imagen_url": None,
        "fuente_url": URL_INFOBRAS,
        "fuente_tipo": "infobras",
        "actualizado_en": AHORA,
    },
    {
        "nombre": "[DEMO] Mejoramiento del sistema de agua potable - Sector Demo",
        "tipo": "saneamiento",
        "estado": "convocatoria",
        "monto_inversion": 4_200_000,
        "avance_pct": 0,
        "ubicacion": "Jesús María, Lima (ejemplo)",
        "lat": -12.0803,
        "lng": -77.0521,
        "imagen_url": None,
        "fuente_url": URL_PROYECTOS_INVERSION,
        "fuente_tipo": "proyecto_inversion",
        "actualizado_en": AHORA,
    },
    {
        "nombre": "[DEMO] Construcción de Centro Comunal Ejemplo",
        "tipo": "edificacion",
        "estado": "paralizada",
        "monto_inversion": 1_800_000,
        "avance_pct": 30,
        "ubicacion": "Jesús María, Lima (ejemplo)",
        "lat": -12.0775,
        "lng": -77.0445,
        "imagen_url": None,
        "fuente_url": URL_PROYECTOS_INVERSION,
        "fuente_tipo": "proyecto_inversion",
        "actualizado_en": AHORA,
    },
    {
        "nombre": "[DEMO] Mejoramiento de la Losa Deportiva Ejemplo",
        "tipo": "edificacion",
        "estado": "en_ejecucion",
        "monto_inversion": 650_000,
        "avance_pct": 60,
        "ubicacion": "Jesús María, Lima (ejemplo)",
        "lat": -12.0692,
        "lng": -77.0509,
        "imagen_url": None,
        "fuente_url": URL_INFOBRAS,
        "fuente_tipo": "infobras",
        "actualizado_en": AHORA,
    },
]


def run():
    init_db()
    replace_obras(OBRAS_EJEMPLO, es_ejemplo=True)
    set_meta("ultima_actualizacion", AHORA)
    set_meta("fuente_estado", "ejemplo")
    print(f"OK: {len(OBRAS_EJEMPLO)} obras de ejemplo cargadas.")


if __name__ == "__main__":
    run()
