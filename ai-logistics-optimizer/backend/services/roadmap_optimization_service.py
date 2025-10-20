"""
Servicio de optimización para Roadmaps
"""

from typing import List, Dict, Any
from models.roadmap_models import (
    Roadmap, AnalyzeRoadmapsResponse, ClusterResult,
    RoadmapMetrics, OptimizationRecommendation
)
from adapters.roadmap_adapter import RoadmapAdapter
from models.roadmap_clustering_model import RoadmapClusteringModel
import logging

logger = logging.getLogger(__name__)


class RoadmapOptimizationService:
    """
    Servicio para analizar y optimizar roadmaps
    """
    
    def __init__(self):
        self.adapter = RoadmapAdapter()
        self.clustering_model = RoadmapClusteringModel()
    
    def analyze_roadmaps(self, roadmaps: List[Roadmap]) -> AnalyzeRoadmapsResponse:
        """
        Analiza roadmaps y genera recomendaciones de optimización
        
        Args:
            roadmaps: Lista de roadmaps a analizar
            
        Returns:
            Respuesta con clusters, métricas y recomendaciones
        """
        logger.info(f"Analizando {len(roadmaps)} roadmaps")
        
        # Extraer puntos para clustering
        clustering_points = self.adapter.extract_clustering_points(roadmaps)
        
        if not clustering_points:
            logger.warning("No se encontraron segmentos problemáticos")
            return self._empty_response(roadmaps)
        
        # Aplicar clustering
        clusters_data = self.clustering_model.cluster_roadmap_segments(clustering_points)
        
        # Convertir a ClusterResult
        clusters = [
            ClusterResult(
                lat=c['lat'],
                lon=c['lon'],
                count=c['count'],
                avgEmptyDistance=c['avgEmptyDistance'],
                affectedRoadmaps=c['affectedRoadmaps'],
                opportunityType=c['opportunityType'],
                recommendation=c['recommendation']
            )
            for c in clusters_data
        ]
        
        # Calcular métricas
        metrics_data = self.adapter.calculate_roadmap_metrics(roadmaps)
        metrics = RoadmapMetrics(**metrics_data)
        
        # Generar recomendaciones
        recommendations = self._generate_recommendations(clusters_data, clustering_points)
        
        return AnalyzeRoadmapsResponse(
            clusters=clusters,
            metrics=metrics,
            recommendations=recommendations
        )
    
    def calculate_cluster_impact(
        self,
        cluster: Dict[str, Any],
        roadmaps: List[Roadmap],
        radius: float = 50
    ) -> Dict[str, Any]:
        """
        Calcula el impacto de implementar un cluster específico
        
        Args:
            cluster: Información del cluster
            roadmaps: Lista de roadmaps
            radius: Radio de influencia en km
            
        Returns:
            Dict con estimación de impacto
        """
        # Extraer puntos de clustering
        clustering_points = self.adapter.extract_clustering_points(roadmaps)
        
        # Calcular impacto
        impact = self.clustering_model.calculate_cluster_impact(
            cluster,
            clustering_points,
            radius_km=radius,
            efficiency_factor=0.8
        )
        
        return {
            'estimatedSavings': impact
        }
    
    def _generate_recommendations(
        self,
        clusters: List[Dict[str, Any]],
        clustering_points: List[Dict[str, Any]]
    ) -> List[OptimizationRecommendation]:
        """
        Genera recomendaciones de optimización basadas en clusters
        
        Args:
            clusters: Lista de clusters identificados
            clustering_points: Puntos de clustering
            
        Returns:
            Lista de recomendaciones
        """
        recommendations = []
        
        for cluster in clusters:
            # Calcular impacto del cluster
            impact = self.clustering_model.calculate_cluster_impact(
                cluster,
                clustering_points,
                radius_km=50,
                efficiency_factor=0.8
            )
            
            # Determinar ciudad más cercana (simplificado)
            nearest_city = self._get_nearest_city(cluster['lat'], cluster['lon'])
            
            # Generar recomendación
            recommendation = OptimizationRecommendation(
                type='cluster_opportunity',
                location={
                    'lat': cluster['lat'],
                    'lon': cluster['lon'],
                    'nearestCity': nearest_city
                },
                impact={
                    'affectedRoadmaps': impact['affectedRoadmaps'],
                    'potentialSaving': impact['potentialSaving'],
                    'estimatedCostSaving': impact['estimatedCostSaving'],
                    'co2Reduction': impact['co2Reduction']
                },
                action=cluster['recommendation']
            )
            
            recommendations.append(recommendation)
        
        # Ordenar por impacto (mayor ahorro primero)
        recommendations.sort(
            key=lambda r: r.impact.get('potentialSaving', 0),
            reverse=True
        )
        
        return recommendations
    
    def _get_nearest_city(self, lat: float, lon: float) -> str:
        """
        Determina la ciudad más cercana a unas coordenadas
        (Simplificado - en producción usar geocoding API)
        
        Args:
            lat: Latitud
            lon: Longitud
            
        Returns:
            Nombre de la ciudad
        """
        # Ciudades principales de Argentina
        cities = {
            'Buenos Aires': (-34.6037, -58.3816),
            'Córdoba': (-31.4201, -64.1888),
            'Rosario': (-32.9468, -60.6393),
            'Mendoza': (-32.8895, -68.8458),
            'La Plata': (-34.9215, -57.9545),
            'Santa Fe': (-31.6107, -60.6973),
            'Tucumán': (-26.8083, -65.2176),
            'Mar del Plata': (-38.0055, -57.5426),
            'Salta': (-24.7859, -65.4117),
            'Bahía Blanca': (-38.7183, -62.2663)
        }
        
        min_distance = float('inf')
        nearest = 'Zona Centro'
        
        for city, (city_lat, city_lon) in cities.items():
            distance = RoadmapClusteringModel._calculate_distance(
                lat, lon, city_lat, city_lon
            )
            if distance < min_distance:
                min_distance = distance
                nearest = city
        
        return nearest
    
    def _empty_response(self, roadmaps: List[Roadmap]) -> AnalyzeRoadmapsResponse:
        """
        Genera una respuesta vacía cuando no hay datos para clustering
        
        Args:
            roadmaps: Lista de roadmaps
            
        Returns:
            Respuesta con métricas pero sin clusters
        """
        metrics_data = self.adapter.calculate_roadmap_metrics(roadmaps)
        metrics = RoadmapMetrics(**metrics_data)
        
        return AnalyzeRoadmapsResponse(
            clusters=[],
            metrics=metrics,
            recommendations=[]
        )
