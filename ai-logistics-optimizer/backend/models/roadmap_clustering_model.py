"""
Modelo de clustering para Roadmaps con múltiples destinos
"""

import numpy as np
from sklearn.cluster import KMeans
from typing import List, Dict, Any, Tuple
import logging

logger = logging.getLogger(__name__)


class RoadmapClusteringModel:
    """
    Modelo de clustering para identificar zonas estratégicas
    en roadmaps con múltiples paradas
    """
    
    def __init__(self, min_clusters: int = 2, max_clusters: int = 10):
        """
        Inicializa el modelo de clustering
        
        Args:
            min_clusters: Número mínimo de clusters
            max_clusters: Número máximo de clusters
        """
        self.min_clusters = min_clusters
        self.max_clusters = max_clusters
        self.model = None
        self.optimal_k = None
    
    def cluster_roadmap_segments(
        self,
        clustering_points: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Agrupa segmentos problemáticos de roadmaps en clusters
        
        Args:
            clustering_points: Lista de puntos extraídos de roadmaps
            
        Returns:
            Lista de clusters identificados
        """
        if not clustering_points:
            logger.warning("No hay puntos para clustering")
            return []
        
        # Extraer coordenadas
        coordinates = np.array([
            [point['lat'], point['lon']]
            for point in clustering_points
        ])
        
        # Determinar número óptimo de clusters
        optimal_k = self._determine_optimal_clusters(coordinates)
        self.optimal_k = optimal_k
        
        # Aplicar KMeans
        self.model = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
        labels = self.model.fit_predict(coordinates)
        
        # Agrupar puntos por cluster
        clusters_data = {}
        for idx, label in enumerate(labels):
            if label not in clusters_data:
                clusters_data[label] = []
            clusters_data[label].append(clustering_points[idx])
        
        # Generar información de clusters
        clusters = []
        for label, points in clusters_data.items():
            cluster_info = self._generate_cluster_info(label, points)
            clusters.append(cluster_info)
        
        logger.info(f"Identificados {len(clusters)} clusters de {len(clustering_points)} segmentos")
        
        return clusters
    
    def _determine_optimal_clusters(self, coordinates: np.ndarray) -> int:
        """
        Determina el número óptimo de clusters usando el método del codo
        
        Args:
            coordinates: Array de coordenadas
            
        Returns:
            Número óptimo de clusters
        """
        n_samples = len(coordinates)
        
        # Ajustar rango según cantidad de datos
        max_k = min(self.max_clusters, n_samples)
        min_k = min(self.min_clusters, max_k)
        
        if max_k <= min_k:
            return min_k
        
        # Calcular inercia para diferentes valores de k
        inertias = []
        k_range = range(min_k, max_k + 1)
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(coordinates)
            inertias.append(kmeans.inertia_)
        
        # Encontrar el codo usando segunda derivada
        if len(inertias) < 3:
            return min_k
        
        # Calcular segunda derivada
        second_derivatives = []
        for i in range(1, len(inertias) - 1):
            second_deriv = inertias[i - 1] - 2 * inertias[i] + inertias[i + 1]
            second_derivatives.append(second_deriv)
        
        # El codo es donde la segunda derivada es máxima
        elbow_idx = np.argmax(second_derivatives) + 1
        optimal_k = list(k_range)[elbow_idx]
        
        logger.info(f"Número óptimo de clusters: {optimal_k}")
        
        return optimal_k
    
    def _generate_cluster_info(
        self,
        label: int,
        points: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Genera información detallada de un cluster
        
        Args:
            label: Etiqueta del cluster
            points: Puntos pertenecientes al cluster
            
        Returns:
            Dict con información del cluster
        """
        # Calcular centro del cluster
        avg_lat = np.mean([p['lat'] for p in points])
        avg_lon = np.mean([p['lon'] for p in points])
        
        # Calcular distancia vacía promedio
        empty_distances = [p['emptyDistance'] for p in points if p['emptyDistance'] > 0]
        avg_empty_distance = np.mean(empty_distances) if empty_distances else 0
        
        # Identificar roadmaps afectados
        affected_roadmaps = list(set(p['roadmapId'] for p in points))
        
        # Determinar tipo de oportunidad
        empty_count = sum(1 for p in points if p['loadStatus'] == 'empty')
        partial_count = sum(1 for p in points if p['loadStatus'] == 'partial')
        
        if empty_count > partial_count:
            opportunity_type = 'empty_return'
            recommendation = 'Centro de redistribución para cargas de retorno'
        elif partial_count > empty_count:
            opportunity_type = 'underutilization'
            recommendation = 'Punto de consolidación de cargas'
        else:
            opportunity_type = 'mixed'
            recommendation = 'Hub logístico multi-propósito'
        
        # Calcular distancia total afectada
        total_distance = sum(p['distance'] for p in points)
        
        return {
            'lat': float(avg_lat),
            'lon': float(avg_lon),
            'count': len(points),
            'avgEmptyDistance': float(avg_empty_distance),
            'affectedRoadmaps': affected_roadmaps,
            'opportunityType': opportunity_type,
            'recommendation': recommendation,
            'totalDistance': float(total_distance),
            'emptySegments': empty_count,
            'partialSegments': partial_count,
            'segments': points  # Información detallada de segmentos
        }
    
    def calculate_cluster_impact(
        self,
        cluster: Dict[str, Any],
        all_points: List[Dict[str, Any]],
        radius_km: float = 50,
        efficiency_factor: float = 0.8
    ) -> Dict[str, Any]:
        """
        Calcula el impacto estimado de implementar un cluster
        
        Args:
            cluster: Información del cluster
            all_points: Todos los puntos de clustering
            radius_km: Radio de influencia en km
            efficiency_factor: Factor de eficiencia (0-1)
            
        Returns:
            Dict con estimación de impacto
        """
        cluster_lat = cluster['lat']
        cluster_lon = cluster['lon']
        
        # Encontrar puntos dentro del radio
        affected_points = []
        for point in all_points:
            distance = self._calculate_distance(
                cluster_lat, cluster_lon,
                point['lat'], point['lon']
            )
            if distance <= radius_km:
                affected_points.append(point)
        
        if not affected_points:
            return {
                'affectedRoadmaps': 0,
                'potentialSaving': 0,
                'estimatedCostSaving': 0,
                'co2Reduction': 0,
                'percentageReduction': 0
            }
        
        # Calcular ahorro potencial
        total_empty_distance = sum(p['emptyDistance'] for p in affected_points)
        total_underutilized_distance = sum(p['underutilizedDistance'] for p in affected_points)
        
        # Aplicar factor de eficiencia
        potential_saving = (total_empty_distance + total_underutilized_distance * 0.5) * efficiency_factor
        
        # Calcular reducción porcentual
        total_distance = sum(p['distance'] for p in affected_points)
        percentage_reduction = (potential_saving / total_distance * 100) if total_distance > 0 else 0
        
        # Estimaciones de costo y CO2
        # Supuestos: $20/km, 0.3 kg CO2/km
        cost_per_km = 20
        co2_per_km = 0.0003  # toneladas
        
        estimated_cost_saving = potential_saving * cost_per_km
        co2_reduction = potential_saving * co2_per_km
        
        # Roadmaps únicos afectados
        affected_roadmaps = list(set(p['roadmapId'] for p in affected_points))
        
        return {
            'affectedRoadmaps': len(affected_roadmaps),
            'potentialSaving': float(potential_saving),
            'estimatedCostSaving': float(estimated_cost_saving),
            'co2Reduction': float(co2_reduction),
            'percentageReduction': float(percentage_reduction)
        }
    
    @staticmethod
    def _calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calcula la distancia euclidiana ajustada entre dos puntos
        
        Args:
            lat1, lon1: Coordenadas del primer punto
            lat2, lon2: Coordenadas del segundo punto
            
        Returns:
            Distancia en kilómetros
        """
        # Aproximación: 1 grado de latitud ≈ 111 km
        # 1 grado de longitud ≈ 111 km * cos(latitud)
        lat_diff = (lat2 - lat1) * 111
        lon_diff = (lon2 - lon1) * 111 * np.cos(np.radians(lat1))
        
        distance = np.sqrt(lat_diff**2 + lon_diff**2)
        return distance
