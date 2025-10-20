/**
 * API Service
 * Cliente para comunicación con el backend FastAPI
 * Soporta rutas simples (v1) y roadmaps multi-destino (v2)
 */

import axios, { AxiosError } from 'axios';
import type {
  Roadmap,
  AnalyzeRoadmapsResponse,
  CalculateImpactResponse
} from '../types/roadmap';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export interface Route {
  truck_id?: number;
  truckId?: number;
  origen_lat?: number;
  origin_lat?: number;
  origen_lon?: number;
  origin_lon?: number;
  destino_lat?: number;
  destination_lat?: number;
  destino_lon?: number;
  destination_lon?: number;
  km_totales?: number;
  total_km?: number;
  km_vacios?: number;
  empty_km?: number;
}

export interface Cluster {
  lat: number;
  lon: number;
  count: number;
  avgEmptyKm: number;
}

export interface Metrics {
  totalKm: number;
  emptyKm: number;
  emptyRatio: number;
}

export interface AnalysisResult {
  clusters: Cluster[];
  metrics: Metrics;
}

export interface ImpactEstimation {
  kmSaved: number;
  percentageReduction: number;
  affectedRoutes: number;
}

export interface ImpactResult {
  estimatedSavings: ImpactEstimation;
}

/**
 * Analiza rutas y genera clusters
 */
export const analyzeRoutes = async (routes: Route[]): Promise<AnalysisResult> => {
  try {
    const response = await axios.post<AnalysisResult>(
      `${API_BASE_URL}/analyze-routes`,
      { routes },
      {
        headers: {
          'Content-Type': 'application/json',
        },
        timeout: 30000, // 30 segundos
      }
    );
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError;
      if (axiosError.response) {
        throw new Error(`Error del servidor: ${axiosError.response.status} - ${JSON.stringify(axiosError.response.data)}`);
      } else if (axiosError.request) {
        throw new Error('No se pudo conectar con el servidor. Asegúrate de que el backend esté ejecutándose en http://localhost:8000');
      }
    }
    throw new Error(`Error al analizar rutas: ${error}`);
  }
};

/**
 * Calcula el impacto estimado de un cluster
 */
export const calculateImpact = async (
  cluster: { lat: number; lon: number },
  routes: Route[],
  radius: number = 50
): Promise<ImpactResult> => {
  try {
    const response = await axios.post<ImpactResult>(
      `${API_BASE_URL}/calculate-impact`,
      { cluster, routes, radius },
      {
        headers: {
          'Content-Type': 'application/json',
        },
        timeout: 30000,
      }
    );
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError;
      if (axiosError.response) {
        throw new Error(`Error del servidor: ${axiosError.response.status}`);
      } else if (axiosError.request) {
        throw new Error('No se pudo conectar con el servidor');
      }
    }
    throw new Error(`Error al calcular impacto: ${error}`);
  }
};

/**
 * Verifica el estado del servidor
 */
export const checkHealth = async (): Promise<boolean> => {
  try {
    const response = await axios.get(`${API_BASE_URL}/health`, { timeout: 5000 });
    return response.status === 200;
  } catch {
    return false;
  }
};

// ============================================
// API V2 - ROADMAPS
// ============================================

/**
 * Analiza roadmaps y genera clusters (API v2)
 */
export const analyzeRoadmaps = async (roadmaps: Roadmap[]): Promise<AnalyzeRoadmapsResponse> => {
  try {
    const response = await axios.post<AnalyzeRoadmapsResponse>(
      `${API_BASE_URL}/api/v2/analyze-roadmaps`,
      { roadmaps },
      {
        headers: {
          'Content-Type': 'application/json',
        },
        timeout: 30000,
      }
    );
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError;
      if (axiosError.response) {
        throw new Error(`Error del servidor: ${axiosError.response.status} - ${JSON.stringify(axiosError.response.data)}`);
      } else if (axiosError.request) {
        throw new Error('No se pudo conectar con el servidor. Asegúrate de que el backend esté ejecutándose en http://localhost:8000');
      }
    }
    throw new Error(`Error al analizar roadmaps: ${error}`);
  }
};

/**
 * Calcula el impacto estimado de un cluster para roadmaps (API v2)
 */
export const calculateRoadmapImpact = async (
  cluster: { lat: number; lon: number },
  roadmaps: Roadmap[],
  radius: number = 50
): Promise<CalculateImpactResponse> => {
  try {
    const response = await axios.post<CalculateImpactResponse>(
      `${API_BASE_URL}/api/v2/calculate-impact`,
      { cluster, roadmaps, radius },
      {
        headers: {
          'Content-Type': 'application/json',
        },
        timeout: 30000,
      }
    );
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError;
      if (axiosError.response) {
        throw new Error(`Error del servidor: ${axiosError.response.status}`);
      } else if (axiosError.request) {
        throw new Error('No se pudo conectar con el servidor');
      }
    }
    throw new Error(`Error al calcular impacto: ${error}`);
  }
};

// Re-export types
export type { Roadmap, AnalyzeRoadmapsResponse, CalculateImpactResponse } from '../types/roadmap';
