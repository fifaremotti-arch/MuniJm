import type { EstadoObra } from '../types'
import { ESTADO_LABEL } from './constants'

const ESTADOS: EstadoObra[] = ['convocatoria', 'en_ejecucion', 'concluida', 'paralizada']

export default function FilterBar({
  estado,
  onEstadoChange,
  q,
  onQChange,
}: {
  estado: EstadoObra | ''
  onEstadoChange: (v: EstadoObra | '') => void
  q: string
  onQChange: (v: string) => void
}) {
  return (
    <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
      <div className="flex flex-wrap gap-2">
        <button
          onClick={() => onEstadoChange('')}
          className={`rounded-full px-3 py-1.5 text-sm font-medium transition ${
            estado === ''
              ? 'bg-indigo-600 text-white'
              : 'bg-neutral-100 text-neutral-700 hover:bg-neutral-200 dark:bg-neutral-800 dark:text-neutral-300 dark:hover:bg-neutral-700'
          }`}
        >
          Todos
        </button>
        {ESTADOS.map((e) => (
          <button
            key={e}
            onClick={() => onEstadoChange(e)}
            className={`rounded-full px-3 py-1.5 text-sm font-medium transition ${
              estado === e
                ? 'bg-indigo-600 text-white'
                : 'bg-neutral-100 text-neutral-700 hover:bg-neutral-200 dark:bg-neutral-800 dark:text-neutral-300 dark:hover:bg-neutral-700'
            }`}
          >
            {ESTADO_LABEL[e]}
          </button>
        ))}
      </div>

      <input
        value={q}
        onChange={(e) => onQChange(e.target.value)}
        placeholder="Buscar obra por nombre..."
        className="w-full rounded-lg border border-black/10 bg-white px-3 py-2 text-sm text-neutral-900 placeholder:text-neutral-400 focus:border-indigo-500 focus:outline-none dark:border-white/10 dark:bg-neutral-900 dark:text-neutral-100 sm:w-72"
      />
    </div>
  )
}
