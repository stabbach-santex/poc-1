#!/bin/bash

echo "🚀 AI Logistics Optimizer - Frontend Demo"
echo "=========================================="

# Verificar si node está instalado
if ! command -v node &> /dev/null; then
    echo "❌ Error: Node.js no está instalado"
    echo "Por favor instala Node.js 16+ desde https://nodejs.org/"
    exit 1
fi

# Verificar si npm está instalado
if ! command -v npm &> /dev/null; then
    echo "❌ Error: npm no está instalado"
    exit 1
fi

echo "✅ Node.js $(node --version) detectado"
echo "✅ npm $(npm --version) detectado"
echo ""

# Verificar si node_modules existe
if [ ! -d "node_modules" ]; then
    echo "📦 Instalando dependencias..."
    npm install
    echo ""
fi

echo "✅ Frontend configurado correctamente"
echo ""
echo "🌐 Iniciando servidor de desarrollo..."
echo "   URL: http://localhost:5173"
echo ""
echo "⚠️  Asegúrate de que el backend esté ejecutándose en http://localhost:8000"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""

# Iniciar servidor de desarrollo
npm run dev
