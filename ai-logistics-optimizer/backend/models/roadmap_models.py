"""
Modelos de datos para Roadmaps (Hojas de Ruta) con múltiples destinos
"""

from typing import List, Optional, Literal
from pydantic import BaseModel, Field


# ============================================
# MODELOS BÁSICOS
# ============================================

class Product(BaseModel):
    """Producto transportado"""
    productId: str
    name: str
    code: str
    type: str


class Terminal(BaseModel):
    """Terminal (punto de carga/descarga)"""
    code: str
    name: str
    companyName: str
    type: Literal['origin', 'destination', 'intermediate', 'depot']
    latitude: float
    longitude: float
    direction: str
    isActive: bool
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


class Driver(BaseModel):
    """Conductor"""
    driverId: int
    name: str
    license: str
    phone: str


class Tractor(BaseModel):
    """Tractor (cabeza tractora)"""
    licensePlate: str
    vin: str
    brand: str
    productionDate: Optional[str] = None
    totalFuelTankVolume: float
    lastLatitude: Optional[float] = None
    lastLongitude: Optional[float] = None
    status: Optional[str] = None
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


class Cistern(BaseModel):
    """Cisterna individual"""
    cisternId: str
    capacity: float
    unit: Literal['liters', 'cubic_meters', 'gallons']
    position: int


class Trailer(BaseModel):
    """Trailer (acoplado con cisternas)"""
    licensePlate: str
    vin: Optional[str] = None
    cisterns: List[Cistern]
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


class TransportUnit(BaseModel):
    """Unidad de transporte (tractor + trailer)"""
    code: str
    tractor: Tractor
    trailer: Trailer
    status: Literal['available', 'in_use', 'maintenance']
    driver: int
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


class CisternLoad(BaseModel):
    """Carga en una cisterna específica"""
    cisternId: str
    product: Product
    volume: float
    unit: str


# ============================================
# ROADMAP DETAIL (TRAMO/PARADA)
# ============================================

class RoadmapDetail(BaseModel):
    """Detalle de un tramo del roadmap (una parada)"""
    detailId: str
    sequence: int
    orderNumber: Optional[str] = None
    
    # Origen y destino
    origin: Terminal
    destination: Terminal
    
    # Distancia y tiempo
    distance: float
    drivingTime: int  # minutos
    
    # Tiempos de espera
    originStandbyTime: int  # minutos
    destinationStandbyTime: int  # minutos
    
    # Tiempos estimados
    estimatedStart: str
    estimatedTimeArrival: str
    estimatedTimeDeparture: Optional[str] = None
    
    # Estado de carga
    loadStatus: Literal['loaded', 'empty', 'partial']
    volumeLoaded: float  # Volumen cargado en esta parada
    volumeUnloaded: float  # Volumen descargado en esta parada
    volumeRemaining: float  # Volumen que queda después de esta parada
    
    # Productos en cisternas
    cisterns: List[CisternLoad]
    
    # Estado
    status: Literal['pending', 'in_progress', 'completed']
    
    # Metadata
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


# ============================================
# ROADMAP (HOJA DE RUTA COMPLETA)
# ============================================

class Roadmap(BaseModel):
    """Roadmap completo con múltiples paradas"""
    # Identificación
    roadmapId: str
    trackingNumber: str
    code: str
    
    # Unidad de transporte y conductor
    transportUnit: TransportUnit
    driver: Driver
    
    # Tiempos
    estimatedStart: str
    estimatedEnd: str
    startTimeArrival: Optional[str] = None
    
    # Métricas globales
    totalDistance: float
    totalLoadedDistance: float
    totalEmptyDistance: float
    emptyDistanceRatio: float
    
    # Capacidad
    loadedVolumeTotal: float
    cisternCapacity: float
    utilizationRate: float
    
    # Detalles (paradas)
    roadmapDetails: List[RoadmapDetail]
    
    # Estado
    status: Literal['pending', 'in_progress', 'completed', 'cancelled']
    
    # Metadata
    createdAt: Optional[str] = None
    updatedAt: Optional[str] = None
    deletedAt: Optional[str] = None


# ============================================
# REQUEST/RESPONSE MODELS
# ============================================

class AnalyzeRoadmapsRequest(BaseModel):
    """Request para analizar roadmaps"""
    roadmaps: List[Roadmap]


class ClusterResult(BaseModel):
    """Resultado de un cluster identificado"""
    lat: float
    lon: float
    count: int
    avgEmptyDistance: float
    affectedRoadmaps: List[str]
    opportunityType: Literal['empty_return', 'underutilization', 'mixed']
    recommendation: str


class RoadmapMetrics(BaseModel):
    """Métricas agregadas de roadmaps"""
    totalRoadmaps: int
    totalDistance: float
    loadedDistance: float
    emptyDistance: float
    emptyRatio: float
    averageUtilization: float
    underutilizedSegments: int
    emptyReturnTrips: int
    partialLoadTrips: int


class OptimizationRecommendation(BaseModel):
    """Recomendación de optimización"""
    type: Literal['cluster_opportunity', 'route_optimization', 'load_consolidation']
    location: dict
    impact: dict
    action: str


class AnalyzeRoadmapsResponse(BaseModel):
    """Response del análisis de roadmaps"""
    clusters: List[ClusterResult]
    metrics: RoadmapMetrics
    recommendations: List[OptimizationRecommendation]


class CalculateImpactRequest(BaseModel):
    """Request para calcular impacto de un cluster"""
    cluster: dict
    roadmaps: List[Roadmap]
    radius: float = Field(default=50, description="Radio en km")


class ImpactEstimation(BaseModel):
    """Estimación de impacto"""
    affectedRoadmaps: int
    potentialSaving: float  # km
    estimatedCostSaving: float  # $
    co2Reduction: float  # toneladas
    percentageReduction: float


class CalculateImpactResponse(BaseModel):
    """Response del cálculo de impacto"""
    estimatedSavings: ImpactEstimation
