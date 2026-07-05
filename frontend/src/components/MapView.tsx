import L from 'leaflet'
import iconRetinaUrl from 'leaflet/dist/images/marker-icon-2x.png'
import iconUrl from 'leaflet/dist/images/marker-icon.png'
import shadowUrl from 'leaflet/dist/images/marker-shadow.png'
import { MapContainer, Marker, Popup, TileLayer } from 'react-leaflet'
import type { Obra } from '../types'
import { ESTADO_LABEL, TIPO_LABEL } from './constants'

// react-leaflet no resuelve bien las rutas de íconos por defecto con bundlers;
// se sobreescriben explícitamente con los assets empaquetados por Vite.
L.Icon.Default.mergeOptions({
  iconRetinaUrl,
  iconUrl,
  shadowUrl,
})

const CENTRO_JESUS_MARIA: [number, number] = [-12.0761, -77.0498]

export default function MapView({ obras }: { obras: Obra[] }) {
  const conCoordenadas = obras.filter((o) => o.lat != null && o.lng != null)

  if (conCoordenadas.length === 0) {
    return (
      <div className="flex h-72 items-center justify-center rounded-xl border border-black/10 bg-neutral-50 text-sm text-neutral-500 dark:border-white/10 dark:bg-neutral-900 dark:text-neutral-400">
        Ninguna obra tiene coordenadas cargadas todavía.
      </div>
    )
  }

  return (
    <div className="h-96 overflow-hidden rounded-xl border border-black/10 dark:border-white/10">
      <MapContainer center={CENTRO_JESUS_MARIA} zoom={15} className="h-full w-full">
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        {conCoordenadas.map((o) => (
          <Marker key={o.id} position={[o.lat as number, o.lng as number]}>
            <Popup>
              <div className="text-sm">
                <div className="font-semibold">{o.nombre}</div>
                <div>{ESTADO_LABEL[o.estado]} · {TIPO_LABEL[o.tipo]}</div>
              </div>
            </Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  )
}
