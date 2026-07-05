import type { Obra, Resumen } from './types'

export async function fetchObras(params: { estado?: string; q?: string } = {}): Promise<Obra[]> {
  const usp = new URLSearchParams()
  if (params.estado) usp.set('estado', params.estado)
  if (params.q) usp.set('q', params.q)
  const res = await fetch(`/api/obras?${usp.toString()}`)
  if (!res.ok) throw new Error('No se pudo cargar la lista de obras')
  return res.json()
}

export async function fetchResumen(): Promise<Resumen> {
  const res = await fetch('/api/resumen')
  if (!res.ok) throw new Error('No se pudo cargar el resumen')
  return res.json()
}
