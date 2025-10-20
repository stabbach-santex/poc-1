/**
 * Custom Hook: useAnalysis
 * Maneja el estado y lógica del análisis de rutas
 */

import { useState, useCallback } from 'react';
import { analyzeRoutes, calculateImpact, Route, AnalysisResult, ImpactResult } from '../services/api';
import mockData from '../mockData.json';

interface UseAnalysisReturn {
  analysis: AnalysisResult | null;
  impact: ImpactResult | null;
  routes: Route[];
  loading: boolean;
  error: string | null;
  useMockData: boolean;
  setUseMockData: (value: boolean) => void;
  performAnalysis: () => Promise<void>;
  calculateClusterImpact: (cluster: { lat: number; lon: number }, radius?: number) => Promise<void>;
  clearError: () => void;
}

export const useAnalysis = (): UseAnalysisReturn => {
  const [analysis, setAnalysis] = useState<AnalysisResult | null>(null);
  const [impact, setImpact] = useState<ImpactResult | null>(null);
  const [routes] = useState<Route[]>(mockData.routes);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [useMockData, setUseMockData] = useState(false);

  /**
   * Realiza el análisis de rutas
   */
  const performAnalysis = useCallback(async () => {
    setLoading(true);
    setError(null);
    setImpact(null); // Limpiar impacto anterior

    try {
      if (useMockData) {
        // Usar datos mock locales
        console.log('Usando datos mock locales...');
        
        // Simular análisis local básico
        const mockAnalysis: AnalysisResult = {
          clusters: [
            {
              lat: -33.5,
              lon: -60.5,
              count: 8,
              avgEmptyKm: 125.5
            },
            {
              lat: -32.0,
              lon: -64.0,
              count: 5,
              avgEmptyKm: 148.0
            }
          ],
          metrics: {
            totalKm: routes.reduce((sum, r) => sum + (r.km_totales || r.total_km || 0), 0),
            emptyKm: routes.reduce((sum, r) => sum + (r.km_vacios || r.empty_km || 0), 0),
            emptyRatio: 0
          }
        };
        
        mockAnalysis.metrics.emptyRatio = mockAnalysis.metrics.emptyKm / mockAnalysis.metrics.totalKm;
        
        // Simular delay de red
        await new Promise(resolve => setTimeout(resolve, 500));
        
        setAnalysis(mockAnalysis);
      } else {
        // Llamar al backend
        console.log('Llamando al backend...');
        const result = await analyzeRoutes(routes);
        setAnalysis(result);
      }
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Error desconocido';
      console.error('Error en análisis:', errorMessage);
      setError(errorMessage);
      
      // Si falla el backend, ofrecer usar mock
      if (!useMockData && errorMessage.includes('conectar con el servidor')) {
        setError(errorMessage + ' - Activando modo mock local.');
        setUseMockData(true);
      }
    } finally {
      setLoading(false);
    }
  }, [routes, useMockData]);

  /**
   * Calcula el impacto de un cluster específico
   */
  const calculateClusterImpact = useCallback(async (
    cluster: { lat: number; lon: number },
    radius: number = 50
  ) => {
    setLoading(true);
    setError(null);

    try {
      if (useMockData) {
        // Simular cálculo de impacto local
        console.log('Calculando impacto con datos mock...');
        
        const mockImpact: ImpactResult = {
          estimatedSavings: {
            kmSaved: 450.5,
            percentageReduction: 35.2,
            affectedRoutes: 8
          }
        };
        
        await new Promise(resolve => setTimeout(resolve, 300));
        setImpact(mockImpact);
      } else {
        // Llamar al backend
        console.log('Calculando impacto en backend...');
        const result = await calculateImpact(cluster, routes, radius);
        setImpact(result);
      }
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Error desconocido';
      console.error('Error al calcular impacto:', errorMessage);
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  }, [routes, useMockData]);

  /**
   * Limpia el error actual
   */
  const clearError = useCallback(() => {
    setError(null);
  }, []);

  return {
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
  };
};
