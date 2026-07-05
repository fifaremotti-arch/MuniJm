"""API FastAPI para el dashboard de obras públicas de Jesús María."""
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from .db import get_conn, get_meta, init_db

app = FastAPI(title="Obras Públicas Jesús María API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

ID_ENTIDAD = 10061
FUENTES_OFICIALES = {
    "infobras": f"https://www.transparencia.gob.pe/reportes_directos/pep_transparencia_infoObras.aspx?id_entidad={ID_ENTIDAD}&id_tema=200&ver=1",
    "proyecto_inversion": f"https://www.transparencia.gob.pe/reportes_directos/pte_transparencia_pro_inv.aspx?id_entidad={ID_ENTIDAD}&id_tema=26&ver=1",
    "seace": "https://prodapp2.seace.gob.pe/seacebus-uiwd-pub/buscadorPublico/buscadorPublico.xhtml",
}


def _row_to_dict(row) -> dict:
    return {
        "id": row["id"],
        "nombre": row["nombre"],
        "tipo": row["tipo"],
        "estado": row["estado"],
        "monto_inversion": row["monto_inversion"],
        "avance_pct": row["avance_pct"],
        "ubicacion": row["ubicacion"],
        "lat": row["lat"],
        "lng": row["lng"],
        "imagen_url": row["imagen_url"],
        "fuente_url": row["fuente_url"] or FUENTES_OFICIALES.get(row["fuente_tipo"], FUENTES_OFICIALES["infobras"]),
        "fuente_tipo": row["fuente_tipo"],
        "es_ejemplo": bool(row["es_ejemplo"]),
        "actualizado_en": row["actualizado_en"],
    }


@app.get("/api/obras")
def listar_obras(estado: str | None = Query(default=None), q: str | None = Query(default=None)):
    sql = "SELECT * FROM obras WHERE 1=1"
    params: list = []
    if estado:
        sql += " AND estado = ?"
        params.append(estado)
    if q:
        sql += " AND nombre LIKE ?"
        params.append(f"%{q}%")
    sql += " ORDER BY id"
    with get_conn() as conn:
        rows = conn.execute(sql, params).fetchall()
    return [_row_to_dict(r) for r in rows]


@app.get("/api/resumen")
def resumen():
    with get_conn() as conn:
        rows = conn.execute("SELECT estado, monto_inversion FROM obras").fetchall()
    total_invertido = sum(r["monto_inversion"] or 0 for r in rows)
    por_estado: dict[str, int] = {}
    for r in rows:
        por_estado[r["estado"]] = por_estado.get(r["estado"], 0) + 1
    return {
        "total_invertido": total_invertido,
        "total_obras": len(rows),
        "por_estado": por_estado,
        "ultima_actualizacion": get_meta("ultima_actualizacion"),
        "fuente_estado": get_meta("fuente_estado", "pendiente"),
    }


@app.get("/api/meta")
def meta():
    return {
        "ultima_actualizacion": get_meta("ultima_actualizacion"),
        "fuente_estado": get_meta("fuente_estado", "pendiente"),
        "id_entidad": ID_ENTIDAD,
        "fuentes_oficiales": FUENTES_OFICIALES,
    }
