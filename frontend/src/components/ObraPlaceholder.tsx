import type { TipoObra } from '../types'

const STYLES: Record<TipoObra, { bg: string; fg: string }> = {
  pistas_veredas: { bg: 'fill-slate-200 dark:fill-slate-700', fg: 'stroke-slate-500 dark:stroke-slate-300' },
  parques: { bg: 'fill-emerald-100 dark:fill-emerald-900', fg: 'stroke-emerald-600 dark:stroke-emerald-300' },
  saneamiento: { bg: 'fill-cyan-100 dark:fill-cyan-900', fg: 'stroke-cyan-600 dark:stroke-cyan-300' },
  edificacion: { bg: 'fill-amber-100 dark:fill-amber-900', fg: 'stroke-amber-600 dark:stroke-amber-300' },
  otro: { bg: 'fill-violet-100 dark:fill-violet-900', fg: 'stroke-violet-600 dark:stroke-violet-300' },
}

function Icono({ tipo, className }: { tipo: TipoObra; className: string }) {
  switch (tipo) {
    case 'pistas_veredas':
      return (
        <g className={className} fill="none" strokeWidth="2.5" strokeLinecap="round">
          <path d="M20 68 L52 20 L84 68 Z" />
          <path d="M40 68 L52 40 L64 68" strokeDasharray="4 5" />
        </g>
      )
    case 'parques':
      return (
        <g className={className} fill="none" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
          <path d="M52 30a16 16 0 1 1 -16 16 16 16 0 0 1 16 -16z" />
          <path d="M52 30a16 16 0 1 1 16 16" />
          <line x1="52" y1="62" x2="52" y2="80" />
        </g>
      )
    case 'saneamiento':
      return (
        <g className={className} fill="none" strokeWidth="2.5" strokeLinecap="round">
          <path d="M52 22c12 14 18 24 18 33a18 18 0 1 1 -36 0c0 -9 6 -19 18 -33z" />
        </g>
      )
    case 'edificacion':
      return (
        <g className={className} fill="none" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
          <rect x="28" y="30" width="48" height="42" />
          <line x1="38" y1="40" x2="38" y2="48" />
          <line x1="52" y1="40" x2="52" y2="48" />
          <line x1="66" y1="40" x2="66" y2="48" />
          <line x1="38" y1="56" x2="38" y2="64" />
          <line x1="66" y1="56" x2="66" y2="64" />
          <rect x="47" y="56" width="10" height="16" />
        </g>
      )
    default:
      return (
        <g className={className} fill="none" strokeWidth="2.5" strokeLinecap="round">
          <circle cx="52" cy="50" r="24" />
          <line x1="52" y1="42" x2="52" y2="58" />
          <line x1="44" y1="50" x2="60" y2="50" />
        </g>
      )
  }
}

export default function ObraPlaceholder({ tipo }: { tipo: TipoObra }) {
  const s = STYLES[tipo] ?? STYLES.otro
  return (
    <svg viewBox="0 0 104 100" className="h-full w-full">
      <rect x="0" y="0" width="104" height="100" className={s.bg} />
      <Icono tipo={tipo} className={s.fg} />
    </svg>
  )
}
