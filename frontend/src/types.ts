export type TipoObra = 'pistas_veredas' | 'parques' | 'saneamiento' | 'edificacion' | 'otro'
export type EstadoObra = 'convocatoria' | 'en_ejecucion' | 'concluida' | 'paralizada'

export interface Obra {
  id: number
  nombre: string
  tipo: TipoObra
  estado: EstadoObra
  monto_inversion: number | null
  avance_pct: number | null
  ubicacion: string | null
  lat: number | null
  lng: number | null
  imagen_url: string | null
  fuente_url: string
  fuente_tipo: string | null
  es_ejemplo: boolean
  actualizado_en: string | null
}

export interface Resumen {
  total_invertido: number
  total_obras: number
  por_estado: Partial<Record<EstadoObra, number>>
  ultima_actualizacion: string | null
  fuente_estado: string
}
