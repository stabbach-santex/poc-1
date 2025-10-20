"""
Mock Data Generator
Genera datasets realistas de rutas para testing y demo.
Simula rutas en Argentina con diferentes escenarios.
"""

import json
import random
import argparse
from typing import List, Dict, Any


class MockDataGenerator:
    """Generador de datos mock para rutas logísticas"""
    
    # Ciudades principales de Argentina con coordenadas aproximadas
    CITIES = {
        "Buenos Aires": (-34.6037, -58.3816),
        "Córdoba": (-31.4201, -64.1888),
        "Rosario": (-32.9468, -60.6393),
        "Mendoza": (-32.8895, -68.8458),
        "San Miguel de Tucumán": (-26.8083, -65.2176),
        "La Plata": (-34.9215, -57.9545),
        "Mar del Plata": (-38.0055, -57.5426),
        "Salta": (-24.7859, -65.4117),
        "Santa Fe": (-31.6107, -60.6973),
        "San Juan": (-31.5375, -68.5364),
        "Resistencia": (-27.4514, -58.9867),
        "Neuquén": (-38.9516, -68.0591),
        "Posadas": (-27.3671, -55.8961),
        "Bahía Blanca": (-38.7183, -62.2663),
        "Paraná": (-31.7413, -60.5115),
    }
    
    def __init__(self, empty_ratio: float = 0.6):
        """
        Inicializa el generador.
        
        Args:
            empty_ratio: Proporción de rutas con km vacíos (0.0 a 1.0)
        """
        self.empty_ratio = empty_ratio
        self.city_names = list(self.CITIES.keys())
    
    def _calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calcula distancia aproximada entre dos puntos.
        
        Args:
            lat1, lon1: Coordenadas del primer punto
            lat2, lon2: Coordenadas del segundo punto
            
        Returns:
            Distancia aproximada en km
        """
        import math
        
        # Aproximación simple: 1 grado ≈ 111 km
        lat_diff = (lat2 - lat1) * 111
        lon_diff = (lon2 - lon1) * 111 * math.cos(math.radians((lat1 + lat2) / 2))
        
        distance = math.sqrt(lat_diff**2 + lon_diff**2)
        return max(distance, 10)  # Mínimo 10 km
    
    def generate_route(self, truck_id: int, use_spanish: bool = True) -> Dict[str, Any]:
        """
        Genera una ruta individual.
        
        Args:
            truck_id: ID del camión
            use_spanish: Si True, usa nombres de campos en español
            
        Returns:
            Diccionario con datos de la ruta
        """
        # Seleccionar origen y destino aleatorios (diferentes)
        origin_city = random.choice(self.city_names)
        destination_city = random.choice([c for c in self.city_names if c != origin_city])
        
        origin_coords = self.CITIES[origin_city]
        dest_coords = self.CITIES[destination_city]
        
        # Añadir pequeña variación a las coordenadas
        origin_lat = origin_coords[0] + random.uniform(-0.5, 0.5)
        origin_lon = origin_coords[1] + random.uniform(-0.5, 0.5)
        dest_lat = dest_coords[0] + random.uniform(-0.5, 0.5)
        dest_lon = dest_coords[1] + random.uniform(-0.5, 0.5)
        
        # Calcular distancia base
        base_distance = self._calculate_distance(origin_lat, origin_lon, dest_lat, dest_lon)
        
        # Añadir variación a la distancia (rutas no son líneas rectas)
        km_total = base_distance * random.uniform(1.1, 1.4)
        
        # Determinar si tiene km vacíos
        has_empty = random.random() < self.empty_ratio
        
        if has_empty:
            # Entre 10% y 40% de la distancia total
            km_empty = km_total * random.uniform(0.1, 0.4)
        else:
            km_empty = 0
        
        # Generar en español o inglés aleatoriamente para variedad
        if use_spanish and random.random() > 0.3:
            return {
                "truck_id": truck_id,
                "origen_lat": round(origin_lat, 4),
                "origen_lon": round(origin_lon, 4),
                "destino_lat": round(dest_lat, 4),
                "destino_lon": round(dest_lon, 4),
                "km_totales": round(km_total, 2),
                "km_vacios": round(km_empty, 2)
            }
        else:
            return {
                "truck_id": truck_id,
                "origin_lat": round(origin_lat, 4),
                "origin_lon": round(origin_lon, 4),
                "destination_lat": round(dest_lat, 4),
                "destination_lon": round(dest_lon, 4),
                "total_km": round(km_total, 2),
                "empty_km": round(km_empty, 2)
            }
    
    def generate_routes(self, num_routes: int) -> List[Dict[str, Any]]:
        """
        Genera múltiples rutas.
        
        Args:
            num_routes: Número de rutas a generar
            
        Returns:
            Lista de rutas
        """
        routes = []
        for i in range(1, num_routes + 1):
            route = self.generate_route(i)
            routes.append(route)
        return routes
    
    def generate_scenario(self, scenario: str, num_routes: int = 50) -> List[Dict[str, Any]]:
        """
        Genera un escenario específico de rutas.
        
        Args:
            scenario: Tipo de escenario ('high_empty', 'low_empty', 'clustered', 'mixed')
            num_routes: Número de rutas
            
        Returns:
            Lista de rutas del escenario
        """
        if scenario == 'high_empty':
            # Alta proporción de km vacíos
            self.empty_ratio = 0.8
        elif scenario == 'low_empty':
            # Baja proporción de km vacíos
            self.empty_ratio = 0.3
        elif scenario == 'clustered':
            # Rutas concentradas en pocas ciudades
            self.city_names = list(self.CITIES.keys())[:5]
            self.empty_ratio = 0.7
        else:  # mixed
            self.empty_ratio = 0.6
        
        return self.generate_routes(num_routes)


def main():
    """Función principal para CLI"""
    parser = argparse.ArgumentParser(
        description='Genera datos mock de rutas logísticas'
    )
    parser.add_argument(
        '--routes',
        type=int,
        default=50,
        help='Número de rutas a generar (default: 50)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='mock_routes.json',
        help='Archivo de salida (default: mock_routes.json)'
    )
    parser.add_argument(
        '--empty-ratio',
        type=float,
        default=0.6,
        help='Ratio de rutas con km vacíos (default: 0.6)'
    )
    parser.add_argument(
        '--scenario',
        type=str,
        choices=['high_empty', 'low_empty', 'clustered', 'mixed'],
        default='mixed',
        help='Tipo de escenario a generar (default: mixed)'
    )
    
    args = parser.parse_args()
    
    # Validar ratio
    if not 0 <= args.empty_ratio <= 1:
        print("Error: empty-ratio debe estar entre 0 y 1")
        return
    
    # Generar datos
    generator = MockDataGenerator(empty_ratio=args.empty_ratio)
    
    if args.scenario != 'mixed':
        routes = generator.generate_scenario(args.scenario, args.routes)
    else:
        routes = generator.generate_routes(args.routes)
    
    # Crear estructura de request
    data = {
        "routes": routes
    }
    
    # Guardar a archivo
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    # Estadísticas
    routes_with_empty = sum(1 for r in routes if r.get('km_vacios', r.get('empty_km', 0)) > 0)
    total_km = sum(r.get('km_totales', r.get('total_km', 0)) for r in routes)
    empty_km = sum(r.get('km_vacios', r.get('empty_km', 0)) for r in routes)
    
    print(f"✅ Generadas {len(routes)} rutas")
    print(f"📁 Guardadas en: {args.output}")
    print(f"📊 Estadísticas:")
    print(f"   - Rutas con km vacíos: {routes_with_empty} ({routes_with_empty/len(routes)*100:.1f}%)")
    print(f"   - Total km: {total_km:.2f}")
    print(f"   - Km vacíos: {empty_km:.2f} ({empty_km/total_km*100:.1f}%)")
    print(f"   - Escenario: {args.scenario}")


if __name__ == "__main__":
    main()
