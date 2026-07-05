"""Esquema y helpers de SQLite para el dashboard de obras públicas de Jesús María."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "obras.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS obras (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    tipo TEXT NOT NULL DEFAULT 'otro',
    estado TEXT NOT NULL DEFAULT 'convocatoria',
    monto_inversion REAL,
    avance_pct REAL,
    ubicacion TEXT,
    lat REAL,
    lng REAL,
    imagen_url TEXT,
    fuente_url TEXT,
    fuente_tipo TEXT,
    es_ejemplo INTEGER NOT NULL DEFAULT 0,
    actualizado_en TEXT
);

CREATE TABLE IF NOT EXISTS meta (
    clave TEXT PRIMARY KEY,
    valor TEXT
);
"""

ESTADOS_VALIDOS = {"convocatoria", "en_ejecucion", "concluida", "paralizada"}
TIPOS_VALIDOS = {"pistas_veredas", "parques", "saneamiento", "edificacion", "otro"}


@contextmanager
def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_conn() as conn:
        conn.executescript(SCHEMA)


def set_meta(clave: str, valor: str):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO meta (clave, valor) VALUES (?, ?) "
            "ON CONFLICT(clave) DO UPDATE SET valor = excluded.valor",
            (clave, valor),
        )


def get_meta(clave: str, default=None):
    with get_conn() as conn:
        row = conn.execute("SELECT valor FROM meta WHERE clave = ?", (clave,)).fetchone()
        return row["valor"] if row else default


def replace_obras(obras: list[dict], es_ejemplo: bool = False):
    """Reemplaza el contenido de la tabla obras (usado por seed/import/scraper)."""
    with get_conn() as conn:
        conn.execute("DELETE FROM obras WHERE es_ejemplo = ?", (1 if es_ejemplo else 0,))
        for o in obras:
            conn.execute(
                """
                INSERT INTO obras
                    (nombre, tipo, estado, monto_inversion, avance_pct, ubicacion,
                     lat, lng, imagen_url, fuente_url, fuente_tipo, es_ejemplo, actualizado_en)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    o["nombre"],
                    o.get("tipo", "otro"),
                    o.get("estado", "convocatoria"),
                    o.get("monto_inversion"),
                    o.get("avance_pct"),
                    o.get("ubicacion"),
                    o.get("lat"),
                    o.get("lng"),
                    o.get("imagen_url"),
                    o.get("fuente_url"),
                    o.get("fuente_tipo"),
                    1 if es_ejemplo else 0,
                    o.get("actualizado_en"),
                ),
            )
