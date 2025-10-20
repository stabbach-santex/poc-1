# ⚡ Quick Start Guide

Ejecuta el proyecto en **menos de 5 minutos**.

## 🚀 Opción 1: Scripts Automatizados (Recomendado)

### Backend
```bash
cd backend
chmod +x run_demo.sh
./run_demo.sh
```
✅ Backend corriendo en `http://localhost:8000`

### Frontend (nueva terminal)
```bash
cd frontend
chmod +x run_demo.sh
./run_demo.sh
```
✅ Frontend corriendo en `http://localhost:5173`

---

## 🔧 Opción 2: Manual

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python generate_mock_data.py --routes 50
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 🎯 Uso Rápido

1. Abre `http://localhost:5173` en tu navegador
2. Click en **"Analizar Rutas"**
3. Observa el mapa con rutas y clusters
4. Click en un cluster 📍 para ver el impacto estimado

---

## 🧪 Tests

```bash
# Backend
cd backend
pytest tests/ -v

# Frontend
cd frontend
npm run lint
```

---

## 📚 Más Información

- [README Principal](README.md) - Documentación completa
- [DEMO.md](DEMO.md) - Guía de demostración paso a paso
- [Backend README](backend/README.md) - Detalles del API
- [Frontend README](frontend/README.md) - Detalles de la UI

---

## 🐛 Problemas Comunes

**Backend no inicia:**
```bash
# Verificar Python
python --version  # Debe ser 3.9+

# Reinstalar dependencias
pip install -r requirements.txt
```

**Frontend no inicia:**
```bash
# Verificar Node
node --version  # Debe ser 16+

# Reinstalar dependencias
rm -rf node_modules package-lock.json
npm install
```

**No conecta al backend:**
- Activa "Modo Mock Local" en la UI
- O verifica que el backend esté en `http://localhost:8000`

---

## 📞 Soporte

Si encuentras problemas, revisa:
1. Los logs en las terminales
2. La consola del navegador (F12)
3. La documentación en `/docs` del backend

---

**¡Listo para optimizar rutas! 🚛✨**
