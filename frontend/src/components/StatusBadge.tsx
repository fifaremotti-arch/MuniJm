import type { EstadoObra } from '../types'
import { ESTADO_BADGE_CLASS, ESTADO_LABEL } from './constants'

export default function StatusBadge({ estado }: { estado: EstadoObra }) {
  return (
    <span className={`inline-flex items-center rounded-full px-2.5 py-1 text-xs font-medium ${ESTADO_BADGE_CLASS[estado]}`}>
      {ESTADO_LABEL[estado] ?? estado}
    </span>
  )
}
