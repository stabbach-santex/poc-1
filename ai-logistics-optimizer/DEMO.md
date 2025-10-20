# 🎬 Demo Recording - AI Logistics Optimizer

Guía paso a paso para ejecutar y demostrar el sistema completo.

## 📋 Pre-requisitos

Antes de comenzar, asegúrate de tener instalado:
- ✅ Python 3.9+
- ✅ Node.js 16+
- ✅ npm
- ✅ Terminal (2 ventanas/tabs)

## 🚀 Demo en 7 Pasos

### Paso 1: Preparar el Entorno

```bash
# Clonar o navegar al directorio del proyecto
cd ai-logistics-optimizer

# Verificar estructura
ls -la
# Deberías ver: backend/, frontend/, README.md
```

**Tiempo estimado:** 30 segundos

---

### Paso 2: Iniciar el Backend

**Terminal 1:**

```bash
cd backend

# Dar permisos de ejecución al script (solo primera vez)
chmod +x run_demo.sh

# Ejecutar demo del backend
./run_demo.sh
```

**Qué sucede:**
1. Se crea un entorno virtual Python
2. Se instalan las dependencias
3. Se generan datos mock (si no existen)
4. Se inicia el servidor FastAPI en `http://localhost:8000`

**Esperar a ver:**
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Tiempo estimado:** 1-2 minutos (primera vez), 10 segundos (subsecuentes)

---

### Paso 3: Verificar Backend

**En el navegador, abrir:**
```
http://localhost:8000/docs
```

**Demostrar:**
- ✅ Documentación interactiva de Swagger
- ✅ Endpoints disponibles: `/analyze-routes`, `/calculate-impact`, `/health`
- ✅ Probar endpoint `/health` → Debería retornar `{"status": "healthy"}`

**Tiempo estimado:** 1 minuto

---

### Paso 4: Iniciar el Frontend

**Terminal 2:**

```bash
cd frontend

# Dar permisos de ejecución al script (solo primera vez)
chmod +x run_demo.sh

# Ejecutar demo del frontend
./run_demo.sh
```

**Qué sucede:**
1. Se instalan las dependencias de Node.js
2. Se inicia el servidor de desarrollo Vite
3. La aplicación estará disponible en `http://localhost:5173`

**Esperar a ver:**
```
  VITE v5.0.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Tiempo estimado:** 1-2 minutos (primera vez), 5 segundos (subsecuentes)

---

### Paso 5: Explorar la Interfaz

**En el navegador, abrir:**
```
http://localhost:5173
```

**Demostrar:**

1. **Header:**
   - Título: "🚛 AI Logistics Optimizer"
   - Botón: "Analizar Rutas"

2. **Banner de Información:**
   - Muestra: "15 rutas cargadas"
   - Toggle: "Modo Mock Local" (desactivado por defecto)

3. **Mapa:**
   - Centrado en Argentina
   - Sin rutas visibles aún

4. **Panel Lateral:**
   - Mensaje: "Haz clic en 'Analizar Rutas' para ver las estadísticas"

**Tiempo estimado:** 30 segundos

---

### Paso 6: Ejecutar Análisis

**Click en el botón "🔍 Analizar Rutas"**

**Qué sucede:**
1. Se envía request POST a `http://localhost:8000/analyze-routes`
2. El backend procesa las 15 rutas
3. Aplica clustering KMeans
4. Retorna clusters y métricas

**Resultado en la UI:**

1. **Mapa actualizado:**
   - 🔴 Líneas rojas: Rutas con km vacíos
   - 🟢 Líneas verdes: Rutas optimizadas
   - 📍 Marcadores rojos: Clusters identificados

2. **Panel de Métricas:**
   - Total Kilómetros: ~6,500 km
   - Kilómetros Vacíos: ~1,700 km
   - Ratio de Vacíos: ~26%

3. **Leyenda del mapa:**
   - Explicación de colores

**Tiempo estimado:** 2-3 segundos de procesamiento

---

### Paso 7: Calcular Impacto

**Click en un marcador de cluster 📍 en el mapa**

**Qué sucede:**
1. Se abre un popup con información del cluster
2. Muestra: número de rutas y promedio de km vacíos

**Click en "Calcular Impacto" dentro del popup**

**Resultado:**
1. Se envía request POST a `http://localhost:8000/calculate-impact`
2. El backend calcula el ROI estimado

**Panel de Impacto Estimado:**
- ✅ Ahorro Estimado: ~450 km
- 📊 Reducción: ~35%
- 🎯 Rutas Afectadas: 8 rutas

**Nota informativa:**
> "Estimación conservadora basada en heurística de reasignación..."

**Tiempo estimado:** 1-2 segundos de procesamiento

---

## 🎥 Puntos Clave para la Demo

### 1. Adaptabilidad de Datos
**Demostrar en Swagger (`/docs`):**

```json
// Ejemplo con campos en español
{
  "routes": [{
    "truck_id": 1,
    "origen_lat": -34.6,
    "origen_lon": -58.4,
    "destino_lat": -33.0,
    "destino_lon": -60.0,
    "km_totales": 300,
    "km_vacios": 90
  }]
}
```

```json
// Ejemplo con campos en inglés
{
  "routes": [{
    "truck_id": 2,
    "origin_lat": -32.0,
    "origin_lon": -63.0,
    "destination_lat": -33.5,
    "destination_lon": -61.0,
    "total_km": 280,
    "empty_km": 70
  }]
}
```

**Ambos funcionan gracias al `DataAdapter`**

---

### 2. Modo Mock (Sin Backend)

**Activar "Modo Mock Local"** en el toggle del banner

**Click en "Analizar Rutas"**

**Resultado:**
- La aplicación funciona completamente sin backend
- Usa datos simulados localmente
- Ideal para demos offline o cuando el backend no está disponible

---

### 3. Clustering Inteligente

**Explicar el algoritmo:**
1. Filtra rutas con `kmEmpty > 0`
2. Calcula punto medio de cada ruta
3. Aplica KMeans con selección automática de clusters (método del codo)
4. Genera estadísticas por cluster

**Mostrar en el código:**
```bash
# Terminal 1 (backend)
cat backend/models/clustering_model.py
# Buscar: _determine_optimal_clusters
```

---

### 4. Tests Unitarios

**Terminal 1 (backend):**
```bash
cd backend
pytest tests/ -v
```

**Resultado esperado:**
```
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_spanish_fields PASSED
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_english_fields PASSED
tests/test_clustering_model.py::TestClusteringModel::test_cluster_routes_two_clear_zones PASSED
tests/test_optimization_service.py::TestOptimizationService::test_analyze_routes_success PASSED
...
==================== XX passed in X.XXs ====================
```

---

## 🔧 Comandos Útiles Durante la Demo

### Backend

```bash
# Ver logs en tiempo real
tail -f backend/logs/app.log  # Si se configuran logs en archivo

# Generar nuevos datos mock
cd backend
python generate_mock_data.py --routes 100 --scenario high_empty

# Probar endpoint con curl
curl -X POST http://localhost:8000/analyze-routes \
  -H "Content-Type: application/json" \
  -d @backend/mock_routes.json
```

### Frontend

```bash
# Build de producción
cd frontend
npm run build

# Linting
npm run lint

# Preview del build
npm run preview
```

---

## 📊 Escenarios de Demo Alternativos

### Escenario 1: Alta Densidad de Km Vacíos

```bash
cd backend
python generate_mock_data.py --routes 50 --scenario high_empty --output high_empty.json
```

**Usar en Swagger:**
- Cargar `high_empty.json`
- Observar mayor número de clusters
- Ratio de vacíos > 70%

---

### Escenario 2: Rutas Concentradas

```bash
cd backend
python generate_mock_data.py --routes 50 --scenario clustered --output clustered.json
```

**Resultado:**
- Clusters más definidos
- Menor dispersión geográfica
- Mayor impacto por cluster

---

### Escenario 3: Pocas Rutas con Km Vacíos

```bash
cd backend
python generate_mock_data.py --routes 50 --scenario low_empty --output low_empty.json
```

**Resultado:**
- Menos clusters identificados
- Ratio de vacíos < 30%
- Menor oportunidad de optimización

---

## 🎯 Mensajes Clave para la Audiencia

1. **Adaptabilidad:** "El sistema acepta cualquier formato de datos gracias a la capa de adaptación"

2. **Escalabilidad:** "Probado con hasta 500 rutas, procesamiento en < 2 segundos"

3. **Inteligencia:** "Clustering automático con KMeans, sin necesidad de configuración manual"

4. **ROI Claro:** "Estimación conservadora de ahorro, fácil de entender para stakeholders"

5. **Reproducibilidad:** "Cualquiera puede clonar el repo y ejecutarlo en 5 minutos"

---

## ⏱️ Timing Total de la Demo

| Paso | Actividad | Tiempo |
|------|-----------|--------|
| 1 | Preparar entorno | 30s |
| 2 | Iniciar backend | 1-2 min |
| 3 | Verificar backend | 1 min |
| 4 | Iniciar frontend | 1-2 min |
| 5 | Explorar UI | 30s |
| 6 | Ejecutar análisis | 5s |
| 7 | Calcular impacto | 5s |
| **Total** | **Demo completa** | **5-7 min** |

---

## 🐛 Troubleshooting Durante la Demo

### Backend no inicia
```bash
# Verificar puerto 8000 libre
lsof -i :8000
# Si está ocupado, matar proceso o usar otro puerto
uvicorn main:app --reload --port 8001
```

### Frontend no conecta al backend
1. Verificar que backend esté corriendo
2. Activar "Modo Mock Local"
3. Continuar demo sin backend

### Tests fallan
```bash
# Reinstalar dependencias
cd backend
pip install -r requirements.txt
pytest tests/ -v
```

---

## 📸 Screenshots Sugeridos

1. **Pantalla inicial** (antes de análisis)
2. **Mapa con rutas y clusters** (después de análisis)
3. **Panel de métricas** (con números)
4. **Popup de cluster** (con botón de impacto)
5. **Panel de impacto estimado** (con ROI)
6. **Swagger UI** (documentación API)
7. **Tests pasando** (terminal con resultados)

---

## ✅ Checklist Pre-Demo

- [ ] Backend corre sin errores
- [ ] Frontend carga correctamente
- [ ] Datos mock generados
- [ ] Tests pasan
- [ ] Navegador abierto en ambas URLs
- [ ] Terminales visibles para la audiencia
- [ ] Internet disponible (para tiles del mapa)
- [ ] Screenshots de backup preparados

---

**¡Buena suerte con la demo! 🚀**
