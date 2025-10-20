"""
Data Adapter Module
Normaliza diferentes formatos de entrada a un esquema estándar.
Soporta campos en español, inglés y variaciones comunes.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field, validator
import logging

logger = logging.getLogger(__name__)


class NormalizedRoute(BaseModel):
    """Esquema normalizado de una ruta"""
    truckId: int
    origin: List[float] = Field(..., min_items=2, max_items=2)
    destination: List[float] = Field(..., min_items=2, max_items=2)
    kmTotal: float = Field(..., ge=0)
    kmEmpty: float = Field(..., ge=0)

    @validator('kmEmpty')
    def validate_empty_km(cls, v, values):
        """Valida que kmEmpty no sea mayor que kmTotal"""
        if 'kmTotal' in values and v > values['kmTotal']:
            raise ValueError('kmEmpty cannot be greater than kmTotal')
        return v


class DataAdapter:
    """
    Adaptador que normaliza diferentes formatos de entrada.
    
    Soporta múltiples variaciones de nombres de campos:
    - truck_id, truckId, camion_id, id_camion
    - origin_lat, origen_lat, lat_origen, originLat
    - origin_lon, origen_lon, lon_origen, originLon
    - destination_lat, destino_lat, lat_destino, destinationLat
    - destination_lon, destino_lon, lon_destino, destinationLon
    - km_totales, total_km, kmTotal, km_total
    - km_vacios, empty_km, kmEmpty, km_empty
    """

    # Mapeos de campos posibles
    TRUCK_ID_FIELDS = ['truck_id', 'truckId', 'camion_id', 'id_camion', 'id']
    ORIGIN_LAT_FIELDS = ['origin_lat', 'origen_lat', 'lat_origen', 'originLat', 'origin_latitude']
    ORIGIN_LON_FIELDS = ['origin_lon', 'origen_lon', 'lon_origen', 'originLon', 'origin_longitude']
    DEST_LAT_FIELDS = ['destination_lat', 'destino_lat', 'lat_destino', 'destinationLat', 'destination_latitude']
    DEST_LON_FIELDS = ['destination_lon', 'destino_lon', 'lon_destino', 'destinationLon', 'destination_longitude']
    TOTAL_KM_FIELDS = ['km_totales', 'total_km', 'kmTotal', 'km_total', 'totalKm', 'distance']
    EMPTY_KM_FIELDS = ['km_vacios', 'empty_km', 'kmEmpty', 'km_empty', 'emptyKm', 'empty_distance']

    @staticmethod
    def _find_field_value(data: Dict[str, Any], possible_fields: List[str]) -> Optional[Any]:
        """
        Busca el primer campo que exista en los datos.
        
        Args:
            data: Diccionario con los datos de entrada
            possible_fields: Lista de posibles nombres de campo
            
        Returns:
            Valor del campo encontrado o None
        """
        for field in possible_fields:
            if field in data:
                return data[field]
        return None

    @classmethod
    def normalize_route(cls, raw_route: Dict[str, Any]) -> NormalizedRoute:
        """
        Normaliza una ruta individual al esquema estándar.
        
        Args:
            raw_route: Diccionario con datos de ruta en formato arbitrario
            
        Returns:
            NormalizedRoute con datos normalizados
            
        Raises:
            ValueError: Si faltan campos requeridos
        """
        # Extraer truck_id
        truck_id = cls._find_field_value(raw_route, cls.TRUCK_ID_FIELDS)
        if truck_id is None:
            raise ValueError(f"No se encontró campo de truck_id en: {list(raw_route.keys())}")

        # Extraer coordenadas de origen
        origin_lat = cls._find_field_value(raw_route, cls.ORIGIN_LAT_FIELDS)
        origin_lon = cls._find_field_value(raw_route, cls.ORIGIN_LON_FIELDS)
        if origin_lat is None or origin_lon is None:
            raise ValueError(f"No se encontraron coordenadas de origen en: {list(raw_route.keys())}")

        # Extraer coordenadas de destino
        dest_lat = cls._find_field_value(raw_route, cls.DEST_LAT_FIELDS)
        dest_lon = cls._find_field_value(raw_route, cls.DEST_LON_FIELDS)
        if dest_lat is None or dest_lon is None:
            raise ValueError(f"No se encontraron coordenadas de destino en: {list(raw_route.keys())}")

        # Extraer kilómetros
        km_total = cls._find_field_value(raw_route, cls.TOTAL_KM_FIELDS)
        km_empty = cls._find_field_value(raw_route, cls.EMPTY_KM_FIELDS)
        
        if km_total is None:
            raise ValueError(f"No se encontró campo de km totales en: {list(raw_route.keys())}")
        
        # km_empty puede ser 0 si no existe
        if km_empty is None:
            km_empty = 0
            logger.debug(f"No se encontró km_empty para truck {truck_id}, asumiendo 0")

        try:
            normalized = NormalizedRoute(
                truckId=int(truck_id),
                origin=[float(origin_lat), float(origin_lon)],
                destination=[float(dest_lat), float(dest_lon)],
                kmTotal=float(km_total),
                kmEmpty=float(km_empty)
            )
            logger.debug(f"Ruta normalizada: truck {truck_id}")
            return normalized
        except Exception as e:
            raise ValueError(f"Error al normalizar ruta: {str(e)}")

    @classmethod
    def normalize_routes(cls, raw_routes: List[Dict[str, Any]]) -> List[NormalizedRoute]:
        """
        Normaliza una lista de rutas.
        
        Args:
            raw_routes: Lista de diccionarios con rutas en formato arbitrario
            
        Returns:
            Lista de NormalizedRoute
            
        Raises:
            ValueError: Si alguna ruta no puede ser normalizada
        """
        if not raw_routes:
            raise ValueError("La lista de rutas está vacía")

        normalized_routes = []
        errors = []

        for idx, raw_route in enumerate(raw_routes):
            try:
                normalized = cls.normalize_route(raw_route)
                normalized_routes.append(normalized)
            except Exception as e:
                error_msg = f"Error en ruta {idx}: {str(e)}"
                errors.append(error_msg)
                logger.error(error_msg)

        if errors:
            # Si hay errores pero también rutas válidas, logueamos advertencia
            if normalized_routes:
                logger.warning(f"Se normalizaron {len(normalized_routes)} rutas con {len(errors)} errores")
            else:
                # Si no hay ninguna ruta válida, lanzamos excepción
                raise ValueError(f"No se pudo normalizar ninguna ruta. Errores: {'; '.join(errors)}")

        logger.info(f"Se normalizaron {len(normalized_routes)} rutas exitosamente")
        return normalized_routes

    @classmethod
    def to_dict_list(cls, normalized_routes: List[NormalizedRoute]) -> List[Dict[str, Any]]:
        """
        Convierte lista de NormalizedRoute a lista de diccionarios.
        
        Args:
            normalized_routes: Lista de rutas normalizadas
            
        Returns:
            Lista de diccionarios
        """
        return [route.dict() for route in normalized_routes]
