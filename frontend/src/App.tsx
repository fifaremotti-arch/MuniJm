import { useEffect, useMemo, useState } from 'react'
import { fetchObras, fetchResumen } from './api'
import FilterBar from './components/FilterBar'
import MapView from './components/MapView'
import ObraCard from './components/ObraCard'
import SummaryBar from './components/SummaryBar'
import type { EstadoObra, Obra, Resumen } from './types'

export default function App() {
  const [obras, setObras] = useState<Obra[]>([])
  const [resumen, setResumen] = useState<Resumen | null>(null)
  const [estado, setEstado] = useState<EstadoObra | ''>('')
  const [q, setQ] = useState('')
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let cancelado = false
    setCargando(true)
    Promise.all([fetchObras({ estado: estado || undefined, q: q || undefined }), fetchResumen()])
      .then(([obrasRes, resumenRes]) => {
        if (cancelado) return
        setObras(obrasRes)
        setResumen(resumenRes)
        setError(null)
      })
      .catch((e) => !cancelado && setError(e.message))
      .finally(() => !cancelado && setCargando(false))
    return () => {
      cancelado = true
    }
  }, [estado, q])

  const esDemo = useMemo(() => obras.some((o) => o.es_ejemplo), [obras])

  return (
    <div className="min-h-screen bg-neutral-50 text-neutral-900 dark:bg-neutral-950 dark:text-neutral-100">
      <header className="border-b border-black/10 bg-white dark:border-white/10 dark:bg-neutral-900">
        <div className="mx-auto max-w-6xl px-4 py-5">
          <h1 className="text-xl font-bold">Obras Públicas · Jesús María</h1>
          <p className="text-sm text-neutral-500 dark:text-neutral-400">
            Dashboard ciudadano de obras del distrito, basado en el Portal de Transparencia del Estado Peruano.
          </p>
        </div>
      </header>

      <main className="mx-auto max-w-6xl space-y-6 px-4 py-6">
        {esDemo && (
          <div className="rounded-lg border border-amber-300 bg-amber-50 px-4 py-2 text-sm text-amber-800 dark:border-amber-700 dark:bg-amber-900/30 dark:text-amber-300">
            Estás viendo <strong>datos de ejemplo (ficticios)</strong>, cargados mientras se valida la conexión con la
            fuente oficial. Corre el scraper (<code>python -m app.scraper</code>) o importa un CSV real para reemplazarlos.
          </div>
        )}

        {error && (
          <div className="rounded-lg border border-rose-300 bg-rose-50 px-4 py-2 text-sm text-rose-800 dark:border-rose-700 dark:bg-rose-900/30 dark:text-rose-300">
            {error}. ¿Está corriendo el backend (uvicorn) en el puerto 8811?
          </div>
        )}

        {resumen && <SummaryBar resumen={resumen} />}

        <FilterBar estado={estado} onEstadoChange={setEstado} q={q} onQChange={setQ} />

        {cargando ? (
          <div className="py-16 text-center text-sm text-neutral-500 dark:text-neutral-400">Cargando obras...</div>
        ) : obras.length === 0 ? (
          <div className="py-16 text-center text-sm text-neutral-500 dark:text-neutral-400">
            No se encontraron obras con esos filtros.
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {obras.map((o) => (
              <ObraCard key={o.id} obra={o} />
            ))}
          </div>
        )}

        <section>
          <h2 className="mb-3 text-lg font-semibold">Ubicación de obras</h2>
          <MapView obras={obras} />
        </section>
      </main>

      <footer className="border-t border-black/10 px-4 py-6 text-center text-xs text-neutral-500 dark:border-white/10 dark:text-neutral-400">
        Datos referenciales de la Municipalidad Distrital de Jesús María (id_entidad 10061) vía transparencia.gob.pe.
      </footer>
    </div>
  )
}
