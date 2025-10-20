/**
 * RoadmapAnalyzer Page
 * Página principal para análisis de roadmaps con múltiples paradas
 */

import React, { useState } from 'react';
import { RoadmapMapView } from '../components/RoadmapMapView';
import { RoadmapStatsPanel } from '../components/RoadmapStatsPanel';
import { useRoadmapAnalysis } from '../hooks/useRoadmapAnalysis';
import type { Roadmap } from '../types/roadmap';
import mockRoadmapsData from '../mockRoadmaps.json';
import '../App.css';

export const RoadmapAnalyzer: React.FC = () => {
	const {
		roadmaps,
		clusters,
		metrics,
		recommendations,
		impact,
		loading,
		error,
		setRoadmaps,
		analyzeRoadmapsData,
		calculateClusterImpact,
		clearError,
	} = useRoadmapAnalysis();

	const [showRecommendations, setShowRecommendations] = useState(false);

	// Cargar datos mock
	const handleLoadMockData = () => {
		const mockRoadmaps = mockRoadmapsData.roadmaps as Roadmap[];
		setRoadmaps(mockRoadmaps);
	};

	// Cargar desde archivo
	const handleFileUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
		const file = event.target.files?.[0];
		if (!file) return;

		const reader = new FileReader();
		reader.onload = (e) => {
			try {
				const data = JSON.parse(e.target?.result as string);
				if (data.roadmaps && Array.isArray(data.roadmaps)) {
					setRoadmaps(data.roadmaps);
				} else {
					alert(
						'Formato de archivo inválido. Se esperaba { "roadmaps": [...] }'
					);
				}
			} catch (err) {
				alert('Error al leer el archivo JSON');
				console.error(err);
			}
		};
		reader.readAsText(file);
	};

	return (
		<div className="app-container">
			{/* Header */}
			<header className="app-header">
				<h1>🚛 AI Logistics Optimizer - Roadmaps</h1>
				<p>Análisis inteligente de rutas con múltiples paradas</p>
			</header>

			{/* Control Panel */}
			<div className="control-panel">
				<div className="control-group">
					<button
						className="btn btn-primary"
						onClick={handleLoadMockData}
						disabled={loading}
					>
						📊 Cargar Datos Demo
					</button>

					<label className="btn btn-secondary file-upload-btn">
						📁 Cargar Archivo JSON
						<input
							type="file"
							accept=".json"
							onChange={handleFileUpload}
							style={{ display: 'none' }}
							disabled={loading}
						/>
					</label>

					<button
						className="btn btn-success"
						onClick={analyzeRoadmapsData}
						disabled={loading || roadmaps.length === 0}
					>
						{loading ? '⏳ Analizando...' : '🔍 Analizar Roadmaps'}
					</button>

					{recommendations.length > 0 && (
						<button
							className="btn btn-info"
							onClick={() => setShowRecommendations(!showRecommendations)}
						>
							💡 {showRecommendations ? 'Ocultar' : 'Ver'} Recomendaciones (
							{recommendations.length})
						</button>
					)}
				</div>

				{/* Info Panel */}
				<div className="info-panel">
					<span className="info-item">
						📦 Roadmaps: <strong>{roadmaps.length}</strong>
					</span>
					<span className="info-item">
						📍 Clusters: <strong>{clusters.length}</strong>
					</span>
					{metrics && (
						<>
							<span className="info-item">
								📏 Total: <strong>{metrics.totalDistance.toFixed(0)} km</strong>
							</span>
							<span className="info-item">
								⚠️ Vacío:{' '}
								<strong>{(metrics.emptyRatio * 100).toFixed(1)}%</strong>
							</span>
						</>
					)}
				</div>
			</div>

			{/* Error Message */}
			{error && (
				<div className="error-banner">
					<span>❌ {error}</span>
					<button onClick={clearError}>✕</button>
				</div>
			)}

			{/* Recommendations Panel */}
			{showRecommendations && recommendations.length > 0 && (
				<div className="recommendations-panel">
					<h3>💡 Recomendaciones de Optimización</h3>
					<div className="recommendations-grid">
						{recommendations.map((rec, index) => (
							<div key={index} className="recommendation-card">
								<div className="recommendation-header">
									<h4>📍 {rec.location.nearestCity}</h4>
									<span className="recommendation-type">{rec.type}</span>
								</div>
								<div className="recommendation-body">
									<p className="recommendation-action">{rec.action}</p>
									<div className="recommendation-impact">
										<div className="impact-item">
											<span className="impact-label">Roadmaps:</span>
											<span className="impact-value">
												{rec.impact.affectedRoadmaps}
											</span>
										</div>
										<div className="impact-item">
											<span className="impact-label">Ahorro:</span>
											<span className="impact-value success">
												{rec.impact.potentialSaving.toFixed(0)} km
											</span>
										</div>
										<div className="impact-item">
											<span className="impact-label">Costo:</span>
											<span className="impact-value success">
												${rec.impact.estimatedCostSaving.toFixed(0)}
											</span>
										</div>
										<div className="impact-item">
											<span className="impact-label">CO₂:</span>
											<span className="impact-value success">
												{rec.impact.co2Reduction.toFixed(2)} ton
											</span>
										</div>
									</div>
								</div>
							</div>
						))}
					</div>
				</div>
			)}

			{/* Main Content */}
			<div className="main-content">
				{/* Map */}
				<div className="map-section">
					<RoadmapMapView
						roadmaps={roadmaps}
						clusters={clusters}
						onClusterClick={calculateClusterImpact}
					/>
				</div>

				{/* Stats Panel */}
				<div className="stats-section">
					<RoadmapStatsPanel metrics={metrics} impact={impact} />
				</div>
			</div>

			{/* Footer */}
			<footer className="app-footer">
				<p>
					AI Logistics Optimizer v2.0 - Análisis de roadmaps con múltiples
					paradas
				</p>
				<p className="footer-links">
					<a
						href="http://localhost:8000/docs"
						target="_blank"
						rel="noopener noreferrer"
					>
						📚 API Docs
					</a>
					{' | '}
					<a
						href="https://github.com"
						target="_blank"
						rel="noopener noreferrer"
					>
						💻 GitHub
					</a>
				</p>
			</footer>
		</div>
	);
};
