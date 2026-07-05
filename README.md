# MuniJm — Obras Públicas de Jesús María

Dashboard ciudadano de obras públicas del distrito de Jesús María (Lima,
Perú), basado en el Portal de Transparencia del Estado Peruano
(`id_entidad=10061`).

## Estado del proyecto

- ✅ Backend (FastAPI + SQLite) funcionando, sirviendo `/api/obras`,
  `/api/resumen`, `/api/meta`.
- ✅ Frontend (React + Vite + Tailwind + Leaflet) funcionando, probado en
  navegador con datos de ejemplo.
- ⚠️ **Scraping real pendiente de validar.** El entorno donde se desarrolló
  este proyecto tiene bloqueado por política de red el acceso a
  `transparencia.gob.pe`, `contraloria.gob.pe` y `seace.gob.pe` (403 a nivel
  de proxy de salida), así que el scraper Playwright (`backend/app/scraper.py`)
  se escribió apuntando a las URLs reales y con selectores best-effort para
  el patrón típico de GridView de ASP.NET del Portal de Transparencia, pero
  **nunca se ejecutó contra las páginas reales**. La primera vez que corra en
  un entorno con acceso, hazlo con `--debug` y ajusta los selectores según lo
  que encuentres (ver sección "Ejecutar el scraper real").
- El dashboard arranca con **5 obras de ejemplo (ficticias)**, marcadas
  claramente como `[DEMO]` y con un banner de aviso en la UI, para poder
  desarrollar y probar mientras se valida el scraping.

## Fuentes oficiales usadas

- InfObras (Jesús María): `https://www.transparencia.gob.pe/reportes_directos/pep_transparencia_infoObras.aspx?id_entidad=10061&id_tema=200&ver=1`
- Proyectos de Inversión Pública (Jesús María): `https://www.transparencia.gob.pe/reportes_directos/pte_transparencia_pro_inv.aspx?id_entidad=10061&id_tema=26&ver=1`
- Buscador ciudadano INFOBRAS (Contraloría): `https://apps.contraloria.gob.pe/ciudadano/wfm_mapa2.aspx`
- SEACE: `https://prodapp2.seace.gob.pe/seacebus-uiwd-pub/buscadorPublico/buscadorPublico.xhtml`

## Estructura

```
backend/
  app/
    db.py            # esquema SQLite (tabla obras + meta) y helpers
    main.py          # API FastAPI
    scraper.py        # scraper Playwright (real, pendiente de validar)
    seed_ejemplo.py   # carga 5 obras de ejemplo/demo
    import_csv.py     # importador CSV manual (respaldo)
  data/
    obras.db          # se crea al correr cualquiera de los scripts
    plantilla_obras.csv
    debug/            # HTML/screenshots que genera `scraper.py --debug`
frontend/
  src/
    App.tsx
    api.ts / types.ts
    components/       # SummaryBar, FilterBar, ObraCard, ObraPlaceholder,
                       # StatusBadge, MapView (Leaflet)
```

## Cómo correrlo

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m app.seed_ejemplo      # carga datos de ejemplo (o usa import_csv.py)
uvicorn app.main:app --port 8811 --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

El dev server de Vite ya tiene configurado un proxy de `/api` hacia
`http://127.0.0.1:8811` (ver `vite.config.ts`).

## Ejecutar el scraper real

Solo funciona en un entorno con acceso de red a `*.gob.pe`:

```bash
cd backend
pip install playwright && playwright install chromium
python -m app.scraper --debug   # vuelca HTML/screenshots en data/debug/
```

Revisa `data/debug/*.html` y `*.png` para confirmar la estructura real de la
tabla (probablemente dentro de un `<iframe>`) y ajusta
`extraer_tabla_generica()` / `mapear_fila_a_obra()` en `app/scraper.py` si
los nombres de columna no calzan con las keywords ya definidas ahí.

## Respaldo manual por CSV

Si el scraping resulta muy inestable, se puede cargar manualmente una
planilla con el mismo esquema que usa la base:

```bash
cd backend
cp data/plantilla_obras.csv data/mis_obras.csv   # editar con datos reales
python -m app.import_csv data/mis_obras.csv
```

Columnas: `nombre,tipo,estado,monto_inversion,avance_pct,ubicacion,lat,lng,imagen_url,fuente_url,fuente_tipo`

- `tipo`: `pistas_veredas` | `parques` | `saneamiento` | `edificacion` | `otro`
- `estado`: `convocatoria` | `en_ejecucion` | `concluida` | `paralizada`
