/**
 * StatsPanel Component
 * Panel de métricas y estadísticas del análisis
 */

import React from 'react';
import { Metrics, ImpactResult } from '../services/api';
import '../styles/StatsPanel.css';

interface StatsPanelProps {
  metrics: Metrics | null;
  impact: ImpactResult | null;
  loading: boolean;
}

export const StatsPanel: React.FC<StatsPanelProps> = ({ metrics, impact, loading }) => {
  const formatNumber = (num: number): string => {
    return num.toLocaleString('es-AR', { maximumFractionDigits: 2 });
  };

  const formatPercentage = (num: number): string => {
    return `${(num * 100).toFixed(2)}%`;
  };

  if (loading) {
    return (
      <div className="stats-panel">
        <div className="stats-loading">
          <div className="spinner"></div>
          <p>Analizando rutas...</p>
        </div>
      </div>
    );
  }

  if (!metrics) {
    return (
      <div className="stats-panel">
        <div className="stats-empty">
          <h3>📊 Panel de Métricas</h3>
          <p>Haz clic en "Analizar Rutas" para ver las estadísticas</p>
        </div>
      </div>
    );
  }

  return (
    <div className="stats-panel">
      <h3>📊 Métricas Generales</h3>
      
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">🚛</div>
          <div className="stat-content">
            <div className="stat-label">Total Kilómetros</div>
            <div className="stat-value">{formatNumber(metrics.totalKm)} km</div>
          </div>
        </div>

        <div className="stat-card warning">
          <div className="stat-icon">⚠️</div>
          <div className="stat-content">
            <div className="stat-label">Kilómetros Vacíos</div>
            <div className="stat-value">{formatNumber(metrics.emptyKm)} km</div>
          </div>
        </div>

        <div className="stat-card danger">
          <div className="stat-icon">📉</div>
          <div className="stat-content">
            <div className="stat-label">Ratio de Vacíos</div>
            <div className="stat-value">{formatPercentage(metrics.emptyRatio)}</div>
          </div>
        </div>
      </div>

      {impact && (
        <>
          <h3 className="impact-title">💡 Impacto Estimado</h3>
          <div className="impact-section">
            <div className="impact-card success">
              <div className="impact-icon">✅</div>
              <div className="impact-content">
                <div className="impact-label">Ahorro Estimado</div>
                <div className="impact-value">{formatNumber(impact.estimatedSavings.kmSaved)} km</div>
                <div className="impact-subtitle">
                  {formatPercentage(impact.estimatedSavings.percentageReduction / 100)} de reducción
                </div>
              </div>
            </div>

            <div className="impact-card info">
              <div className="impact-icon">🎯</div>
              <div className="impact-content">
                <div className="impact-label">Rutas Afectadas</div>
                <div className="impact-value">{impact.estimatedSavings.affectedRoutes}</div>
                <div className="impact-subtitle">Rutas optimizadas</div>
              </div>
            </div>

            <div className="impact-note">
              <strong>Nota:</strong> Estimación conservadora basada en heurística de reasignación.
              El ahorro real puede variar según la implementación.
            </div>
          </div>
        </>
      )}
    </div>
  );
};
