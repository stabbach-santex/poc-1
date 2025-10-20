"""
Tests para el módulo DataAdapter
"""

import pytest
from adapters.data_adapter import DataAdapter, NormalizedRoute


class TestDataAdapter:
    """Tests para la clase DataAdapter"""
    
    def test_normalize_route_spanish_fields(self):
        """Test normalización con campos en español"""
        raw_route = {
            "truck_id": 1,
            "origen_lat": -34.6,
            "origen_lon": -58.4,
            "destino_lat": -33.0,
            "destino_lon": -60.0,
            "km_totales": 300,
            "km_vacios": 90
        }
        
        result = DataAdapter.normalize_route(raw_route)
        
        assert isinstance(result, NormalizedRoute)
        assert result.truckId == 1
        assert result.origin == [-34.6, -58.4]
        assert result.destination == [-33.0, -60.0]
        assert result.kmTotal == 300
        assert result.kmEmpty == 90
    
    def test_normalize_route_english_fields(self):
        """Test normalización con campos en inglés"""
        raw_route = {
            "truck_id": 2,
            "origin_lat": -32.0,
            "origin_lon": -63.0,
            "destination_lat": -33.5,
            "destination_lon": -61.0,
            "total_km": 280,
            "empty_km": 70
        }
        
        result = DataAdapter.normalize_route(raw_route)
        
        assert result.truckId == 2
        assert result.origin == [-32.0, -63.0]
        assert result.destination == [-33.5, -61.0]
        assert result.kmTotal == 280
        assert result.kmEmpty == 70
    
    def test_normalize_route_mixed_fields(self):
        """Test normalización con campos mixtos"""
        raw_route = {
            "truckId": 3,
            "origen_lat": -31.0,
            "origin_lon": -64.0,
            "destino_lat": -32.0,
            "destination_lon": -62.0,
            "kmTotal": 250,
            "km_vacios": 50
        }
        
        result = DataAdapter.normalize_route(raw_route)
        
        assert result.truckId == 3
        assert result.kmTotal == 250
        assert result.kmEmpty == 50
    
    def test_normalize_route_no_empty_km(self):
        """Test normalización sin km vacíos (asume 0)"""
        raw_route = {
            "truck_id": 4,
            "origin_lat": -30.0,
            "origin_lon": -65.0,
            "destination_lat": -31.0,
            "destination_lon": -63.0,
            "total_km": 200
        }
        
        result = DataAdapter.normalize_route(raw_route)
        
        assert result.kmEmpty == 0
    
    def test_normalize_route_missing_truck_id(self):
        """Test error cuando falta truck_id"""
        raw_route = {
            "origin_lat": -30.0,
            "origin_lon": -65.0,
            "destination_lat": -31.0,
            "destination_lon": -63.0,
            "total_km": 200
        }
        
        with pytest.raises(ValueError, match="No se encontró campo de truck_id"):
            DataAdapter.normalize_route(raw_route)
    
    def test_normalize_route_missing_origin(self):
        """Test error cuando faltan coordenadas de origen"""
        raw_route = {
            "truck_id": 5,
            "destination_lat": -31.0,
            "destination_lon": -63.0,
            "total_km": 200
        }
        
        with pytest.raises(ValueError, match="No se encontraron coordenadas de origen"):
            DataAdapter.normalize_route(raw_route)
    
    def test_normalize_route_invalid_empty_km(self):
        """Test error cuando kmEmpty > kmTotal"""
        raw_route = {
            "truck_id": 6,
            "origin_lat": -30.0,
            "origin_lon": -65.0,
            "destination_lat": -31.0,
            "destination_lon": -63.0,
            "total_km": 100,
            "empty_km": 150  # Mayor que total
        }
        
        with pytest.raises(ValueError, match="kmEmpty cannot be greater than kmTotal"):
            DataAdapter.normalize_route(raw_route)
    
    def test_normalize_routes_multiple(self):
        """Test normalización de múltiples rutas"""
        raw_routes = [
            {
                "truck_id": 1,
                "origen_lat": -34.6,
                "origen_lon": -58.4,
                "destino_lat": -33.0,
                "destino_lon": -60.0,
                "km_totales": 300,
                "km_vacios": 90
            },
            {
                "truck_id": 2,
                "origin_lat": -32.0,
                "origin_lon": -63.0,
                "destination_lat": -33.5,
                "destination_lon": -61.0,
                "total_km": 280,
                "empty_km": 70
            }
        ]
        
        results = DataAdapter.normalize_routes(raw_routes)
        
        assert len(results) == 2
        assert all(isinstance(r, NormalizedRoute) for r in results)
        assert results[0].truckId == 1
        assert results[1].truckId == 2
    
    def test_normalize_routes_empty_list(self):
        """Test error con lista vacía"""
        with pytest.raises(ValueError, match="La lista de rutas está vacía"):
            DataAdapter.normalize_routes([])
    
    def test_to_dict_list(self):
        """Test conversión a lista de diccionarios"""
        raw_routes = [
            {
                "truck_id": 1,
                "origin_lat": -34.6,
                "origin_lon": -58.4,
                "destination_lat": -33.0,
                "destination_lon": -60.0,
                "total_km": 300,
                "empty_km": 90
            }
        ]
        
        normalized = DataAdapter.normalize_routes(raw_routes)
        dict_list = DataAdapter.to_dict_list(normalized)
        
        assert isinstance(dict_list, list)
        assert len(dict_list) == 1
        assert isinstance(dict_list[0], dict)
        assert dict_list[0]['truckId'] == 1
        assert dict_list[0]['kmTotal'] == 300
