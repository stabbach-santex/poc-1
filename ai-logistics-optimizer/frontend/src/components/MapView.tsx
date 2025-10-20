/**
 * MapView Component
 * Mapa interactivo con Leaflet que muestra rutas y clusters
 */

import React, { useEffect, useRef } from 'react';
import { MapContainer, TileLayer, Polyline, Marker, Popup, useMap } from 'react-leaflet';
import L from 'leaflet';
import { Route, Cluster } from '../services/api';
import '../styles/MapView.css';

// Fix para iconos de Leaflet en Vite
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png';
import markerIcon from 'leaflet/dist/images/marker-icon.png';
import markerShadow from 'leaflet/dist/images/marker-shadow.png';

delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconUrl: markerIcon,
  iconRetinaUrl: markerIcon2x,
  shadowUrl: markerShadow,
});

interface MapViewProps {
  routes: Route[];
  clusters: Cluster[];
  onClusterClick?: (cluster: Cluster) => void;
}

// Componente para ajustar el mapa a los bounds
const MapBounds: React.FC<{ routes: Route[]; clusters: Cluster[] }> = ({ routes, clusters }) => {
  const map = useMap();

  useEffect(() => {
    if (routes.length === 0 && clusters.length === 0) return;

    const bounds = L.latLngBounds([]);

    // Agregar rutas a los bounds
    routes.forEach(route => {
      const originLat = route.origen_lat || route.origin_lat;
      const originLon = route.origen_lon || route.origin_lon;
      const destLat = route.destino_lat || route.destination_lat;
      const destLon = route.destino_lon || route.destination_lon;

      if (originLat && originLon) {
        bounds.extend([originLat, originLon]);
      }
      if (destLat && destLon) {
        bounds.extend([destLat, destLon]);
      }
    });

    // Agregar clusters a los bounds
    clusters.forEach(cluster => {
      bounds.extend([cluster.lat, cluster.lon]);
    });

    if (bounds.isValid()) {
      map.fitBounds(bounds, { padding: [50, 50] });
    }
  }, [routes, clusters, map]);

  return null;
};

export const MapView: React.FC<MapViewProps> = ({ routes, clusters, onClusterClick }) => {
  const mapRef = useRef<L.Map | null>(null);

  // Función para obtener coordenadas de una ruta
  const getRouteCoords = (route: Route): [[number, number], [number, number]] | null => {
    const originLat = route.origen_lat || route.origin_lat;
    const originLon = route.origen_lon || route.origin_lon;
    const destLat = route.destino_lat || route.destination_lat;
    const destLon = route.destino_lon || route.destination_lon;

    if (originLat && originLon && destLat && destLon) {
      return [[originLat, originLon], [destLat, destLon]];
    }
    return null;
  };

  // Función para determinar si una ruta tiene km vacíos
  const hasEmptyKm = (route: Route): boolean => {
    const emptyKm = route.km_vacios || route.empty_km || 0;
    return emptyKm > 0;
  };

  // Función para obtener km vacíos
  const getEmptyKm = (route: Route): number => {
    return route.km_vacios || route.empty_km || 0;
  };

  // Función para obtener km totales
  const getTotalKm = (route: Route): number => {
    return route.km_totales || route.total_km || 0;
  };

  // Icono personalizado para clusters (usando SVG sin emoji para evitar problemas de encoding)
  const clusterIcon = new L.Icon({
    iconUrl: 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`
      <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40">
        <circle cx="20" cy="20" r="18" fill="#ff6b6b" opacity="0.8" stroke="#fff" stroke-width="2"/>
        <circle cx="20" cy="20" r="6" fill="#fff"/>
      </svg>
    `),
    iconSize: [40, 40],
    iconAnchor: [20, 40],
    popupAnchor: [0, -40],
  });

  // Centro por defecto (Argentina)
  const defaultCenter: [number, number] = [-34.6037, -58.3816];

  return (
    <div className="map-container">
      <MapContainer
        center={defaultCenter}
        zoom={5}
        style={{ height: '100%', width: '100%' }}
        ref={mapRef}
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {/* Renderizar rutas */}
        {routes.map((route, index) => {
          const coords = getRouteCoords(route);
          if (!coords) return null;

          const isEmpty = hasEmptyKm(route);
          const color = isEmpty ? '#e74c3c' : '#27ae60'; // Rojo si tiene km vacíos, verde si no
          const weight = isEmpty ? 3 : 2;

          return (
            <Polyline
              key={`route-${index}`}
              positions={coords}
              color={color}
              weight={weight}
              opacity={0.7}
            >
              <Popup>
                <div className="route-popup">
                  <h4>🚛 Camión #{route.truck_id || route.truckId}</h4>
                  <p><strong>Total:</strong> {getTotalKm(route).toFixed(2)} km</p>
                  <p><strong>Vacíos:</strong> {getEmptyKm(route).toFixed(2)} km</p>
                  <p className={isEmpty ? 'warning-text' : 'success-text'}>
                    {isEmpty ? '⚠️ Ruta con km vacíos' : '✅ Ruta optimizada'}
                  </p>
                </div>
              </Popup>
            </Polyline>
          );
        })}

        {/* Renderizar clusters */}
        {clusters.map((cluster, index) => (
          <Marker
            key={`cluster-${index}`}
            position={[cluster.lat, cluster.lon]}
            icon={clusterIcon}
            eventHandlers={{
              click: () => {
                if (onClusterClick) {
                  onClusterClick(cluster);
                }
              },
            }}
          >
            <Popup>
              <div className="cluster-popup">
                <h4>📍 Cluster Estratégico</h4>
                <p><strong>Rutas:</strong> {cluster.count}</p>
                <p><strong>Promedio km vacíos:</strong> {cluster.avgEmptyKm.toFixed(2)} km</p>
                <button 
                  className="calculate-impact-btn"
                  onClick={() => onClusterClick && onClusterClick(cluster)}
                >
                  Calcular Impacto
                </button>
              </div>
            </Popup>
          </Marker>
        ))}

        {/* Ajustar bounds del mapa */}
        <MapBounds routes={routes} clusters={clusters} />
      </MapContainer>

      {/* Leyenda */}
      <div className="map-legend">
        <h4>Leyenda</h4>
        <div className="legend-item">
          <span className="legend-line red"></span>
          <span>Rutas con km vacíos</span>
        </div>
        <div className="legend-item">
          <span className="legend-line green"></span>
          <span>Rutas optimizadas</span>
        </div>
        <div className="legend-item">
          <span className="legend-marker">📍</span>
          <span>Clusters estratégicos</span>
        </div>
      </div>
    </div>
  );
};
