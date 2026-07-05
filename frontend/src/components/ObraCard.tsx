import type { Obra } from '../types'
import { FUENTE_LABEL, TIPO_LABEL } from './constants'
import ObraPlaceholder from './ObraPlaceholder'
import StatusBadge from './StatusBadge'

const formatoSoles = new Intl.NumberFormat('es-PE', {
  style: 'currency',
  currency: 'PEN',
  maximumFractionDigits: 0,
})

export default function ObraCard({ obra }: { obra: Obra }) {
  return (
    <div className="flex flex-col overflow-hidden rounded-xl border border-black/10 bg-white shadow-sm transition hover:shadow-md dark:border-white/10 dark:bg-neutral-900">
      <div className="relative h-36 w-full bg-neutral-100 dark:bg-neutral-800">
        {obra.imagen_url ? (
          <img src={obra.imagen_url} alt={obra.nombre} className="h-full w-full object-cover" />
        ) : (
          <ObraPlaceholder tipo={obra.tipo} />
        )}
        {obra.es_ejemplo && (
          <span className="absolute left-2 top-2 rounded bg-black/70 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-white">
            Ejemplo / demo
          </span>
        )}
      </div>

      <div className="flex flex-1 flex-col gap-2 p-4">
        <div className="flex items-start justify-between gap-2">
          <h3 className="text-sm font-semibold leading-snug text-neutral-900 dark:text-neutral-100">{obra.nombre}</h3>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <StatusBadge estado={obra.estado} />
          <span className="text-xs text-neutral-500 dark:text-neutral-400">{TIPO_LABEL[obra.tipo] ?? obra.tipo}</span>
        </div>

        <div className="mt-1 text-lg font-bold text-neutral-900 dark:text-neutral-100">
          {obra.monto_inversion != null ? formatoSoles.format(obra.monto_inversion) : 'Monto no disponible'}
        </div>

        {obra.avance_pct != null && (
          <div>
            <div className="mb-1 flex justify-between text-xs text-neutral-500 dark:text-neutral-400">
              <span>Avance de obra</span>
              <span>{obra.avance_pct}%</span>
            </div>
            <div className="h-1.5 w-full overflow-hidden rounded-full bg-neutral-200 dark:bg-neutral-700">
              <div
                className="h-full rounded-full bg-indigo-500"
                style={{ width: `${Math.min(100, Math.max(0, obra.avance_pct))}%` }}
              />
            </div>
          </div>
        )}

        {obra.ubicacion && <div className="text-xs text-neutral-500 dark:text-neutral-400">📍 {obra.ubicacion}</div>}

        <div className="mt-auto pt-2">
          <a
            href={obra.fuente_url}
            target="_blank"
            rel="noreferrer"
            className="inline-flex w-full items-center justify-center rounded-lg border border-indigo-500 px-3 py-2 text-xs font-medium text-indigo-600 transition hover:bg-indigo-500 hover:text-white dark:text-indigo-400"
          >
            Ver fuente oficial{obra.fuente_tipo ? ` (${FUENTE_LABEL[obra.fuente_tipo] ?? obra.fuente_tipo})` : ''}
          </a>
        </div>
      </div>
    </div>
  )
}
