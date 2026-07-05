import type { Resumen } from '../types'
import { ESTADO_DOT_CLASS, ESTADO_LABEL } from './constants'

const formatoSoles = new Intl.NumberFormat('es-PE', {
  style: 'currency',
  currency: 'PEN',
  maximumFractionDigits: 0,
})

export default function SummaryBar({ resumen }: { resumen: Resumen }) {
  const estados = Object.entries(resumen.por_estado) as [keyof typeof ESTADO_LABEL, number][]

  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <div className="rounded-xl border border-black/10 bg-white p-4 dark:border-white/10 dark:bg-neutral-900">
        <div className="text-xs uppercase tracking-wide text-neutral-500 dark:text-neutral-400">Total invertido</div>
        <div className="mt-1 text-2xl font-bold text-neutral-900 dark:text-neutral-100">
          {formatoSoles.format(resumen.total_invertido)}
        </div>
        <div className="mt-1 text-xs text-neutral-500 dark:text-neutral-400">{resumen.total_obras} obras registradas</div>
      </div>

      <div className="rounded-xl border border-black/10 bg-white p-4 dark:border-white/10 dark:bg-neutral-900 sm:col-span-1">
        <div className="text-xs uppercase tracking-wide text-neutral-500 dark:text-neutral-400">Obras por estado</div>
        <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1">
          {estados.map(([estado, n]) => (
            <div key={estado} className="flex items-center gap-1.5 text-sm text-neutral-700 dark:text-neutral-300">
              <span className={`h-2 w-2 rounded-full ${ESTADO_DOT_CLASS[estado]}`} />
              {ESTADO_LABEL[estado] ?? estado}: <span className="font-semibold">{n}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="rounded-xl border border-black/10 bg-white p-4 dark:border-white/10 dark:bg-neutral-900">
        <div className="text-xs uppercase tracking-wide text-neutral-500 dark:text-neutral-400">Última actualización</div>
        <div className="mt-1 text-sm text-neutral-700 dark:text-neutral-300">
          {resumen.ultima_actualizacion ? new Date(resumen.ultima_actualizacion).toLocaleString('es-PE') : 'Sin datos aún'}
        </div>
        <div className="mt-1 text-xs text-neutral-500 dark:text-neutral-400">
          Fuente: {resumen.fuente_estado === 'ejemplo' ? 'datos de ejemplo (demo)' : resumen.fuente_estado}
        </div>
      </div>
    </div>
  )
}
