"""
Generador de datos mock para Roadmaps con múltiples destinos
"""

import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
import argparse


# Ciudades principales de Argentina con coordenadas
CITIES = {
    'Buenos Aires': {'lat': -34.6037, 'lon': -58.3816, 'company': 'YPF'},
    'Córdoba': {'lat': -31.4201, 'lon': -64.1888, 'company': 'Shell'},
    'Rosario': {'lat': -32.9468, 'lon': -60.6393, 'company': 'Axion'},
    'Mendoza': {'lat': -32.8895, 'lon': -68.8458, 'company': 'Puma'},
    'La Plata': {'lat': -34.9215, 'lon': -57.9545, 'company': 'YPF'},
    'Santa Fe': {'lat': -31.6107, 'lon': -60.6973, 'company': 'Shell'},
    'Tucumán': {'lat': -26.8083, 'lon': -65.2176, 'company': 'Petrobras'},
    'Mar del Plata': {'lat': -38.0055, 'lon': -57.5426, 'company': 'Axion'},
}

PRODUCTS = [
    {'productId': 'PROD-A1', 'name': 'Nafta Super', 'code': 'A1', 'type': 'fuel'},
    {'productId': 'PROD-A2', 'name': 'Nafta Premium', 'code': 'A2', 'type': 'fuel'},
    {'productId': 'PROD-B1', 'name': 'Diesel', 'code': 'B1', 'type': 'fuel'},
    {'productId': 'PROD-B2', 'name': 'Diesel Premium', 'code': 'B2', 'type': 'fuel'},
    {'productId': 'PROD-C1', 'name': 'Gasoil', 'code': 'C1', 'type': 'fuel'},
]


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calcula distancia aproximada entre dos puntos"""
    import math
    lat_diff = (lat2 - lat1) * 111
    lon_diff = (lon2 - lon1) * 111 * math.cos(math.radians(lat1))
    return abs(math.sqrt(lat_diff**2 + lon_diff**2))


def generate_terminal(city_name: str, terminal_type: str) -> Dict[str, Any]:
    """Genera un terminal"""
    city = CITIES[city_name]
    return {
        'code': f'TERM-{city_name[:3].upper()}',
        'name': f'Terminal {city_name}',
        'companyName': city['company'],
        'type': terminal_type,
        'latitude': city['lat'],
        'longitude': city['lon'],
        'direction': f'Ruta Nacional, {city_name}',
        'isActive': True,
        'createdAt': datetime.now().isoformat(),
        'updatedAt': None,
        'deletedAt': None
    }


def generate_roadmap_detail(
    sequence: int,
    origin_city: str,
    dest_city: str,
    load_status: str,
    volume_loaded: float,
    volume_unloaded: float,
    volume_remaining: float,
    products: List[Dict],
    start_time: datetime
) -> Dict[str, Any]:
    """Genera un detalle de roadmap (segmento)"""
    origin = CITIES[origin_city]
    dest = CITIES[dest_city]
    distance = calculate_distance(origin['lat'], origin['lon'], dest['lat'], dest['lon'])
    driving_time = int(distance / 80 * 60)  # Asumiendo 80 km/h
    
    arrival_time = start_time + timedelta(minutes=driving_time)
    departure_time = arrival_time + timedelta(minutes=random.randint(30, 60))
    
    # Generar cargas de cisternas
    cisterns = []
    if products:
        for product in products:
            cisterns.append({
                'cisternId': f'CIST-{random.randint(1, 2)}',
                'product': product,
                'volume': volume_remaining / len(products) if volume_remaining > 0 else 0,
                'unit': 'liters'
            })
    
    terminal_type = 'intermediate' if sequence > 1 else 'origin'
    if load_status == 'empty':
        terminal_type = 'depot'
    
    return {
        'detailId': f'RMD-{sequence:03d}',
        'sequence': sequence,
        'orderNumber': f'ORD-{random.randint(1000, 9999)}' if load_status != 'empty' else None,
        'origin': generate_terminal(origin_city, terminal_type),
        'destination': generate_terminal(dest_city, 'destination' if load_status == 'empty' else 'intermediate'),
        'distance': round(distance, 2),
        'drivingTime': driving_time,
        'originStandbyTime': random.randint(0, 30) if sequence > 1 else 30,
        'destinationStandbyTime': random.randint(30, 60) if load_status != 'empty' else 0,
        'estimatedStart': start_time.isoformat(),
        'estimatedTimeArrival': arrival_time.isoformat(),
        'estimatedTimeDeparture': departure_time.isoformat() if load_status != 'empty' else None,
        'loadStatus': load_status,
        'volumeLoaded': volume_loaded,
        'volumeUnloaded': volume_unloaded,
        'volumeRemaining': volume_remaining,
        'cisterns': cisterns,
        'status': 'pending',
        'createdAt': datetime.now().isoformat(),
        'updatedAt': None,
        'deletedAt': None
    }


def generate_roadmap(roadmap_id: int, scenario: str = 'mixed') -> Dict[str, Any]:
    """Genera un roadmap completo"""
    
    # Seleccionar ciudades
    cities_list = list(CITIES.keys())
    num_stops = random.randint(2, 4)  # 2-4 paradas
    
    selected_cities = random.sample(cities_list, num_stops + 1)  # +1 para incluir retorno
    
    # Capacidad de cisternas
    cistern_capacity = 30000  # litros
    
    # Generar detalles según escenario
    details = []
    total_distance = 0
    loaded_distance = 0
    empty_distance = 0
    
    current_volume = cistern_capacity
    start_time = datetime.now() + timedelta(hours=random.randint(1, 24))
    
    # Generar segmentos de carga
    for i in range(num_stops):
        origin_city = selected_cities[i]
        dest_city = selected_cities[i + 1]
        
        # Determinar carga según escenario
        if scenario == 'high_empty' and i >= num_stops - 1:
            load_status = 'empty'
            volume_unloaded = current_volume
            current_volume = 0
        elif scenario == 'low_empty':
            load_status = 'loaded' if current_volume > cistern_capacity * 0.5 else 'partial'
            volume_unloaded = random.uniform(5000, 10000)
            current_volume -= volume_unloaded
        else:  # mixed
            if i == 0:
                load_status = 'loaded'
                volume_unloaded = random.uniform(10000, 15000)
            elif i < num_stops - 1:
                load_status = 'partial'
                volume_unloaded = random.uniform(5000, 10000)
            else:
                load_status = 'partial' if random.random() > 0.5 else 'empty'
                volume_unloaded = current_volume
            
            current_volume = max(0, current_volume - volume_unloaded)
        
        # Seleccionar productos
        products = random.sample(PRODUCTS, random.randint(1, 2)) if current_volume > 0 else []
        
        detail = generate_roadmap_detail(
            sequence=i + 1,
            origin_city=origin_city,
            dest_city=dest_city,
            load_status=load_status,
            volume_loaded=0,
            volume_unloaded=volume_unloaded,
            volume_remaining=current_volume,
            products=products,
            start_time=start_time
        )
        
        details.append(detail)
        total_distance += detail['distance']
        
        if load_status == 'loaded':
            loaded_distance += detail['distance']
        elif load_status == 'empty':
            empty_distance += detail['distance']
        else:  # partial
            loaded_distance += detail['distance'] * 0.5
            empty_distance += detail['distance'] * 0.5
        
        # Actualizar tiempo para siguiente segmento
        start_time = datetime.fromisoformat(detail['estimatedTimeDeparture']) if detail['estimatedTimeDeparture'] else start_time
    
    # Agregar retorno vacío
    return_detail = generate_roadmap_detail(
        sequence=num_stops + 1,
        origin_city=selected_cities[num_stops],
        dest_city=selected_cities[0],
        load_status='empty',
        volume_loaded=0,
        volume_unloaded=0,
        volume_remaining=0,
        products=[],
        start_time=start_time
    )
    
    details.append(return_detail)
    total_distance += return_detail['distance']
    empty_distance += return_detail['distance']
    
    # Calcular métricas
    empty_ratio = empty_distance / total_distance if total_distance > 0 else 0
    utilization_rate = (loaded_distance / total_distance) if total_distance > 0 else 0
    
    return {
        'roadmapId': f'RM-2025-{roadmap_id:03d}',
        'trackingNumber': f'TRK-{random.randint(10000, 99999)}',
        'code': f'ROADMAP-{roadmap_id:03d}',
        'transportUnit': {
            'code': f'TU-{random.randint(100, 999)}',
            'tractor': {
                'licensePlate': f'ABC-{random.randint(100, 999)}',
                'vin': f'1HGBH41JXMN{random.randint(100000, 999999)}',
                'brand': random.choice(['Scania', 'Mercedes-Benz', 'Volvo', 'Iveco']),
                'totalFuelTankVolume': 500,
                'lastLatitude': CITIES[selected_cities[0]]['lat'],
                'lastLongitude': CITIES[selected_cities[0]]['lon'],
                'status': 'active'
            },
            'trailer': {
                'licensePlate': f'XYZ-{random.randint(100, 999)}',
                'vin': f'2HGBH41JXMN{random.randint(100000, 999999)}',
                'cisterns': [
                    {'cisternId': 'CIST-1', 'capacity': 15000, 'unit': 'liters', 'position': 1},
                    {'cisternId': 'CIST-2', 'capacity': 15000, 'unit': 'liters', 'position': 2}
                ]
            },
            'status': 'in_use',
            'driver': random.randint(100, 999)
        },
        'driver': {
            'driverId': random.randint(100, 999),
            'name': f'Conductor {random.randint(1, 100)}',
            'license': f'B-{random.randint(10000000, 99999999)}',
            'phone': f'+54 9 11 {random.randint(1000, 9999)}-{random.randint(1000, 9999)}'
        },
        'estimatedStart': details[0]['estimatedStart'],
        'estimatedEnd': details[-1]['estimatedTimeArrival'],
        'startTimeArrival': None,
        'totalDistance': round(total_distance, 2),
        'totalLoadedDistance': round(loaded_distance, 2),
        'totalEmptyDistance': round(empty_distance, 2),
        'emptyDistanceRatio': round(empty_ratio, 4),
        'loadedVolumeTotal': cistern_capacity,
        'cisternCapacity': cistern_capacity,
        'utilizationRate': round(utilization_rate, 4),
        'roadmapDetails': details,
        'status': 'pending',
        'createdAt': datetime.now().isoformat(),
        'updatedAt': None,
        'deletedAt': None
    }


def main():
    parser = argparse.ArgumentParser(description='Generar datos mock de roadmaps')
    parser.add_argument('--roadmaps', type=int, default=10, help='Número de roadmaps a generar')
    parser.add_argument('--output', type=str, default='mock_roadmaps.json', help='Archivo de salida')
    parser.add_argument('--scenario', type=str, default='mixed',
                        choices=['high_empty', 'low_empty', 'mixed'],
                        help='Escenario de generación')
    
    args = parser.parse_args()
    
    print(f"🚛 Generando {args.roadmaps} roadmaps...")
    print(f"📋 Escenario: {args.scenario}")
    
    roadmaps = []
    for i in range(1, args.roadmaps + 1):
        roadmap = generate_roadmap(i, args.scenario)
        roadmaps.append(roadmap)
    
    data = {'roadmaps': roadmaps}
    
    # Guardar en archivo
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    # Calcular estadísticas
    total_distance = sum(r['totalDistance'] for r in roadmaps)
    empty_distance = sum(r['totalEmptyDistance'] for r in roadmaps)
    avg_utilization = sum(r['utilizationRate'] for r in roadmaps) / len(roadmaps)
    
    print(f"\n✅ Generados {len(roadmaps)} roadmaps")
    print(f"📁 Guardados en: {args.output}")
    print(f"\n📊 Estadísticas:")
    print(f"   - Total distancia: {total_distance:.2f} km")
    print(f"   - Distancia vacía: {empty_distance:.2f} km ({empty_distance/total_distance*100:.1f}%)")
    print(f"   - Utilización promedio: {avg_utilization*100:.1f}%")
    print(f"   - Segmentos totales: {sum(len(r['roadmapDetails']) for r in roadmaps)}")


if __name__ == '__main__':
    main()
