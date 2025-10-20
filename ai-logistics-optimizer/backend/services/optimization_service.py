"""
Optimization Service Module
Orquesta el proceso de análisis: normalización, clustering y cálculo de métricas.
Incluye cálculo de ROI estimado para clusters seleccionados.
"""

from typing import List, Dict, Any, Optional
import logging
from adapters.data_adapter import DataAdapter, NormalizedRoute
from models.clustering_model import ClusteringModel, Cluster

logger = logging.getLogger(__name__)


class Metrics(Dict[str, Any]):
    """Métricas agregadas del análisis"""
    def __init__(self, totalKm: float, emptyKm: float, emptyRatio: float):
        super().__init__(
            totalKm=totalKm,
            emptyKm=emptyKm,
            emptyRatio=emptyRatio
        )


class AnalysisResult(Dict[str, Any]):
    """Resultado del análisis completo"""
    def __init__(self, clusters: List[Cluster], metrics: Metrics):
        super().__init__(
            clusters=clusters,
            metrics=metrics
        )


class ImpactEstimation(Dict[str, Any]):
    """Estimación de impacto de implementar un cluster"""
    def __init__(self, kmSaved: float, percentageReduction: float, affectedRoutes: int):
        super().__init__(
            kmSaved=kmSaved,
            percentageReduction=percentageReduction,
            affectedRoutes=affectedRoutes
        )


class OptimizationService:
    """
    Servicio principal que orquesta el análisis de optimización.
    
    Flujo:
    1. Normalizar datos de entrada
    2. Aplicar clustering
    3. Calcular métricas agregadas
    4. (Opcional) Calcular impacto de clusters
    """

    def __init__(self):
        self.adapter = DataAdapter()
        self.clustering_model = ClusteringModel(min_clusters=2, max_clusters=10)

    def analyze_routes(self, raw_routes: List[Dict[str, Any]]) -> AnalysisResult:
        """
        Analiza rutas y genera clusters con métricas.
        
        Args:
            raw_routes: Lista de rutas en formato arbitrario
            
        Returns:
            AnalysisResult con clusters y métricas
            
        Raises:
            ValueError: Si los datos son inválidos
        """
        logger.info(f"Iniciando análisis de {len(raw_routes)} rutas")
        
        # Paso 1: Normalizar datos
        try:
            normalized_routes = self.adapter.normalize_routes(raw_routes)
            logger.info(f"Rutas normalizadas: {len(normalized_routes)}")
        except Exception as e:
            logger.error(f"Error al normalizar rutas: {str(e)}")
            raise ValueError(f"Error en normalización de datos: {str(e)}")
        
        # Paso 2: Calcular métricas
        metrics = self._calculate_metrics(normalized_routes)
        logger.info(f"Métricas calculadas: {metrics}")
        
        # Paso 3: Aplicar clustering
        routes_dict = self.adapter.to_dict_list(normalized_routes)
        try:
            clusters = self.clustering_model.cluster_routes(routes_dict)
            logger.info(f"Clusters identificados: {len(clusters)}")
        except Exception as e:
            logger.error(f"Error en clustering: {str(e)}")
            # Si falla el clustering, retornar métricas sin clusters
            clusters = []
        
        result = AnalysisResult(clusters=clusters, metrics=metrics)
        logger.info("Análisis completado exitosamente")
        return result

    def _calculate_metrics(self, normalized_routes: List[NormalizedRoute]) -> Metrics:
        """
        Calcula métricas agregadas de las rutas.
        
        Args:
            normalized_routes: Lista de rutas normalizadas
            
        Returns:
            Metrics con totalKm, emptyKm y emptyRatio
        """
        total_km = sum(route.kmTotal for route in normalized_routes)
        empty_km = sum(route.kmEmpty for route in normalized_routes)
        empty_ratio = empty_km / total_km if total_km > 0 else 0
        
        return Metrics(
            totalKm=round(total_km, 2),
            emptyKm=round(empty_km, 2),
            emptyRatio=round(empty_ratio, 4)
        )

    def calculate_impact(
        self,
        cluster: Dict[str, float],
        raw_routes: List[Dict[str, Any]],
        radius: float = 50.0,
        efficiency_factor: float = 0.8
    ) -> Dict[str, Any]:
        """
        Calcula el impacto estimado de implementar un cluster.
        
        Heurística:
        - Identifica rutas cuyo punto medio está dentro del radio del cluster
        - Asume que se puede reducir el efficiency_factor (80%) de los km vacíos
        - Calcula ahorro total y porcentaje de reducción
        
        Args:
            cluster: Diccionario con lat, lon del cluster
            raw_routes: Lista de rutas en formato arbitrario
            radius: Radio de influencia en km (default: 50)
            efficiency_factor: Factor de eficiencia de reducción (default: 0.8 = 80%)
            
        Returns:
            Diccionario con estimatedSavings
        """
        logger.info(f"Calculando impacto para cluster en ({cluster['lat']}, {cluster['lon']}) con radio {radius}km")
        
        # Normalizar rutas
        try:
            normalized_routes = self.adapter.normalize_routes(raw_routes)
        except Exception as e:
            logger.error(f"Error al normalizar rutas para cálculo de impacto: {str(e)}")
            raise ValueError(f"Error en normalización: {str(e)}")
        
        cluster_point = (cluster['lat'], cluster['lon'])
        affected_routes = []
        total_empty_km = sum(route.kmEmpty for route in normalized_routes)
        
        # Identificar rutas afectadas
        for route in normalized_routes:
            if route.kmEmpty <= 0:
                continue
            
            # Calcular punto medio de la ruta
            mid_lat, mid_lon = self.clustering_model.calculate_midpoint(
                route.origin,
                route.destination
            )
            route_midpoint = (mid_lat, mid_lon)
            
            # Calcular distancia al cluster
            distance = self.clustering_model.calculate_distance(cluster_point, route_midpoint)
            
            if distance <= radius:
                affected_routes.append(route)
        
        # Calcular ahorro
        if not affected_routes:
            logger.info("No hay rutas afectadas dentro del radio del cluster")
            return {
                "estimatedSavings": ImpactEstimation(
                    kmSaved=0.0,
                    percentageReduction=0.0,
                    affectedRoutes=0
                )
            }
        
        # Ahorro = suma de km vacíos de rutas afectadas * factor de eficiencia
        km_saved = sum(route.kmEmpty for route in affected_routes) * efficiency_factor
        percentage_reduction = (km_saved / total_empty_km * 100) if total_empty_km > 0 else 0
        
        logger.info(
            f"Impacto estimado: {km_saved:.2f} km ahorrados "
            f"({percentage_reduction:.2f}% reducción) en {len(affected_routes)} rutas"
        )
        
        return {
            "estimatedSavings": ImpactEstimation(
                kmSaved=round(km_saved, 2),
                percentageReduction=round(percentage_reduction, 2),
                affectedRoutes=len(affected_routes)
            )
        }

    def get_route_details(self, normalized_routes: List[NormalizedRoute]) -> List[Dict[str, Any]]:
        """
        Obtiene detalles de rutas para visualización.
        
        Args:
            normalized_routes: Lista de rutas normalizadas
            
        Returns:
            Lista de diccionarios con detalles de rutas
        """
        details = []
        for route in normalized_routes:
            details.append({
                "truckId": route.truckId,
                "origin": route.origin,
                "destination": route.destination,
                "kmTotal": route.kmTotal,
                "kmEmpty": route.kmEmpty,
                "hasEmptyKm": route.kmEmpty > 0
            })
        return details
