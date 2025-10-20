/**
 * App Component
 * Componente principal de la aplicación
 */

import React, { useState } from 'react';
import { MapView } from './components/MapView';
import { StatsPanel } from './components/StatsPanel';
import { useAnalysis } from './hooks/useAnalysis';
import { Cluster } from './services/api';
import './App.css';

function App() {
  const {
    analysis,
    impact,
    routes,
    loading,
    error,
    useMockData,
    setUseMockData,
    performAnalysis,
    calculateClusterImpact,
    clearError
  } = useAnalysis();

  const [selectedCluster, setSelectedCluster] = useState<Cluster | null>(null);

  const handleAnalyze = async () => {
    await performAnalysis();
    setSelectedCluster(null); // Limpiar cluster seleccionado
  };

  const handleClusterClick = async (cluster: Cluster) => {
    setSelectedCluster(cluster);
    await calculateClusterImpact(cluster, 50);
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="app-header">
        <div className="header-content">
          <div className="header-left">
            <h1>🚛 AI Logistics Optimizer</h1>
            <p className="header-subtitle">Optimización inteligente de rutas logísticas</p>
          </div>
          <div className="header-right">
            <button
              className={`btn-primary ${loading ? 'loading' : ''}`}
              onClick={handleAnalyze}
              disabled={loading}
            >
              {loading ? (
                <>
                  <span className="btn-spinner"></span>
                  Analizando...
                </>
              ) : (
                <>
                  <span>🔍</span>
                  Analizar Rutas
                </>
              )}
            </button>
          </div>
        </div>
      </header>

      {/* Error Banner */}
      {error && (
        <div className="error-banner">
          <div className="error-content">
            <span className="error-icon">⚠️</span>
            <span className="error-message">{error}</span>
            <button className="error-close" onClick={clearError}>✕</button>
          </div>
        </div>
      )}

      {/* Info Banner */}
      <div className="info-banner">
        <div className="info-content">
          <span className="info-icon">ℹ️</span>
          <span className="info-message">
            {analysis 
              ? `Analizando ${routes.length} rutas - ${analysis.clusters.length} clusters identificados`
              : `${routes.length} rutas cargadas - Haz clic en "Analizar Rutas" para comenzar`
            }
          </span>
          <label className="mock-toggle">
            <input
              type="checkbox"
              checked={useMockData}
              onChange={(e) => setUseMockData(e.target.checked)}
            />
            <span className="mock-label">Modo Mock Local</span>
          </label>
        </div>
      </div>

      {/* Main Content */}
      <main className="app-main">
        {/* Map Section */}
        <section className="map-section">
          <MapView
            routes={routes}
            clusters={analysis?.clusters || []}
            onClusterClick={handleClusterClick}
          />
        </section>

        {/* Stats Section */}
        <aside className="stats-section">
          <StatsPanel
            metrics={analysis?.metrics || null}
            impact={impact}
            loading={loading}
          />
          
          {selectedCluster && (
            <div className="selected-cluster-info">
              <h4>📍 Cluster Seleccionado</h4>
              <p>Lat: {selectedCluster.lat.toFixed(4)}, Lon: {selectedCluster.lon.toFixed(4)}</p>
              <p>Rutas: {selectedCluster.count}</p>
            </div>
          )}
        </aside>
      </main>

      {/* Footer */}
      <footer className="app-footer">
        <p>
          AI Logistics Optimizer v1.0.0 | 
          <a href="http://localhost:8000/docs" target="_blank" rel="noopener noreferrer"> API Docs</a> | 
          Hackathon 2025
        </p>
      </footer>
    </div>
  );
}

export default App;
