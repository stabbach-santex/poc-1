"""
Tests para el módulo OptimizationService
"""

import pytest
from services.optimization_service import OptimizationService


class TestOptimizationService:
    """Tests para la clase OptimizationService"""
    
    def test_analyze_routes_success(self):
        """Test análisis exitoso de rutas"""
        service = OptimizationService()
        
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
        
        result = service.analyze_routes(raw_routes)
        
        assert 'clusters' in result
        assert 'metrics' in result
        assert isinstance(result['clusters'], list)
        assert isinstance(result['metrics'], dict)
        
        # Verificar métricas
        metrics = result['metrics']
        assert 'totalKm' in metrics
        assert 'emptyKm' in metrics
        assert 'emptyRatio' in metrics
        
        assert metrics['totalKm'] == 580  # 300 + 280
        assert metrics['emptyKm'] == 160  # 90 + 70
        assert metrics['emptyRatio'] == pytest.approx(160/580, rel=0.01)
    
    def test_analyze_routes_invalid_data(self):
        """Test análisis con datos inválidos"""
        service = OptimizationService()
        
        raw_routes = [
            {
                "invalid_field": "value"
            }
        ]
        
        with pytest.raises(ValueError):
            service.analyze_routes(raw_routes)
    
    def test_calculate_metrics(self):
        """Test cálculo de métricas"""
        service = OptimizationService()
        
        from adapters.data_adapter import NormalizedRoute
        
        routes = [
            NormalizedRoute(
                truckId=1,
                origin=[-34.6, -58.4],
                destination=[-33.0, -60.0],
                kmTotal=300,
                kmEmpty=90
            ),
            NormalizedRoute(
                truckId=2,
                origin=[-32.0, -63.0],
                destination=[-33.5, -61.0],
                kmTotal=200,
                kmEmpty=50
            )
        ]
        
        metrics = service._calculate_metrics(routes)
        
        assert metrics['totalKm'] == 500
        assert metrics['emptyKm'] == 140
        assert metrics['emptyRatio'] == pytest.approx(0.28, rel=0.01)
    
    def test_calculate_impact_with_affected_routes(self):
        """Test cálculo de impacto con rutas afectadas"""
        service = OptimizationService()
        
        cluster = {
            "lat": -34.0,
            "lon": -59.0
        }
        
        raw_routes = [
            {
                "truck_id": 1,
                "origin_lat": -34.6,
                "origin_lon": -58.4,
                "destination_lat": -33.4,
                "destination_lon": -59.6,
                "total_km": 300,
                "empty_km": 90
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
        
        result = service.calculate_impact(
            cluster=cluster,
            raw_routes=raw_routes,
            radius=100
        )
        
        assert 'estimatedSavings' in result
        savings = result['estimatedSavings']
        
        assert 'kmSaved' in savings
        assert 'percentageReduction' in savings
        assert 'affectedRoutes' in savings
        
        assert savings['kmSaved'] > 0
        assert savings['percentageReduction'] > 0
        assert savings['affectedRoutes'] > 0
    
    def test_calculate_impact_no_affected_routes(self):
        """Test cálculo de impacto sin rutas afectadas"""
        service = OptimizationService()
        
        cluster = {
            "lat": -20.0,  # Muy lejos de las rutas
            "lon": -50.0
        }
        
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
        
        result = service.calculate_impact(
            cluster=cluster,
            raw_routes=raw_routes,
            radius=50
        )
        
        savings = result['estimatedSavings']
        
        assert savings['kmSaved'] == 0
        assert savings['percentageReduction'] == 0
        assert savings['affectedRoutes'] == 0
    
    def test_calculate_impact_custom_radius(self):
        """Test cálculo de impacto con radio personalizado"""
        service = OptimizationService()
        
        cluster = {
            "lat": -34.0,
            "lon": -59.0
        }
        
        raw_routes = [
            {
                "truck_id": 1,
                "origin_lat": -34.6,
                "origin_lon": -58.4,
                "destination_lat": -33.4,
                "destination_lon": -59.6,
                "total_km": 300,
                "empty_km": 100
            }
        ]
        
        # Con radio pequeño, no debería afectar rutas
        result_small = service.calculate_impact(
            cluster=cluster,
            raw_routes=raw_routes,
            radius=10
        )
        
        # Con radio grande, debería afectar rutas
        result_large = service.calculate_impact(
            cluster=cluster,
            raw_routes=raw_routes,
            radius=200
        )
        
        # El radio grande debe tener más impacto
        assert result_large['estimatedSavings']['kmSaved'] >= result_small['estimatedSavings']['kmSaved']
    
    def test_get_route_details(self):
        """Test obtención de detalles de rutas"""
        service = OptimizationService()
        
        from adapters.data_adapter import NormalizedRoute
        
        routes = [
            NormalizedRoute(
                truckId=1,
                origin=[-34.6, -58.4],
                destination=[-33.0, -60.0],
                kmTotal=300,
                kmEmpty=90
            ),
            NormalizedRoute(
                truckId=2,
                origin=[-32.0, -63.0],
                destination=[-33.5, -61.0],
                kmTotal=200,
                kmEmpty=0
            )
        ]
        
        details = service.get_route_details(routes)
        
        assert len(details) == 2
        assert details[0]['truckId'] == 1
        assert details[0]['hasEmptyKm'] is True
        assert details[1]['truckId'] == 2
        assert details[1]['hasEmptyKm'] is False
