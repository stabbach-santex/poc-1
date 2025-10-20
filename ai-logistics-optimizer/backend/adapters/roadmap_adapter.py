"""
Adaptador para normalizar y procesar datos de Roadmaps
"""

from typing import List, Dict, Any
from models.roadmap_models import (
    Roadmap, RoadmapDetail, Terminal, TransportUnit,
    Driver, Tractor, Trailer, Cistern, CisternLoad, Product
)


class RoadmapAdapter:
    """
    Adaptador para normalizar roadmaps de diferentes fuentes
    y extraer información relevante para clustering
    """
    
    @staticmethod
    def normalize_roadmap(raw_roadmap: Dict[str, Any]) -> Roadmap:
        """
        Normaliza un roadmap desde diferentes formatos
        
        Args:
            raw_roadmap: Roadmap en formato crudo
            
        Returns:
            Roadmap normalizado
        """
        # Validar y crear el roadmap usando Pydantic
        return Roadmap(**raw_roadmap)
    
    @staticmethod
    def extract_empty_segments(roadmap: Roadmap) -> List[RoadmapDetail]:
        """
        Extrae los segmentos vacíos de un roadmap
        
        Args:
            roadmap: Roadmap normalizado
            
        Returns:
            Lista de segmentos con loadStatus='empty'
        """
        return [
            detail for detail in roadmap.roadmapDetails
            if detail.loadStatus == 'empty'
        ]
    
    @staticmethod
    def extract_underutilized_segments(roadmap: Roadmap, threshold: float = 0.5) -> List[RoadmapDetail]:
        """
        Extrae segmentos con baja utilización de capacidad
        
        Args:
            roadmap: Roadmap normalizado
            threshold: Umbral de utilización (default: 50%)
            
        Returns:
            Lista de segmentos con utilización < threshold
        """
        underutilized = []
        
        for detail in roadmap.roadmapDetails:
            if detail.loadStatus == 'empty':
                underutilized.append(detail)
            elif detail.loadStatus == 'partial':
                # Calcular utilización del segmento
                total_capacity = roadmap.cisternCapacity
                utilization = detail.volumeRemaining / total_capacity if total_capacity > 0 else 0
                
                if utilization < threshold:
                    underutilized.append(detail)
        
        return underutilized
    
    @staticmethod
    def calculate_segment_midpoint(detail: RoadmapDetail) -> Dict[str, float]:
        """
        Calcula el punto medio geográfico de un segmento
        
        Args:
            detail: Detalle del roadmap (segmento)
            
        Returns:
            Dict con lat y lon del punto medio
        """
        mid_lat = (detail.origin.latitude + detail.destination.latitude) / 2
        mid_lon = (detail.origin.longitude + detail.destination.longitude) / 2
        
        return {
            'lat': mid_lat,
            'lon': mid_lon
        }
    
    @staticmethod
    def get_roadmap_summary(roadmap: Roadmap) -> Dict[str, Any]:
        """
        Genera un resumen del roadmap para análisis
        
        Args:
            roadmap: Roadmap normalizado
            
        Returns:
            Dict con resumen de métricas
        """
        empty_segments = RoadmapAdapter.extract_empty_segments(roadmap)
        underutilized_segments = RoadmapAdapter.extract_underutilized_segments(roadmap)
        
        return {
            'roadmapId': roadmap.roadmapId,
            'totalDistance': roadmap.totalDistance,
            'emptyDistance': roadmap.totalEmptyDistance,
            'emptyRatio': roadmap.emptyDistanceRatio,
            'utilizationRate': roadmap.utilizationRate,
            'totalSegments': len(roadmap.roadmapDetails),
            'emptySegments': len(empty_segments),
            'underutilizedSegments': len(underutilized_segments),
            'status': roadmap.status
        }
    
    @staticmethod
    def extract_clustering_points(roadmaps: List[Roadmap]) -> List[Dict[str, Any]]:
        """
        Extrae puntos para clustering desde roadmaps
        
        Args:
            roadmaps: Lista de roadmaps normalizados
            
        Returns:
            Lista de puntos con información para clustering
        """
        points = []
        
        for roadmap in roadmaps:
            # Extraer segmentos vacíos y subutilizados
            problematic_segments = (
                RoadmapAdapter.extract_empty_segments(roadmap) +
                RoadmapAdapter.extract_underutilized_segments(roadmap)
            )
            
            for segment in problematic_segments:
                midpoint = RoadmapAdapter.calculate_segment_midpoint(segment)
                
                points.append({
                    'roadmapId': roadmap.roadmapId,
                    'segmentId': segment.detailId,
                    'sequence': segment.sequence,
                    'lat': midpoint['lat'],
                    'lon': midpoint['lon'],
                    'distance': segment.distance,
                    'loadStatus': segment.loadStatus,
                    'volumeRemaining': segment.volumeRemaining,
                    'origin': segment.origin.name,
                    'destination': segment.destination.name,
                    'emptyDistance': segment.distance if segment.loadStatus == 'empty' else 0,
                    'underutilizedDistance': segment.distance if segment.loadStatus == 'partial' else 0
                })
        
        return points
    
    @staticmethod
    def calculate_roadmap_metrics(roadmaps: List[Roadmap]) -> Dict[str, Any]:
        """
        Calcula métricas agregadas de múltiples roadmaps
        
        Args:
            roadmaps: Lista de roadmaps
            
        Returns:
            Dict con métricas agregadas
        """
        total_distance = sum(r.totalDistance for r in roadmaps)
        loaded_distance = sum(r.totalLoadedDistance for r in roadmaps)
        empty_distance = sum(r.totalEmptyDistance for r in roadmaps)
        
        empty_return_trips = 0
        partial_load_trips = 0
        underutilized_segments = 0
        
        for roadmap in roadmaps:
            for detail in roadmap.roadmapDetails:
                if detail.loadStatus == 'empty':
                    empty_return_trips += 1
                elif detail.loadStatus == 'partial':
                    partial_load_trips += 1
                    
                    # Verificar si está subutilizado
                    utilization = detail.volumeRemaining / roadmap.cisternCapacity if roadmap.cisternCapacity > 0 else 0
                    if utilization < 0.5:
                        underutilized_segments += 1
        
        avg_utilization = sum(r.utilizationRate for r in roadmaps) / len(roadmaps) if roadmaps else 0
        
        return {
            'totalRoadmaps': len(roadmaps),
            'totalDistance': total_distance,
            'loadedDistance': loaded_distance,
            'emptyDistance': empty_distance,
            'emptyRatio': empty_distance / total_distance if total_distance > 0 else 0,
            'averageUtilization': avg_utilization,
            'underutilizedSegments': underutilized_segments,
            'emptyReturnTrips': empty_return_trips,
            'partialLoadTrips': partial_load_trips
        }
