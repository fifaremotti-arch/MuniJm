import type { EstadoObra, TipoObra } from '../types'

export const ESTADO_LABEL: Record<EstadoObra, string> = {
  convocatoria: 'Convocatoria',
  en_ejecucion: 'En ejecución',
  concluida: 'Concluida',
  paralizada: 'Paralizada',
}

export const ESTADO_BADGE_CLASS: Record<EstadoObra, string> = {
  convocatoria: 'bg-sky-100 text-sky-800 dark:bg-sky-900/40 dark:text-sky-300',
  en_ejecucion: 'bg-amber-100 text-amber-800 dark:bg-amber-900/40 dark:text-amber-300',
  concluida: 'bg-emerald-100 text-emerald-800 dark:bg-emerald-900/40 dark:text-emerald-300',
  paralizada: 'bg-rose-100 text-rose-800 dark:bg-rose-900/40 dark:text-rose-300',
}

export const ESTADO_DOT_CLASS: Record<EstadoObra, string> = {
  convocatoria: 'bg-sky-500',
  en_ejecucion: 'bg-amber-500',
  concluida: 'bg-emerald-500',
  paralizada: 'bg-rose-500',
}

export const TIPO_LABEL: Record<TipoObra, string> = {
  pistas_veredas: 'Pistas y veredas',
  parques: 'Parques y áreas verdes',
  saneamiento: 'Saneamiento',
  edificacion: 'Edificación',
  otro: 'Otro',
}

export const FUENTE_LABEL: Record<string, string> = {
  infobras: 'InfObras - Portal de Transparencia',
  proyecto_inversion: 'Proyectos de Inversión Pública',
  seace: 'SEACE',
}
