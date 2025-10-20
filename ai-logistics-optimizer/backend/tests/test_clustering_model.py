"""
Tests para el módulo ClusteringModel
"""

import pytest
from models.clustering_model import ClusteringModel, Cluster


class TestClusteringModel:
    """Tests para la clase ClusteringModel"""
    
    def test_calculate_midpoint(self):
        """Test cálculo de punto medio"""
        origin = [-34.6, -58.4]
        destination = [-33.0, -60.0]
        
        mid_lat, mid_lon = ClusteringModel.calculate_midpoint(origin, destination)
        
        assert mid_lat == pytest.approx(-33.8, rel=0.01)
        assert mid_lon == pytest.approx(-59.2, rel=0.01)
    
    def test_calculate_distance(self):
        """Test cálculo de distancia"""
        point1 = (-34.6, -58.4)
        point2 = (-33.0, -60.0)
        
        distance = ClusteringModel.calculate_distance(point1, point2)
        
        # Distancia aproximada entre Buenos Aires y zona cercana
        assert distance > 0
        assert distance < 500  # Razonable para Argentina
    
    def test_cluster_routes_two_clear_zones(self):
        """Test clustering con 2 zonas claras"""
        model = ClusteringModel(min_clusters=2, max_clusters=5)
        
        # Crear rutas en dos zonas distintas
        routes = []
        
        # Zona 1: Buenos Aires (10 rutas)
        for i in range(10):
            routes.append({
                'truckId': i,
                'origin': [-34.6 + i*0.1, -58.4 + i*0.1],
                'destination': [-34.5 + i*0.1, -58.3 + i*0.1],
                'kmTotal': 100,
                'kmEmpty': 30
            })
        
        # Zona 2: Córdoba (10 rutas)
        for i in range(10, 20):
            routes.append({
                'truckId': i,
                'origin': [-31.4 + (i-10)*0.1, -64.2 + (i-10)*0.1],
                'destination': [-31.3 + (i-10)*0.1, -64.1 + (i-10)*0.1],
                'kmTotal': 100,
                'kmEmpty': 40
            })
        
        clusters = model.cluster_routes(routes)
        
        # Debe identificar 2 clusters
        assert len(clusters) >= 2
        assert all(isinstance(c, dict) for c in clusters)
        assert all('lat' in c and 'lon' in c for c in clusters)
        assert all('count' in c and 'avgEmptyKm' in c for c in clusters)
        
        # Verificar que los counts suman el total de rutas con km vacíos
        total_count = sum(c['count'] for c in clusters)
        assert total_count == 20
    
    def test_cluster_routes_no_empty_km(self):
        """Test clustering sin rutas con km vacíos"""
        model = ClusteringModel()
        
        routes = [
            {
                'truckId': 1,
                'origin': [-34.6, -58.4],
                'destination': [-33.0, -60.0],
                'kmTotal': 100,
                'kmEmpty': 0
            },
            {
                'truckId': 2,
                'origin': [-32.0, -63.0],
                'destination': [-33.5, -61.0],
                'kmTotal': 150,
                'kmEmpty': 0
            }
        ]
        
        clusters = model.cluster_routes(routes)
        
        # No debe haber clusters si no hay km vacíos
        assert len(clusters) == 0
    
    def test_cluster_routes_few_routes(self):
        """Test clustering con pocas rutas"""
        model = ClusteringModel(min_clusters=2)
        
        routes = [
            {
                'truckId': 1,
                'origin': [-34.6, -58.4],
                'destination': [-33.0, -60.0],
                'kmTotal': 100,
                'kmEmpty': 30
            }
        ]
        
        clusters = model.cluster_routes(routes)
        
        # Debe crear un único cluster
        assert len(clusters) == 1
        assert clusters[0]['count'] == 1
        assert clusters[0]['avgEmptyKm'] == 30
    
    def test_cluster_routes_avg_empty_km(self):
        """Test que avgEmptyKm se calcula correctamente"""
        model = ClusteringModel(min_clusters=1, max_clusters=2)
        
        # Crear rutas cercanas con diferentes km vacíos
        routes = [
            {
                'truckId': 1,
                'origin': [-34.6, -58.4],
                'destination': [-34.5, -58.3],
                'kmTotal': 100,
                'kmEmpty': 20
            },
            {
                'truckId': 2,
                'origin': [-34.7, -58.5],
                'destination': [-34.6, -58.4],
                'kmTotal': 100,
                'kmEmpty': 40
            },
            {
                'truckId': 3,
                'origin': [-34.8, -58.6],
                'destination': [-34.7, -58.5],
                'kmTotal': 100,
                'kmEmpty': 30
            }
        ]
        
        clusters = model.cluster_routes(routes)
        
        # Debe haber al menos un cluster
        assert len(clusters) >= 1
        
        # El promedio debe estar entre 20 y 40
        for cluster in clusters:
            assert 20 <= cluster['avgEmptyKm'] <= 40
    
    def test_cluster_routes_coordinates_valid(self):
        """Test que las coordenadas de clusters son válidas"""
        model = ClusteringModel()
        
        routes = []
        for i in range(15):
            routes.append({
                'truckId': i,
                'origin': [-34.6 + i*0.1, -58.4 + i*0.1],
                'destination': [-34.5 + i*0.1, -58.3 + i*0.1],
                'kmTotal': 100,
                'kmEmpty': 30
            })
        
        clusters = model.cluster_routes(routes)
        
        # Verificar que las coordenadas son válidas
        for cluster in clusters:
            assert -90 <= cluster['lat'] <= 90
            assert -180 <= cluster['lon'] <= 180
