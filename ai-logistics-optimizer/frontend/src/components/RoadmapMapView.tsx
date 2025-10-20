/**
 * RoadmapMapView Component
 * Mapa interactivo para visualizar roadmaps con múltiples paradas
 */

import React, { useEffect } from 'react';
import { MapContainer, TileLayer, Polyline, Marker, Popup, CircleMarker, useMap } from 'react-leaflet';
import L from 'leaflet';
import type { Roadmap, RoadmapDetail, ClusterResult } from '../types/roadmap';
import '../styles/MapView.css';

// Fix para iconos de Leaflet
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png';
import markerIcon from 'leaflet/dist/images/marker-icon.png';
import markerShadow from 'leaflet/dist/images/marker-shadow.png';

delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconUrl: markerIcon,
  iconRetinaUrl: markerIcon2x,
  shadowUrl: markerShadow,
});

interface RoadmapMapViewProps {
  roadmaps: Roadmap[];
  clusters: ClusterResult[];
  onClusterClick?: (cluster: ClusterResult) => void;
}

// Componente para ajustar bounds del mapa
const MapBounds: React.FC<{ roadmaps: Roadmap[]; clusters: ClusterResult[] }> = ({ roadmaps, clusters }) => {
  const map = useMap();

  useEffect(() => {
    if (roadmaps.length === 0 && clusters.length === 0) return;

    const bounds = L.latLngBounds([]);

    // Agregar todos los puntos de roadmaps
    roadmaps.forEach(roadmap => {
      roadmap.roadmapDetails.forEach(detail => {
        bounds.extend([detail.origin.latitude, detail.origin.longitude]);
        bounds.extend([detail.destination.latitude, detail.destination.longitude]);
      });
    });

    // Agregar clusters
    clusters.forEach(cluster => {
      bounds.extend([cluster.lat, cluster.lon]);
    });

    if (bounds.isValid()) {
      map.fitBounds(bounds, { padding: [50, 50] });
    }
  }, [roadmaps, clusters, map]);

  return null;
};

// Función para obtener color según estado de carga
const getSegmentColor = (loadStatus: string): string => {
  switch (loadStatus) {
    case 'loaded':
      return '#27ae60'; // Verde - Cargado completo
    case 'partial':
      return '#f39c12'; // Naranja - Parcialmente cargado
    case 'empty':
      return '#e74c3c'; // Rojo - Vacío
    default:
      return '#95a5a6'; // Gris - Desconocido
  }
};

// Función para obtener peso de línea según estado
const getSegmentWeight = (loadStatus: string): number => {
  switch (loadStatus) {
    case 'empty':
      return 4; // Más grueso para vacíos
    case 'partial':
      return 3;
    case 'loaded':
      return 2;
    default:
      return 2;
  }
};

// Icono para clusters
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

export const RoadmapMapView: React.FC<RoadmapMapViewProps> = ({ roadmaps, clusters, onClusterClick }) => {
  const defaultCenter: [number, number] = [-34.6037, -58.3816]; // Buenos Aires

  return (
    <div className="map-container">
      <MapContainer
        center={defaultCenter}
        zoom={5}
        style={{ height: '100%', width: '100%' }}
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {/* Renderizar segmentos de roadmaps */}
        {roadmaps.map((roadmap) =>
          roadmap.roadmapDetails.map((detail, idx) => {
            const positions: [number, number][] = [
              [detail.origin.latitude, detail.origin.longitude],
              [detail.destination.latitude, detail.destination.longitude],
            ];

            const color = getSegmentColor(detail.loadStatus);
            const weight = getSegmentWeight(detail.loadStatus);

            return (
              <React.Fragment key={`${roadmap.roadmapId}-${idx}`}>
                {/* Línea del segmento */}
                <Polyline
                  positions={positions}
                  color={color}
                  weight={weight}
                  opacity={0.7}
                >
                  <Popup>
                    <div className="segment-popup">
                      <h4>🚛 {roadmap.trackingNumber}</h4>
                      <p><strong>Segmento {detail.sequence}:</strong></p>
                      <p>{detail.origin.name} → {detail.destination.name}</p>
                      <p><strong>Distancia:</strong> {detail.distance.toFixed(2)} km</p>
                      <p><strong>Estado:</strong> {detail.loadStatus}</p>
                      <p><strong>Volumen restante:</strong> {detail.volumeRemaining.toFixed(0)} L</p>
                      {detail.cisterns.length > 0 && (
                        <div>
                          <p><strong>Productos:</strong></p>
                          <ul style={{ margin: 0, paddingLeft: '20px' }}>
                            {detail.cisterns.map((c, i) => (
                              <li key={i}>{c.product.name} ({c.volume.toFixed(0)} L)</li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  </Popup>
                </Polyline>

                {/* Marcador en origen (solo para primer segmento) */}
                {idx === 0 && (
                  <CircleMarker
                    center={[detail.origin.latitude, detail.origin.longitude]}
                    radius={6}
                    fillColor="#3498db"
                    color="#fff"
                    weight={2}
                    fillOpacity={0.8}
                  >
                    <Popup>
                      <div>
                        <h4>🏁 Origen</h4>
                        <p>{detail.origin.name}</p>
                        <p>{detail.origin.companyName}</p>
                      </div>
                    </Popup>
                  </CircleMarker>
                )}

                {/* Marcador en destino */}
                <CircleMarker
                  center={[detail.destination.latitude, detail.destination.longitude]}
                  radius={5}
                  fillColor={detail.loadStatus === 'empty' ? '#e74c3c' : '#2ecc71'}
                  color="#fff"
                  weight={2}
                  fillOpacity={0.8}
                >
                  <Popup>
                    <div>
                      <h4>{idx === roadmap.roadmapDetails.length - 1 ? '🏁 Final' : '📍 Parada'}</h4>
                      <p>{detail.destination.name}</p>
                      <p>{detail.destination.companyName}</p>
                      {detail.volumeUnloaded > 0 && (
                        <p><strong>Descarga:</strong> {detail.volumeUnloaded.toFixed(0)} L</p>
                      )}
                    </div>
                  </Popup>
                </CircleMarker>
              </React.Fragment>
            );
          })
        )}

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
                <p><strong>Tipo:</strong> {cluster.opportunityType}</p>
                <p><strong>Segmentos:</strong> {cluster.count}</p>
                <p><strong>Roadmaps afectados:</strong> {cluster.affectedRoadmaps.length}</p>
                <p><strong>Distancia vacía promedio:</strong> {cluster.avgEmptyDistance.toFixed(2)} km</p>
                <p><strong>Recomendación:</strong></p>
                <p style={{ fontSize: '0.9em', fontStyle: 'italic' }}>{cluster.recommendation}</p>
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

        {/* Ajustar bounds */}
        <MapBounds roadmaps={roadmaps} clusters={clusters} />
      </MapContainer>

      {/* Leyenda mejorada */}
      <div className="map-legend">
        <h4>Leyenda</h4>
        <div className="legend-item">
          <span className="legend-line" style={{ backgroundColor: '#27ae60' }}></span>
          <span>Cargado completo</span>
        </div>
        <div className="legend-item">
          <span className="legend-line" style={{ backgroundColor: '#f39c12' }}></span>
          <span>Parcialmente cargado</span>
        </div>
        <div className="legend-item">
          <span className="legend-line" style={{ backgroundColor: '#e74c3c' }}></span>
          <span>Vacío</span>
        </div>
        <div className="legend-item">
          <span className="legend-marker">📍</span>
          <span>Clusters estratégicos</span>
        </div>
        <div className="legend-item">
          <span style={{ color: '#3498db', fontSize: '1.2em' }}>●</span>
          <span>Origen</span>
        </div>
        <div className="legend-item">
          <span style={{ color: '#2ecc71', fontSize: '1.2em' }}>●</span>
          <span>Parada/Destino</span>
        </div>
      </div>
    </div>
  );
};
