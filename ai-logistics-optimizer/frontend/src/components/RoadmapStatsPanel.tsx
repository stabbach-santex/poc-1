/**
 * RoadmapStatsPanel Component
 * Panel de estadísticas para roadmaps con múltiples paradas
 */

import React from 'react';
import type { RoadmapMetrics, CalculateImpactResponse } from '../types/roadmap';
import '../styles/StatsPanel.css';

interface RoadmapStatsPanelProps {
  metrics: RoadmapMetrics | null;
  impact: CalculateImpactResponse | null;
}

export const RoadmapStatsPanel: React.FC<RoadmapStatsPanelProps> = ({ metrics, impact }) => {
  if (!metrics) {
    return (
      <div className="stats-panel">
        <div className="info-message">
          <p>ℹ️ Carga roadmaps y haz clic en "Analizar" para ver métricas</p>
        </div>
      </div>
    );
  }

  return (
    <div className="stats-panel">
      <h3>📊 Métricas de Roadmaps</h3>

      {/* Métricas Generales */}
      <div className="stat-section">
        <h4>General</h4>
        <div className="stat-item">
          <span className="stat-label">Total Roadmaps:</span>
          <span className="stat-value">{metrics.totalRoadmaps}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Total Distancia:</span>
          <span className="stat-value">{metrics.totalDistance.toFixed(2)} km</span>
        </div>
      </div>

      {/* Métricas de Carga */}
      <div className="stat-section">
        <h4>Utilización</h4>
        <div className="stat-item">
          <span className="stat-label">Distancia Cargada:</span>
          <span className="stat-value success">{metrics.loadedDistance.toFixed(2)} km</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Distancia Vacía:</span>
          <span className="stat-value warning">{metrics.emptyDistance.toFixed(2)} km</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Ratio de Vacíos:</span>
          <span className={`stat-value ${metrics.emptyRatio > 0.4 ? 'warning' : 'success'}`}>
            {(metrics.emptyRatio * 100).toFixed(1)}%
          </span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Utilización Promedio:</span>
          <span className={`stat-value ${metrics.averageUtilization < 0.5 ? 'warning' : 'success'}`}>
            {(metrics.averageUtilization * 100).toFixed(1)}%
          </span>
        </div>
      </div>

      {/* Métricas de Segmentos */}
      <div className="stat-section">
        <h4>Análisis de Segmentos</h4>
        <div className="stat-item">
          <span className="stat-label">Segmentos Subutilizados:</span>
          <span className="stat-value warning">{metrics.underutilizedSegments}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Viajes Vacíos:</span>
          <span className="stat-value warning">{metrics.emptyReturnTrips}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Viajes Parciales:</span>
          <span className="stat-value">{metrics.partialLoadTrips}</span>
        </div>
      </div>

      {/* Impacto Estimado */}
      {impact && (
        <div className="stat-section impact-section">
          <h4>💡 Impacto Estimado</h4>
          <div className="stat-item">
            <span className="stat-label">Roadmaps Afectados:</span>
            <span className="stat-value">{impact.estimatedSavings.affectedRoadmaps}</span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Ahorro Potencial:</span>
            <span className="stat-value success">
              {impact.estimatedSavings.potentialSaving.toFixed(2)} km
            </span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Ahorro en Costos:</span>
            <span className="stat-value success">
              ${impact.estimatedSavings.estimatedCostSaving.toFixed(2)}
            </span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Reducción de CO₂:</span>
            <span className="stat-value success">
              {impact.estimatedSavings.co2Reduction.toFixed(3)} ton
            </span>
          </div>
          <div className="stat-item">
            <span className="stat-label">Reducción Porcentual:</span>
            <span className="stat-value success">
              {impact.estimatedSavings.percentageReduction.toFixed(1)}%
            </span>
          </div>
        </div>
      )}

      {/* Interpretación */}
      <div className="stat-section interpretation">
        <h4>📈 Interpretación</h4>
        {metrics.emptyRatio > 0.4 ? (
          <p className="warning-text">
            ⚠️ Alto ratio de kilómetros vacíos ({(metrics.emptyRatio * 100).toFixed(1)}%). 
            Se recomienda optimización urgente.
          </p>
        ) : metrics.emptyRatio > 0.2 ? (
          <p className="info-text">
            ℹ️ Ratio de vacíos moderado ({(metrics.emptyRatio * 100).toFixed(1)}%). 
            Hay oportunidades de mejora.
          </p>
        ) : (
          <p className="success-text">
            ✅ Buen ratio de vacíos ({(metrics.emptyRatio * 100).toFixed(1)}%). 
            Operación eficiente.
          </p>
        )}

        {metrics.averageUtilization < 0.5 && (
          <p className="warning-text">
            ⚠️ Baja utilización promedio ({(metrics.averageUtilization * 100).toFixed(1)}%). 
            Considere consolidación de cargas.
          </p>
        )}

        {metrics.underutilizedSegments > 0 && (
          <p className="info-text">
            💡 {metrics.underutilizedSegments} segmentos con baja utilización detectados. 
            Revise clusters para oportunidades de optimización.
          </p>
        )}
      </div>
    </div>
  );
};
