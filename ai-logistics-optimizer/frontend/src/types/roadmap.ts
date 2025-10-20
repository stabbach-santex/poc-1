/**
 * Tipos TypeScript para Roadmaps (Hojas de Ruta)
 */

// ============================================
// TIPOS BÁSICOS
// ============================================

export interface Product {
  productId: string;
  name: string;
  code: string;
  type: string;
}

export interface Terminal {
  code: string;
  name: string;
  companyName: string;
  type: 'origin' | 'destination' | 'intermediate' | 'depot';
  latitude: number;
  longitude: number;
  direction: string;
  isActive: boolean;
  createdAt?: string;
  updatedAt?: string | null;
  deletedAt?: string | null;
}

export interface Driver {
  driverId: number;
  name: string;
  license: string;
  phone: string;
}

export interface Tractor {
  licensePlate: string;
  vin: string;
  brand: string;
  productionDate?: string;
  totalFuelTankVolume: number;
  lastLatitude?: number | null;
  lastLongitude?: number | null;
  status?: string | null;
  createdAt?: string;
  updatedAt?: string;
  deletedAt?: string | null;
}

export interface Cistern {
  cisternId: string;
  capacity: number;
  unit: 'liters' | 'cubic_meters' | 'gallons';
  position: number;
}

export interface Trailer {
  licensePlate: string;
  vin?: string | null;
  cisterns: Cistern[];
  createdAt?: string;
  updatedAt?: string;
  deletedAt?: string | null;
}

export interface TransportUnit {
  code: string;
  tractor: Tractor;
  trailer: Trailer;
  status: 'available' | 'in_use' | 'maintenance';
  driver: number;
  createdAt?: string | null;
  updatedAt?: string | null;
  deletedAt?: string | null;
}

export interface CisternLoad {
  cisternId: string;
  product: Product;
  volume: number;
  unit: string;
}

// ============================================
// ROADMAP DETAIL (TRAMO/PARADA)
// ============================================

export interface RoadmapDetail {
  detailId: string;
  sequence: number;
  orderNumber?: string | null;
  
  // Origen y destino
  origin: Terminal;
  destination: Terminal;
  
  // Distancia y tiempo
  distance: number;
  drivingTime: number; // minutos
  
  // Tiempos de espera
  originStandbyTime: number;
  destinationStandbyTime: number;
  
  // Tiempos estimados
  estimatedStart: string;
  estimatedTimeArrival: string;
  estimatedTimeDeparture?: string | null;
  
  // Estado de carga
  loadStatus: 'loaded' | 'empty' | 'partial';
  volumeLoaded: number;
  volumeUnloaded: number;
  volumeRemaining: number;
  
  // Productos en cisternas
  cisterns: CisternLoad[];
  
  // Estado
  status: 'pending' | 'in_progress' | 'completed';
  
  // Metadata
  createdAt?: string;
  updatedAt?: string | null;
  deletedAt?: string | null;
}

// ============================================
// ROADMAP (HOJA DE RUTA COMPLETA)
// ============================================

export interface Roadmap {
  // Identificación
  roadmapId: string;
  trackingNumber: string;
  code: string;
  
  // Unidad de transporte y conductor
  transportUnit: TransportUnit;
  driver: Driver;
  
  // Tiempos
  estimatedStart: string;
  estimatedEnd: string;
  startTimeArrival?: string | null;
  
  // Métricas globales
  totalDistance: number;
  totalLoadedDistance: number;
  totalEmptyDistance: number;
  emptyDistanceRatio: number;
  
  // Capacidad
  loadedVolumeTotal: number;
  cisternCapacity: number;
  utilizationRate: number;
  
  // Detalles (paradas)
  roadmapDetails: RoadmapDetail[];
  
  // Estado
  status: 'pending' | 'in_progress' | 'completed' | 'cancelled';
  
  // Metadata
  createdAt?: string;
  updatedAt?: string | null;
  deletedAt?: string | null;
}

// ============================================
// API TYPES
// ============================================

export interface ClusterResult {
  lat: number;
  lon: number;
  count: number;
  avgEmptyDistance: number;
  affectedRoadmaps: string[];
  opportunityType: 'empty_return' | 'underutilization' | 'mixed';
  recommendation: string;
}

export interface RoadmapMetrics {
  totalRoadmaps: number;
  totalDistance: number;
  loadedDistance: number;
  emptyDistance: number;
  emptyRatio: number;
  averageUtilization: number;
  underutilizedSegments: number;
  emptyReturnTrips: number;
  partialLoadTrips: number;
}

export interface OptimizationRecommendation {
  type: 'cluster_opportunity' | 'route_optimization' | 'load_consolidation';
  location: {
    lat: number;
    lon: number;
    nearestCity: string;
  };
  impact: {
    affectedRoadmaps: number;
    potentialSaving: number;
    estimatedCostSaving: number;
    co2Reduction: number;
  };
  action: string;
}

export interface AnalyzeRoadmapsResponse {
  clusters: ClusterResult[];
  metrics: RoadmapMetrics;
  recommendations: OptimizationRecommendation[];
}

export interface ImpactEstimation {
  affectedRoadmaps: number;
  potentialSaving: number;
  estimatedCostSaving: number;
  co2Reduction: number;
  percentageReduction: number;
}

export interface CalculateImpactResponse {
  estimatedSavings: ImpactEstimation;
}
