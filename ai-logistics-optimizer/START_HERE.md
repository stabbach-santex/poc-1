# 🚀 START HERE - AI Logistics Optimizer

## ⚡ Ejecuta el Proyecto en 3 Pasos

### Paso 1: Abrir 2 Terminales

```
Terminal 1 (Backend)          Terminal 2 (Frontend)
┌─────────────────┐          ┌─────────────────┐
│                 │          │                 │
│   Backend API   │          │   React UI      │
│   Port 8000     │          │   Port 5173     │
│                 │          │                 │
└─────────────────┘          └─────────────────┘
```

---

### Paso 2: Ejecutar Backend

**Terminal 1:**
```bash
cd backend
chmod +x run_demo.sh
./run_demo.sh
```

**Espera a ver:**
```
✅ Backend configurado correctamente
🌐 Iniciando servidor FastAPI...
   URL: http://localhost:8000
   Docs: http://localhost:8000/docs

INFO:     Application startup complete.
```

✅ **Backend listo!**

---

### Paso 3: Ejecutar Frontend

**Terminal 2:**
```bash
cd frontend
chmod +x run_demo.sh
./run_demo.sh
```

**Espera a ver:**
```
✅ Frontend configurado correctamente
🌐 Iniciando servidor de desarrollo...
   URL: http://localhost:5173

  VITE v5.0.x  ready in xxx ms
  ➜  Local:   http://localhost:5173/
```

✅ **Frontend listo!**

---

## 🎯 Usar la Aplicación

### 1. Abrir en el Navegador
```
http://localhost:5173
```

### 2. Analizar Rutas
- Click en el botón **"🔍 Analizar Rutas"**
- Espera 2-3 segundos

### 3. Ver Resultados
- 🗺️ **Mapa**: Rutas rojas (km vacíos) y verdes (optimizadas)
- 📍 **Clusters**: Marcadores rojos en el mapa
- 📊 **Métricas**: Panel lateral con KPIs

### 4. Calcular Impacto
- Click en un marcador 📍 en el mapa
- Click en **"Calcular Impacto"** en el popup
- Ver estimación de ROI en el panel

---

## 🎬 Vista Previa

```
┌─────────────────────────────────────────────────────────────┐
│  🚛 AI Logistics Optimizer                  [🔍 Analizar]  │
├─────────────────────────────────────────────────────────────┤
│  ℹ️  15 rutas cargadas - Haz clic en "Analizar Rutas"      │
├──────────────────────────────────┬──────────────────────────┤
│                                  │  📊 Panel de Métricas    │
│         🗺️ MAPA                 │                          │
│                                  │  Total Kilómetros        │
│   🔴 Rutas con km vacíos        │  6,495 km                │
│   🟢 Rutas optimizadas          │                          │
│   📍 Clusters estratégicos      │  Kilómetros Vacíos       │
│                                  │  1,705 km                │
│                                  │                          │
│                                  │  Ratio de Vacíos         │
│                                  │  26.25%                  │
│                                  │                          │
│                                  │  💡 Impacto Estimado     │
│                                  │  Ahorro: 450 km          │
│                                  │  Reducción: 35%          │
└──────────────────────────────────┴──────────────────────────┘
```

---

## 🧪 Verificar que Funciona

### Backend
```bash
# En otra terminal
curl http://localhost:8000/health

# Debería retornar:
# {"status":"healthy","service":"AI Logistics Optimizer","version":"1.0.0"}
```

### Frontend
- Abrir: http://localhost:5173
- Deberías ver el header con el título
- El mapa debe estar visible

---

## 🐛 Problemas Comunes

### ❌ Backend no inicia

**Problema:** Puerto 8000 ocupado
```bash
# Solución: Verificar y liberar puerto
lsof -i :8000
kill -9 <PID>
```

**Problema:** Python no encontrado
```bash
# Solución: Instalar Python 3.9+
python3 --version
```

### ❌ Frontend no inicia

**Problema:** Puerto 5173 ocupado
```bash
# Solución: Verificar y liberar puerto
lsof -i :5173
kill -9 <PID>
```

**Problema:** Node no encontrado
```bash
# Solución: Instalar Node.js 16+
node --version
```

### ❌ Frontend no conecta al backend

**Solución 1:** Verificar que backend esté corriendo
```bash
curl http://localhost:8000/health
```

**Solución 2:** Activar "Modo Mock Local"
- En la UI, activar el toggle "Modo Mock Local"
- La app funcionará sin backend

---

## 📚 Documentación

### Para Empezar
- 📄 **[QUICKSTART.md](QUICKSTART.md)** - Inicio rápido
- 📄 **[README.md](README.md)** - Documentación completa

### Para Demo
- 📄 **[DEMO.md](DEMO.md)** - Guía paso a paso (7 pasos)

### Para Desarrolladores
- 📄 **[backend/README.md](backend/README.md)** - API Backend
- 📄 **[frontend/README.md](frontend/README.md)** - UI Frontend

### Para Verificar
- 📄 **[VERIFICATION.md](VERIFICATION.md)** - Checklist completo

### Índice Completo
- 📄 **[INDEX.md](INDEX.md)** - Navegación de toda la documentación

---

## 🎯 Siguiente Paso

Una vez que tengas el proyecto corriendo:

1. **Explora la UI** - Prueba todas las funcionalidades
2. **Lee DEMO.md** - Para hacer una demostración profesional
3. **Revisa el código** - Backend y Frontend están bien documentados
4. **Ejecuta tests** - `pytest backend/tests/ -v`

---

## 🌟 Características Principales

✅ **Análisis Automático** - Identifica zonas de optimización  
✅ **Clustering Inteligente** - KMeans con selección automática  
✅ **Visualización Interactiva** - Mapa con rutas y clusters  
✅ **Cálculo de ROI** - Estimación de impacto por cluster  
✅ **Modo Offline** - Funciona sin backend  
✅ **Responsive** - Adaptado a móviles y tablets  

---

## 📞 Ayuda

Si tienes problemas:

1. **Revisa los logs** en las terminales
2. **Consulta VERIFICATION.md** para troubleshooting
3. **Revisa la consola del navegador** (F12)
4. **Lee QUICKSTART.md** para soluciones rápidas

---

## ✅ Checklist Rápido

- [ ] Backend corriendo en http://localhost:8000
- [ ] Frontend corriendo en http://localhost:5173
- [ ] UI carga correctamente
- [ ] Click en "Analizar Rutas" funciona
- [ ] Mapa muestra rutas y clusters
- [ ] Panel muestra métricas
- [ ] Click en cluster muestra impacto

---

**🎉 ¡Listo para optimizar rutas! 🚛✨**

**Tiempo estimado de setup:** 3-5 minutos  
**Versión:** 1.0.0  
**Última actualización:** 2025-10-19
