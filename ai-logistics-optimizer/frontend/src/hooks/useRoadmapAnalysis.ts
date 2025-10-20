/**
 * Hook personalizado para análisis de Roadmaps
 */

import { useState } from 'react';
import { analyzeRoadmaps, calculateRoadmapImpact } from '../services/api';
import type { 
  Roadmap, 
  AnalyzeRoadmapsResponse, 
  ClusterResult,
  CalculateImpactResponse 
} from '../types/roadmap';

interface UseRoadmapAnalysisReturn {
  roadmaps: Roadmap[];
  clusters: ClusterResult[];
  metrics: AnalyzeRoadmapsResponse['metrics'] | null;
  recommendations: AnalyzeRoadmapsResponse['recommendations'];
  impact: CalculateImpactResponse | null;
  loading: boolean;
  error: string | null;
  setRoadmaps: (roadmaps: Roadmap[]) => void;
  analyzeRoadmapsData: () => Promise<void>;
  calculateClusterImpact: (cluster: ClusterResult) => Promise<void>;
  clearError: () => void;
}

export const useRoadmapAnalysis = (): UseRoadmapAnalysisReturn => {
  const [roadmaps, setRoadmaps] = useState<Roadmap[]>([]);
  const [clusters, setClusters] = useState<ClusterResult[]>([]);
  const [metrics, setMetrics] = useState<AnalyzeRoadmapsResponse['metrics'] | null>(null);
  const [recommendations, setRecommendations] = useState<AnalyzeRoadmapsResponse['recommendations']>([]);
  const [impact, setImpact] = useState<CalculateImpactResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const analyzeRoadmapsData = async () => {
    if (roadmaps.length === 0) {
      setError('No hay roadmaps para analizar');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const result = await analyzeRoadmaps(roadmaps);
      setClusters(result.clusters);
      setMetrics(result.metrics);
      setRecommendations(result.recommendations);
      setImpact(null); // Reset impact cuando se hace nuevo análisis
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error al analizar roadmaps');
      console.error('Error en análisis:', err);
    } finally {
      setLoading(false);
    }
  };

  const calculateClusterImpact = async (cluster: ClusterResult) => {
    if (roadmaps.length === 0) {
      setError('No hay roadmaps para calcular impacto');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const result = await calculateRoadmapImpact(
        { lat: cluster.lat, lon: cluster.lon },
        roadmaps,
        50 // radio en km
      );
      setImpact(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error al calcular impacto');
      console.error('Error en cálculo de impacto:', err);
    } finally {
      setLoading(false);
    }
  };

  const clearError = () => {
    setError(null);
  };

  return {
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
  };
};
