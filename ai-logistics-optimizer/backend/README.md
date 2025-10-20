# AI Logistics Optimizer - Backend

API REST construida con FastAPI para análisis y optimización de rutas logísticas mediante clustering inteligente.

## 🏗️ Arquitectura

```
backend/
├── adapters/              # Capa de adaptación de datos
│   └── data_adapter.py    # Normalización de formatos
├── models/                # Modelos de ML y algoritmos
│   └── clustering_model.py # Clustering con KMeans
├── services/              # Lógica de negocio
│   └── optimization_service.py # Orquestación
├── tests/                 # Tests unitarios
├── routes.py              # Endpoints de la API
├── main.py                # Aplicación FastAPI
└── generate_mock_data.py  # Generador de datos
```

## 🚀 Instalación

### Requisitos
- Python 3.9 o superior
- pip

### Pasos

1. **Crear entorno virtual:**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Generar datos de prueba (opcional):**
```bash
python generate_mock_data.py --routes 50 --scenario mixed
```

4. **Iniciar servidor:**
```bash
uvicorn main:app --reload
```

El servidor estará disponible en `http://localhost:8000`

## 📡 API Endpoints

### `GET /`
Información básica de la API.

**Response:**
```json
{
  "message": "AI Logistics Optimizer API",
  "version": "1.0.0",
  "docs": "/docs",
  "health": "/health"
}
```

### `GET /health`
Health check del servicio.

**Response:**
```json
{
  "status": "healthy",
  "service": "AI Logistics Optimizer",
  "version": "1.0.0"
}
```

### `POST /analyze-routes`
Analiza rutas y genera clusters de optimización.

**Request Body:**
```json
{
  "routes": [
    {
      "truck_id": 1,
      "origen_lat": -34.6,
      "origen_lon": -58.4,
      "destino_lat": -33.0,
      "destino_lon": -60.0,
      "km_totales": 300,
      "km_vacios": 90
    }
  ]
}
```

**Response:**
```json
{
  "clusters": [
    {
      "lat": -33.8,
      "lon": -59.2,
      "count": 15,
      "avgEmptyKm": 85.5
    }
  ],
  "metrics": {
    "totalKm": 4500,
    "emptyKm": 1200,
    "emptyRatio": 0.267
  }
}
```

### `POST /calculate-impact`
Calcula el impacto estimado de implementar un cluster.

**Request Body:**
```json
{
  "cluster": {
    "lat": -33.8,
    "lon": -59.2
  },
  "routes": [...],
  "radius": 50
}
```

**Response:**
```json
{
  "estimatedSavings": {
    "kmSaved": 450,
    "percentageReduction": 37.5,
    "affectedRoutes": 12
  }
}
```

## 🧪 Testing

### Ejecutar todos los tests
```bash
pytest tests/ -v
```

### Ejecutar tests específicos
```bash
pytest tests/test_data_adapter.py -v
pytest tests/test_clustering_model.py -v
pytest tests/test_optimization_service.py -v
```

### Coverage
```bash
pytest tests/ --cov=. --cov-report=html
```

## 🔧 Configuración

### Variables de Entorno
Crea un archivo `.env` (opcional):
```env
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Logging
El nivel de logging se puede ajustar en `main.py`:
```python
logging.basicConfig(level=logging.INFO)  # INFO, DEBUG, WARNING, ERROR
```

## 📊 Generador de Datos Mock

### Uso Básico
```bash
python generate_mock_data.py --routes 50
```

### Parámetros
- `--routes`: Número de rutas (default: 50)
- `--output`: Archivo de salida (default: mock_routes.json)
- `--empty-ratio`: Ratio de rutas con km vacíos (default: 0.6)
- `--scenario`: Tipo de escenario (high_empty, low_empty, clustered, mixed)

### Ejemplos
```bash
# Generar 100 rutas con alta proporción de km vacíos
python generate_mock_data.py --routes 100 --scenario high_empty

# Generar 30 rutas con baja proporción de km vacíos
python generate_mock_data.py --routes 30 --scenario low_empty --output test_data.json

# Generar rutas concentradas en pocas ciudades
python generate_mock_data.py --routes 50 --scenario clustered
```

## 🔍 Linting

### Ejecutar flake8
```bash
flake8 . --max-line-length=120
```

### Configuración
La configuración de flake8 está en `.flake8`

## 📝 Notas Técnicas

### Adaptador de Datos
El `DataAdapter` soporta múltiples formatos de entrada:
- Campos en español: `origen_lat`, `km_totales`, `km_vacios`
- Campos en inglés: `origin_lat`, `total_km`, `empty_km`
- Variaciones: `truckId`, `truck_id`, `camion_id`

### Algoritmo de Clustering
- **Método**: KMeans con selección automática de clusters
- **Criterio**: Método del codo (elbow method)
- **Rango**: 2-10 clusters (configurable)
- **Input**: Puntos medios de rutas con km vacíos > 0

### Cálculo de ROI
**Heurística conservadora:**
1. Identificar rutas dentro del radio del cluster (default: 50 km)
2. Aplicar factor de eficiencia del 80% a los km vacíos
3. Calcular ahorro total y porcentaje de reducción

**Supuestos:**
- Radio de influencia: 50 km
- Factor de eficiencia: 0.8 (80% de reducción)
- Distancia calculada: Aproximación euclidiana ajustada por latitud

## 🐛 Troubleshooting

### Error: "No module named 'fastapi'"
```bash
pip install -r requirements.txt
```

### Error: "Address already in use"
El puerto 8000 está ocupado. Usa otro puerto:
```bash
uvicorn main:app --reload --port 8001
```

### Tests fallan
Asegúrate de estar en el entorno virtual:
```bash
source venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
```

## 📈 Performance

### Benchmarks (aproximados)
- Análisis de 50 rutas: ~200ms
- Análisis de 500 rutas: ~1.5s
- Cálculo de impacto: ~100ms

### Optimizaciones Futuras
- Cache de resultados de clustering
- Procesamiento paralelo para datasets grandes
- Uso de DBSCAN para clustering adaptativo

## 🤝 Contribución

1. Fork del repositorio
2. Crear branch: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -am 'Agregar nueva funcionalidad'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Pull Request

## 📄 Licencia

MIT License - Ver LICENSE para más detalles
