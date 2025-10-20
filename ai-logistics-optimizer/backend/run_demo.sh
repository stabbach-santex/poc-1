#!/bin/bash

echo "🚀 AI Logistics Optimizer - Backend Demo"
echo "=========================================="

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "📥 Instalando dependencias..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

# Generar datos mock si no existen
if [ ! -f "mock_routes.json" ]; then
    echo "📊 Generando datos mock..."
    python generate_mock_data.py --routes 50 --scenario mixed
fi

echo ""
echo "✅ Backend configurado correctamente"
echo ""
echo "🌐 Iniciando servidor FastAPI..."
echo "   URL: http://localhost:8000"
echo "   Docs: http://localhost:8000/docs"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""

# Iniciar servidor
uvicorn main:app --reload --host 0.0.0.0 --port 8000
