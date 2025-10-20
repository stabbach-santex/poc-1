# 🚛 AI Logistics Optimizer v2.0

Sistema inteligente para análisis y optimización de rutas logísticas con soporte para **roadmaps multi-destino**. Identifica zonas donde los camiones recorren kilómetros vacíos, detecta subutilización de capacidad y sugiere puntos estratégicos (clusters) para optimizar operaciones.

## ✨ Novedades v2.0

- ✅ **Roadmaps con múltiples paradas** - Análisis de viajes complejos con paradas intermedias
- ✅ **Estado de carga por segmento** - Loaded, Partial, Empty
- ✅ **Detección de subutilización** - Identifica cargas parciales ineficientes
- ✅ **Métricas avanzadas** - Utilización, segmentos problemáticos, impacto estimado
- ✅ **Visualización mejorada** - Mapa interactivo con segmentos coloreados
- ✅ **Recomendaciones con ROI** - Ahorro en km, costos y CO₂

## 🎯 Objetivo

Analizar operaciones logísticas reales con múltiples destinos, identificar patrones de ineficiencia (retornos vacíos y subutilización) y proporcionar recomendaciones basadas en clustering para reducir costos operativos y emisiones.

## 🏗️ Arquitectura

```
ai-logistics-optimizer/
├── backend/          # API FastAPI con análisis y clustering
├── frontend/         # Interfaz React con mapa interactivo
└── README.md         # Este archivo
```

## 🚀 Inicio Rápido

### Prerrequisitos

- Python 3.9+
- Node.js 16+
- npm o yarn

### 1. Backend (FastAPI)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

El backend estará disponible en: `http://localhost:8000`
Documentación API: `http://localhost:8000/docs`

### 2. Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

El frontend estará disponible en: `http://localhost:5173`

### 3. Demo Rápida (Scripts automatizados)

**Backend:**
```bash
cd backend
chmod +x run_demo.sh
./run_demo.sh
```

**Frontend:**
```bash
cd frontend
chmod +x run_demo.sh
./run_demo.sh
```

## 📡 API Endpoints

### POST `/analyze-routes`

Analiza rutas y genera clusters de optimización.

**Request:**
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

### POST `/calculate-impact`

Calcula el impacto estimado de implementar un cluster.

**Request:**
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

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Linting

```bash
# Backend
cd backend
flake8 . --max-line-length=120

# Frontend
cd frontend
npm run lint
```

## 📊 Generación de Datos Mock

```bash
cd backend
python generate_mock_data.py --routes 50 --output mock_routes.json
```

Parámetros:
- `--routes`: Número de rutas a generar (default: 50)
- `--output`: Archivo de salida (default: mock_routes.json)
- `--empty-ratio`: Ratio de rutas con km vacíos (default: 0.6)

## 🗺️ Características del Frontend

- **Mapa Interactivo**: Visualización de rutas con Leaflet + OpenStreetMap
- **Código de Colores**: 
  - 🔴 Rojo: Rutas con kilómetros vacíos
  - 🟢 Verde: Rutas optimizadas
- **Clusters**: Marcadores con información de concentración
- **Panel de Métricas**: KPIs en tiempo real
- **Simulación de Impacto**: Cálculo de ROI estimado

## 🔧 Supuestos y Heurísticas

### Clustering
- **Algoritmo**: KMeans con n_clusters automático basado en método del codo
- **Punto de análisis**: Punto medio de cada ruta con kmEmpty > 0
- **Mínimo de clusters**: 2
- **Máximo de clusters**: min(10, n_routes / 5)

### Cálculo de ROI
- **Radio de influencia**: 50 km por defecto
- **Heurística de reasignación**: 
  - Rutas cuyo punto medio está dentro del radio del cluster
  - Se asume reducción del 80% de kmEmpty para rutas reasignadas
  - Cálculo conservador para evitar sobreestimaciones

## 📁 Estructura de Archivos

### Backend
```
backend/
├── adapters/
│   └── data_adapter.py       # Normalización de datos
├── models/
│   └── clustering_model.py   # Algoritmo de clustering
├── services/
│   └── optimization_service.py  # Orquestación y métricas
├── routes.py                 # Endpoints FastAPI
├── main.py                   # Aplicación principal
├── generate_mock_data.py     # Generador de datos
├── tests/                    # Tests unitarios
├── requirements.txt
└── run_demo.sh
```

### Frontend
```
frontend/
├── src/
│   ├── components/
│   │   ├── MapView.tsx       # Mapa Leaflet
│   │   └── StatsPanel.tsx    # Panel de métricas
│   ├── hooks/
│   │   └── useAnalysis.ts    # Hook de análisis
│   ├── services/
│   │   └── api.ts            # Cliente API
│   ├── mockData.json         # Datos de ejemplo
│   └── App.tsx
├── package.json
└── run_demo.sh
```

## 🎬 Demo en 7 Pasos

1. **Clonar repositorio** (o descomprimir ZIP)
2. **Terminal 1 - Backend**: `cd backend && ./run_demo.sh`
3. **Esperar** a que el servidor inicie (ver "Application startup complete")
4. **Terminal 2 - Frontend**: `cd frontend && ./run_demo.sh`
5. **Abrir navegador**: `http://localhost:5173`
6. **Click en "Analizar Rutas"**: Ver mapa con rutas y clusters
7. **Explorar**: Click en clusters para ver impacto estimado

## 🔍 Ejemplos de Uso con cURL

### Analizar rutas
```bash
curl -X POST http://localhost:8000/analyze-routes \
  -H "Content-Type: application/json" \
  -d @backend/mock_routes.json
```

### Calcular impacto
```bash
curl -X POST http://localhost:8000/calculate-impact \
  -H "Content-Type: application/json" \
  -d '{
    "cluster": {"lat": -33.8, "lon": -59.2},
    "routes": [...],
    "radius": 50
  }'
```

## 📈 Casos de Prueba Cubiertos

1. ✅ **Adaptador**: Entrada con campos en español/inglés → salida normalizada
2. ✅ **Clustering**: Dataset con 2 zonas claras → 2 clusters con counts correctos
3. ✅ **API**: POST con mockData.json → métricas coherentes
4. ✅ **ROI**: Seleccionar cluster → estimación reduce emptyKm

## 🛠️ Tecnologías Utilizadas

### Backend
- FastAPI 0.104.1
- scikit-learn 1.3.2
- numpy 1.26.2
- pydantic 2.5.0
- pytest 7.4.3

### Frontend
- React 18.2.0
- TypeScript 5.2.2
- Vite 5.0.0
- Leaflet 1.9.4
- Axios 1.6.2

## 📝 Notas de Desarrollo

- **CORS**: Configurado para localhost en desarrollo
- **Logs**: Nivel INFO por defecto (configurable en main.py)
- **Typing**: Python type hints y TypeScript estricto
- **Mock Data**: Generado con distribución realista de Argentina

## 🤝 Contribución

Este es un prototipo MVP. Para mejoras:
1. Fork del repositorio
2. Crear branch de feature
3. Commit con mensajes descriptivos
4. Pull request con descripción clara

## 📄 Licencia

MIT License - Proyecto de demostración para hackathon

## 📧 Contacto

Para preguntas o soporte: [Tu contacto aquí]

---

**Versión**: 1.0.0  
**Última actualización**: 2025-10-19
