"""
Clustering Model Module
Implementa algoritmos de clustering para identificar zonas estratégicas.
Utiliza KMeans con selección automática de clusters basada en el método del codo.
"""

from typing import List, Dict, Any, Tuple
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import logging

logger = logging.getLogger(__name__)


class Cluster(Dict[str, Any]):
    """Representa un cluster identificado"""
    def __init__(self, lat: float, lon: float, count: int, avgEmptyKm: float):
        super().__init__(
            lat=lat,
            lon=lon,
            count=count,
            avgEmptyKm=avgEmptyKm
        )


class ClusteringModel:
    """
    Modelo de clustering para identificar zonas estratégicas.
    
    Estrategia:
    1. Filtrar rutas con kmEmpty > 0
    2. Calcular punto medio de cada ruta
    3. Aplicar KMeans con n_clusters óptimo
    4. Calcular estadísticas por cluster
    """

    def __init__(self, min_clusters: int = 2, max_clusters: int = 10):
        """
        Inicializa el modelo de clustering.
        
        Args:
            min_clusters: Número mínimo de clusters
            max_clusters: Número máximo de clusters
        """
        self.min_clusters = min_clusters
        self.max_clusters = max_clusters

    @staticmethod
    def calculate_midpoint(origin: List[float], destination: List[float]) -> Tuple[float, float]:
        """
        Calcula el punto medio entre origen y destino.
        
        Args:
            origin: [lat, lon] del origen
            destination: [lat, lon] del destino
            
        Returns:
            Tupla (lat, lon) del punto medio
        """
        mid_lat = (origin[0] + destination[0]) / 2
        mid_lon = (origin[1] + destination[1]) / 2
        return mid_lat, mid_lon

    def _determine_optimal_clusters(self, points: np.ndarray) -> int:
        """
        Determina el número óptimo de clusters usando método del codo simplificado.
        
        Args:
            points: Array de puntos [n_samples, 2]
            
        Returns:
            Número óptimo de clusters
        """
        n_samples = len(points)
        
        # Ajustar límites según cantidad de datos
        max_k = min(self.max_clusters, n_samples // 3, 10)
        min_k = min(self.min_clusters, max_k)
        
        if max_k < min_k:
            logger.warning(f"Pocos datos ({n_samples} puntos), usando 1 cluster")
            return 1
        
        if max_k == min_k:
            return min_k

        # Calcular inercia para diferentes valores de k
        inertias = []
        k_range = range(min_k, max_k + 1)
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(points)
            inertias.append(kmeans.inertia_)
        
        # Método del codo: buscar el punto donde la reducción de inercia disminuye
        if len(inertias) < 3:
            optimal_k = min_k
        else:
            # Calcular diferencias de segundo orden
            deltas = np.diff(inertias)
            second_deltas = np.diff(deltas)
            
            # El codo está donde el cambio es más pronunciado
            if len(second_deltas) > 0:
                elbow_idx = np.argmax(second_deltas) + min_k
                optimal_k = min(elbow_idx, max_k)
            else:
                optimal_k = min_k
        
        logger.info(f"Número óptimo de clusters determinado: {optimal_k} (de {n_samples} puntos)")
        return optimal_k

    def cluster_routes(self, normalized_routes: List[Dict[str, Any]]) -> List[Cluster]:
        """
        Agrupa rutas en clusters basándose en puntos medios de rutas con km vacíos.
        
        Args:
            normalized_routes: Lista de rutas normalizadas
            
        Returns:
            Lista de Cluster con información agregada
        """
        # Filtrar rutas con km vacíos
        routes_with_empty = [r for r in normalized_routes if r['kmEmpty'] > 0]
        
        if not routes_with_empty:
            logger.warning("No hay rutas con kilómetros vacíos para analizar")
            return []
        
        if len(routes_with_empty) < self.min_clusters:
            logger.warning(f"Solo {len(routes_with_empty)} rutas con km vacíos, insuficiente para clustering")
            # Retornar un único cluster con el promedio de todas las rutas
            return self._create_single_cluster(routes_with_empty)
        
        # Calcular puntos medios
        midpoints = []
        for route in routes_with_empty:
            mid_lat, mid_lon = self.calculate_midpoint(route['origin'], route['destination'])
            midpoints.append([mid_lat, mid_lon])
        
        points = np.array(midpoints)
        
        # Determinar número óptimo de clusters
        n_clusters = self._determine_optimal_clusters(points)
        
        if n_clusters == 1:
            return self._create_single_cluster(routes_with_empty)
        
        # Aplicar KMeans
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        labels = kmeans.fit_predict(points)
        centers = kmeans.cluster_centers_
        
        # Calcular estadísticas por cluster
        clusters = []
        for cluster_id in range(n_clusters):
            # Rutas pertenecientes a este cluster
            cluster_routes = [
                routes_with_empty[i] 
                for i, label in enumerate(labels) 
                if label == cluster_id
            ]
            
            if not cluster_routes:
                continue
            
            # Calcular promedio de km vacíos
            avg_empty_km = np.mean([r['kmEmpty'] for r in cluster_routes])
            
            cluster = Cluster(
                lat=float(centers[cluster_id][0]),
                lon=float(centers[cluster_id][1]),
                count=len(cluster_routes),
                avgEmptyKm=float(avg_empty_km)
            )
            clusters.append(cluster)
        
        logger.info(f"Se identificaron {len(clusters)} clusters de {len(routes_with_empty)} rutas con km vacíos")
        return clusters

    def _create_single_cluster(self, routes: List[Dict[str, Any]]) -> List[Cluster]:
        """
        Crea un único cluster con el promedio de todas las rutas.
        
        Args:
            routes: Lista de rutas
            
        Returns:
            Lista con un único cluster
        """
        midpoints = []
        for route in routes:
            mid_lat, mid_lon = self.calculate_midpoint(route['origin'], route['destination'])
            midpoints.append([mid_lat, mid_lon])
        
        points = np.array(midpoints)
        center_lat = float(np.mean(points[:, 0]))
        center_lon = float(np.mean(points[:, 1]))
        avg_empty_km = float(np.mean([r['kmEmpty'] for r in routes]))
        
        cluster = Cluster(
            lat=center_lat,
            lon=center_lon,
            count=len(routes),
            avgEmptyKm=avg_empty_km
        )
        
        return [cluster]

    @staticmethod
    def calculate_distance(point1: Tuple[float, float], point2: Tuple[float, float]) -> float:
        """
        Calcula distancia euclidiana aproximada entre dos puntos (lat, lon).
        
        Para distancias cortas, esta aproximación es suficiente.
        Para mayor precisión se podría usar la fórmula de Haversine.
        
        Args:
            point1: (lat, lon) del primer punto
            point2: (lat, lon) del segundo punto
            
        Returns:
            Distancia aproximada en km
        """
        lat1, lon1 = point1
        lat2, lon2 = point2
        
        # Aproximación: 1 grado ≈ 111 km
        # Ajustar longitud por latitud
        lat_avg = (lat1 + lat2) / 2
        lat_diff = (lat2 - lat1) * 111
        lon_diff = (lon2 - lon1) * 111 * np.cos(np.radians(lat_avg))
        
        distance = np.sqrt(lat_diff**2 + lon_diff**2)
        return float(distance)
