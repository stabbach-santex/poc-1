# 🔄 Actualización del Sistema - Modelo de Roadmaps Multi-Destino

## 📋 Resumen de Cambios

El sistema ha sido actualizado para soportar un modelo de datos más complejo y realista que refleja operaciones logísticas con **múltiples paradas** y **cargas/descargas intermedias**.

---

## 🆕 Nuevo Modelo de Datos

### Antes (Modelo Simple)
```typescript
// Ruta simple: Origen → Destino
{
  truck_id: 1,
  origen_lat: -34.6,
  origen_lon: -58.4,
  destino_lat: -31.4,
  destino_lon: -64.2,
  km_totales: 700,
  km_vacios: 350
}
```

**Limitaciones:**
- ❌ Solo 2 puntos (origen y destino)
- ❌ No representa paradas intermedias
- ❌ No captura cargas/descargas parciales
- ❌ No refleja la realidad operativa

### Después (Modelo Roadmap)
```typescript
// Roadmap con múltiples paradas
{
  roadmapId: "RM-2025-001",
  trackingNumber: "TRK-12345",
  totalDistance: 1050,
  totalEmptyDistance: 350,
  roadmapDetails: [
    {
      sequence: 1,
      origin: "Córdoba",
      destination: "Santa Fe",
      distance: 350,
      loadStatus: "loaded",      // Cargado completo
      volumeUnloaded: 20000,
      cisterns: [...]
    },
    {
      sequence: 2,
      origin: "Santa Fe",
      destination: "Buenos Aires",
      distance: 350,
      loadStatus: "partial",     // Parcialmente cargado
      volumeUnloaded: 10000,
      cisterns: [...]
    },
    {
      sequence: 3,
      origin: "Buenos Aires",
      destination: "Córdoba",
      distance: 350,
      loadStatus: "empty",       // Vacío
      volumeUnloaded: 0,
      cisterns: []
    }
  ]
}
```

**Ventajas:**
- ✅ Múltiples paradas intermedias
- ✅ Estado de carga por segmento
- ✅ Información de productos transportados
- ✅ Métricas detalladas por tramo
- ✅ Refleja operaciones reales

---

## 🏗️ Arquitectura Actualizada

### Backend (Python + FastAPI)

#### Nuevos Archivos Creados

1. **`models/roadmap_models.py`** (300+ líneas)
   - Modelos Pydantic para roadmaps
   - 15+ clases de datos
   - Validación automática

2. **`adapters/roadmap_adapter.py`** (200+ líneas)
   - Normalización de roadmaps
   - Extracción de segmentos problemáticos
   - Cálculo de métricas agregadas

3. **`models/roadmap_clustering_model.py`** (250+ líneas)
   - Clustering de segmentos
   - Análisis de subutilización
   - Cálculo de impacto por cluster

4. **`services/roadmap_optimization_service.py`** (150+ líneas)
   - Orquestación del análisis
   - Generación de recomendaciones
   - Integración de componentes

5. **`routes_roadmap.py`** (150+ líneas)
   - Endpoints API v2
   - `/api/v2/analyze-roadmaps`
   - `/api/v2/calculate-impact`

6. **`generate_mock_roadmaps.py`** (350+ líneas)
   - Generador de datos realistas
   - 3 escenarios configurables
   - Múltiples paradas por roadmap

#### Archivos Modificados

1. **`main.py`**
   - Registro de rutas v2
   - Versión actualizada a 2.0.0
   - Soporte para ambas APIs (v1 y v2)

### Frontend (React + TypeScript)

#### Nuevos Archivos Creados

1. **`types/roadmap.ts`** (200+ líneas)
   - Tipos TypeScript completos
   - Interfaces para todos los modelos
   - Type safety end-to-end

#### Archivos Modificados

1. **`services/api.ts`**
   - Funciones para API v2
   - `analyzeRoadmaps()`
   - `calculateRoadmapImpact()`
   - Re-export de tipos

---

## 📊 Comparación de Funcionalidades

| Característica | V1 (Rutas Simples) | V2 (Roadmaps) |
|----------------|---------------------|---------------|
| Puntos por viaje | 2 (origen-destino) | 2-10+ (múltiples paradas) |
| Estado de carga | Global | Por segmento |
| Productos | No soportado | Detalle por cisterna |
| Métricas | Básicas | Avanzadas |
| Análisis | Punto medio | Segmento por segmento |
| Oportunidades | Retornos vacíos | Vacíos + Subutilización |
| Realismo | Bajo | Alto |

---

## 🎯 Nuevas Capacidades

### 1. Análisis por Segmento

**Antes:**
- Solo se analizaba la ruta completa
- Km vacíos = total del viaje

**Ahora:**
- Análisis segmento por segmento
- Detección de:
  - Segmentos completamente vacíos
  - Segmentos con baja utilización
  - Oportunidades de consolidación

### 2. Tipos de Oportunidades

**V1:**
- `empty_return`: Retornos vacíos

**V2:**
- `empty_return`: Retornos vacíos
- `underutilization`: Baja utilización de capacidad
- `mixed`: Combinación de ambos

### 3. Métricas Avanzadas

**Nuevas métricas:**
```typescript
{
  totalRoadmaps: 50,
  totalDistance: 52500,
  loadedDistance: 35000,
  emptyDistance: 17500,
  emptyRatio: 0.333,
  averageUtilization: 0.72,        // ← NUEVO
  underutilizedSegments: 45,       // ← NUEVO
  emptyReturnTrips: 38,            // ← NUEVO
  partialLoadTrips: 25             // ← NUEVO
}
```

### 4. Recomendaciones Detalladas

**V1:**
```json
{
  "cluster": {...},
  "impact": {
    "kmSaved": 450,
    "percentageReduction": 35
  }
}
```

**V2:**
```json
{
  "type": "cluster_opportunity",
  "location": {
    "lat": -32.5,
    "lon": -61.5,
    "nearestCity": "Rosario"        // ← NUEVO
  },
  "impact": {
    "affectedRoadmaps": 15,
    "potentialSaving": 4275,
    "estimatedCostSaving": 85500,   // ← NUEVO
    "co2Reduction": 12.8            // ← NUEVO
  },
  "action": "Instalar centro de redistribución"
}
```

---

## 🚀 Cómo Usar el Nuevo Sistema

### Generar Datos Mock

```bash
cd backend

# Generar 10 roadmaps con escenario mixto
python generate_mock_roadmaps.py --roadmaps 10 --scenario mixed

# Generar 20 roadmaps con alta ineficiencia
python generate_mock_roadmaps.py --roadmaps 20 --scenario high_empty

# Generar 15 roadmaps optimizados
python generate_mock_roadmaps.py --roadmaps 15 --scenario low_empty
```

### Probar la API

```bash
# Iniciar backend
cd backend
./run_demo.sh

# En otra terminal, probar endpoint
curl -X POST http://localhost:8000/api/v2/analyze-roadmaps \
  -H "Content-Type: application/json" \
  -d @mock_roadmaps.json
```

### Documentación Interactiva

```
http://localhost:8000/docs
```

Verás dos secciones:
- **optimization-v1**: Rutas simples (legacy)
- **optimization-v2**: Roadmaps multi-destino (nuevo)

---

## 📈 Ejemplo de Caso de Uso

### Escenario Real

**Empresa:** Transportes Logísticos SA  
**Flota:** 50 camiones cisterna  
**Operación:** Distribución de combustible

### Roadmap Típico

```
Camión #15:
1. Córdoba → Santa Fe (350 km)
   - Carga: 30,000 litros (Nafta Super + Premium)
   - Descarga: 20,000 litros
   - Estado: LOADED

2. Santa Fe → Buenos Aires (350 km)
   - Carga restante: 10,000 litros (Diesel)
   - Descarga: 10,000 litros
   - Estado: PARTIAL (33% utilización)

3. Buenos Aires → Córdoba (350 km)
   - Carga: 0 litros
   - Estado: EMPTY (0% utilización)

Total: 1,050 km
Vacío: 350 km (33%)
Subutilizado: 350 km (67% capacidad sin usar)
```

### Análisis del Sistema

**Clusters identificados:**
1. **Zona Rosario-Santa Fe**
   - 15 roadmaps afectados
   - Oportunidad: Underutilization
   - Recomendación: Punto de consolidación

2. **Zona Buenos Aires**
   - 12 roadmaps afectados
   - Oportunidad: Empty return
   - Recomendación: Centro de redistribución

### Impacto Estimado

**Cluster 1 (Rosario):**
- Ahorro: 2,850 km/mes
- Costo: $57,000/mes
- CO2: 8.5 toneladas/mes

**Cluster 2 (Buenos Aires):**
- Ahorro: 4,200 km/mes
- Costo: $84,000/mes
- CO2: 12.6 toneladas/mes

**Total:**
- Ahorro: 7,050 km/mes
- Costo: $141,000/mes
- CO2: 21.1 toneladas/mes

---

## 🔄 Migración de V1 a V2

### Opción 1: Usar Ambas APIs

El sistema soporta **ambas versiones simultáneamente**:

```typescript
// V1 - Rutas simples (legacy)
import { analyzeRoutes } from './services/api';
const result = await analyzeRoutes(routes);

// V2 - Roadmaps (nuevo)
import { analyzeRoadmaps } from './services/api';
const result = await analyzeRoadmaps(roadmaps);
```

### Opción 2: Convertir Rutas a Roadmaps

Si tienes datos en formato V1, puedes convertirlos:

```typescript
function routeToRoadmap(route: Route): Roadmap {
  return {
    roadmapId: `RM-${route.truck_id}`,
    // ... mapeo de campos
    roadmapDetails: [
      {
        sequence: 1,
        origin: { lat: route.origen_lat, lon: route.origen_lon },
        destination: { lat: route.destino_lat, lon: route.destino_lon },
        loadStatus: route.km_vacios > 0 ? 'partial' : 'loaded',
        // ... más campos
      }
    ]
  };
}
```

---

## 🧪 Testing

### Backend

```bash
cd backend

# Tests existentes (V1) - siguen funcionando
pytest tests/test_data_adapter.py -v
pytest tests/test_clustering_model.py -v

# TODO: Crear tests para V2
# pytest tests/test_roadmap_adapter.py -v
# pytest tests/test_roadmap_clustering.py -v
```

### Frontend

```bash
cd frontend

# Linting
npm run lint

# Build
npm run build
```

---

## 📝 Próximos Pasos

### Corto Plazo (1-2 semanas)

1. ✅ **Completado**: Modelo de datos
2. ✅ **Completado**: Backend API v2
3. ✅ **Completado**: Tipos TypeScript
4. ⏳ **Pendiente**: Actualizar componentes UI
5. ⏳ **Pendiente**: Tests unitarios V2
6. ⏳ **Pendiente**: Datos mock de ejemplo

### Mediano Plazo (1 mes)

1. Integración completa en frontend
2. Visualización de segmentos en mapa
3. Panel de roadmaps detallado
4. Filtros y búsqueda avanzada
5. Exportación de reportes

### Largo Plazo (3 meses)

1. Base de datos persistente
2. Autenticación y autorización
3. Dashboard de analytics
4. Integración con sistemas ERP
5. API pública documentada

---

## 🎯 Beneficios del Nuevo Modelo

### Para el Negocio

- 📊 **Visibilidad granular**: Análisis segmento por segmento
- 💰 **Mejor ROI**: Identificación de más oportunidades
- 🎯 **Decisiones informadas**: Datos detallados para planificación
- 📈 **Escalabilidad**: Soporta operaciones complejas

### Para Desarrolladores

- 🏗️ **Arquitectura limpia**: Separación de responsabilidades
- 🔒 **Type safety**: TypeScript end-to-end
- 📚 **Documentación**: Swagger + comentarios
- 🧪 **Testeable**: Componentes independientes

### Para Usuarios

- 🗺️ **Visualización clara**: Rutas con múltiples paradas
- 📊 **Métricas detalladas**: Por segmento y global
- 💡 **Recomendaciones específicas**: Accionables
- 🔄 **Flexibilidad**: Soporta diferentes escenarios

---

## 📞 Soporte

Para preguntas o problemas:

1. Revisar documentación en `/docs`
2. Ver ejemplos en `mock_roadmaps.json`
3. Consultar tipos en `types/roadmap.ts`
4. Probar en Swagger UI

---

**Versión:** 2.0.0  
**Fecha:** 2025-10-20  
**Estado:** ✅ Backend Completo | ⏳ Frontend en Progreso
