# ✅ Checklist de Verificación del Proyecto

Este documento te permite verificar que todos los componentes del proyecto están correctamente instalados y funcionando.

## 📁 Estructura de Archivos

### Backend
```bash
cd backend
ls -la
```

**Deberías ver:**
- ✅ `adapters/` (con `data_adapter.py`)
- ✅ `models/` (con `clustering_model.py`)
- ✅ `services/` (con `optimization_service.py`)
- ✅ `tests/` (con 3 archivos de test)
- ✅ `main.py`
- ✅ `routes.py`
- ✅ `generate_mock_data.py`
- ✅ `requirements.txt`
- ✅ `run_demo.sh`
- ✅ `README.md`

### Frontend
```bash
cd frontend
ls -la
```

**Deberías ver:**
- ✅ `src/` (con componentes, hooks, services)
- ✅ `package.json`
- ✅ `tsconfig.json`
- ✅ `vite.config.ts`
- ✅ `index.html`
- ✅ `run_demo.sh`
- ✅ `README.md`

## 🔧 Verificación del Backend

### 1. Dependencias de Python
```bash
cd backend
python --version  # Debe ser 3.9+
```

### 2. Crear Entorno Virtual
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Instalar Dependencias
```bash
pip install -r requirements.txt
```

**Verificar instalación:**
```bash
pip list | grep -E "fastapi|uvicorn|scikit-learn|pytest"
```

**Deberías ver:**
- fastapi 0.104.1
- uvicorn 0.24.0
- scikit-learn 1.3.2
- pytest 7.4.3

### 4. Ejecutar Tests
```bash
pytest tests/ -v
```

**Resultado esperado:**
```
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_spanish_fields PASSED
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_english_fields PASSED
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_mixed_fields PASSED
tests/test_data_adapter.py::TestDataAdapter::test_normalize_route_no_empty_km PASSED
tests/test_data_adapter.py::TestDataAdapter::test_normalize_routes_multiple PASSED
tests/test_clustering_model.py::TestClusteringModel::test_calculate_midpoint PASSED
tests/test_clustering_model.py::TestClusteringModel::test_cluster_routes_two_clear_zones PASSED
tests/test_clustering_model.py::TestClusteringModel::test_cluster_routes_no_empty_km PASSED
tests/test_optimization_service.py::TestOptimizationService::test_analyze_routes_success PASSED
tests/test_optimization_service.py::TestOptimizationService::test_calculate_impact_with_affected_routes PASSED

==================== XX passed in X.XXs ====================
```

### 5. Generar Datos Mock
```bash
python generate_mock_data.py --routes 50
```

**Resultado esperado:**
```
✅ Generadas 50 rutas
📁 Guardadas en: mock_routes.json
📊 Estadísticas:
   - Rutas con km vacíos: XX (XX%)
   - Total km: XXXX.XX
   - Km vacíos: XXX.XX (XX%)
```

### 6. Iniciar Servidor
```bash
uvicorn main:app --reload
```

**Resultado esperado:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 7. Verificar Endpoints

**En otra terminal:**
```bash
# Health check
curl http://localhost:8000/health

# Debería retornar:
# {"status":"healthy","service":"AI Logistics Optimizer","version":"1.0.0"}

# Documentación
curl http://localhost:8000/
# Debería retornar JSON con info de la API
```

**En el navegador:**
- Abrir `http://localhost:8000/docs`
- Deberías ver la interfaz de Swagger UI
- Probar el endpoint `/health` → Execute → Debería retornar 200

## 🎨 Verificación del Frontend

### 1. Dependencias de Node.js
```bash
cd frontend
node --version  # Debe ser 16+
npm --version   # Debe estar instalado
```

### 2. Instalar Dependencias
```bash
npm install
```

**Verificar instalación:**
```bash
npm list --depth=0 | grep -E "react|vite|leaflet|axios"
```

**Deberías ver:**
- react@18.2.0
- vite@5.0.x
- leaflet@1.9.4
- axios@1.6.2

### 3. Linting
```bash
npm run lint
```

**Resultado esperado:**
```
✓ No linting errors found
```

### 4. Build de Prueba
```bash
npm run build
```

**Resultado esperado:**
```
vite v5.0.x building for production...
✓ XX modules transformed.
dist/index.html                   X.XX kB
dist/assets/index-XXXXX.css      XX.XX kB
dist/assets/index-XXXXX.js      XXX.XX kB
✓ built in XXXXms
```

### 5. Iniciar Servidor de Desarrollo
```bash
npm run dev
```

**Resultado esperado:**
```
  VITE v5.0.x  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h to show help
```

### 6. Verificar en Navegador

**Abrir:** `http://localhost:5173`

**Deberías ver:**
- ✅ Header con título "🚛 AI Logistics Optimizer"
- ✅ Botón "Analizar Rutas"
- ✅ Banner con "15 rutas cargadas"
- ✅ Mapa centrado en Argentina
- ✅ Panel lateral con "Panel de Métricas"

## 🧪 Verificación de Integración

### 1. Backend + Frontend

**Con backend y frontend corriendo:**

1. Abrir `http://localhost:5173`
2. Click en "Analizar Rutas"
3. **Verificar en la consola del navegador (F12):**
   - No debe haber errores
   - Debe mostrar: "Llamando al backend..."
   - Request a `http://localhost:8000/analyze-routes`

4. **Verificar en el mapa:**
   - ✅ Líneas rojas (rutas con km vacíos)
   - ✅ Líneas verdes (rutas optimizadas)
   - ✅ Marcadores rojos 📍 (clusters)

5. **Verificar en el panel:**
   - ✅ Total Kilómetros: ~6,500 km
   - ✅ Kilómetros Vacíos: ~1,700 km
   - ✅ Ratio de Vacíos: ~26%

### 2. Cálculo de Impacto

1. Click en un marcador 📍 en el mapa
2. Click en "Calcular Impacto" en el popup
3. **Verificar en el panel:**
   - ✅ Sección "💡 Impacto Estimado"
   - ✅ Ahorro Estimado: XXX km
   - ✅ Reducción: XX%
   - ✅ Rutas Afectadas: X

### 3. Modo Mock

1. Detener el backend (Ctrl+C en la terminal del backend)
2. En el frontend, activar "Modo Mock Local"
3. Click en "Analizar Rutas"
4. **Verificar:**
   - ✅ Funciona sin backend
   - ✅ Muestra datos simulados
   - ✅ Mapa se actualiza
   - ✅ Métricas se muestran

## 📊 Checklist Final

### Backend
- [ ] Python 3.9+ instalado
- [ ] Entorno virtual creado
- [ ] Dependencias instaladas
- [ ] Tests pasan (XX/XX)
- [ ] Datos mock generados
- [ ] Servidor inicia sin errores
- [ ] `/docs` accesible
- [ ] `/health` retorna 200

### Frontend
- [ ] Node.js 16+ instalado
- [ ] Dependencias instaladas
- [ ] Linting sin errores
- [ ] Build exitoso
- [ ] Servidor inicia sin errores
- [ ] UI carga correctamente
- [ ] Mapa visible

### Integración
- [ ] Backend responde a requests
- [ ] Frontend conecta al backend
- [ ] Análisis funciona
- [ ] Mapa muestra rutas y clusters
- [ ] Panel muestra métricas
- [ ] Cálculo de impacto funciona
- [ ] Modo mock funciona

## 🐛 Troubleshooting

### Backend no inicia
```bash
# Verificar puerto 8000
lsof -i :8000

# Si está ocupado, matar proceso
kill -9 <PID>

# O usar otro puerto
uvicorn main:app --reload --port 8001
```

### Tests fallan
```bash
# Reinstalar dependencias
pip install --force-reinstall -r requirements.txt

# Verificar Python
python --version

# Ejecutar tests con más detalle
pytest tests/ -vv
```

### Frontend no inicia
```bash
# Limpiar cache
rm -rf node_modules package-lock.json
npm install

# Verificar Node
node --version

# Verificar puerto 5173
lsof -i :5173
```

### No conecta al backend
```bash
# Verificar que backend esté corriendo
curl http://localhost:8000/health

# Verificar CORS en backend/main.py
# Debe incluir http://localhost:5173

# Activar modo mock en frontend
```

## ✅ Resultado Esperado

Si todos los checks están ✅, el proyecto está:
- 🟢 **Completamente funcional**
- 🟢 **Listo para demo**
- 🟢 **Listo para desarrollo**
- 🟢 **Listo para deploy**

## 📞 Soporte

Si algún check falla:
1. Revisa los logs en las terminales
2. Revisa la consola del navegador (F12)
3. Consulta `DEMO.md` para troubleshooting
4. Consulta `README.md` para documentación completa

---

**¡Proyecto verificado y listo! 🚀**
