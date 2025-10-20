"""
Main Application Module
Punto de entrada de la aplicación FastAPI.
Configura CORS, logging y registra las rutas.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import sys
from routes import router
from routes_roadmap import router as roadmap_router

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(
    title="AI Logistics Optimizer API",
    description="API para análisis y optimización de rutas logísticas mediante clustering. Soporta rutas simples (v1) y roadmaps multi-destino (v2)",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS para desarrollo local
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite default
        "http://localhost:3000",  # React default
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar rutas
app.include_router(router, tags=["optimization-v1"])
app.include_router(roadmap_router, tags=["optimization-v2"])

logger.info("Aplicación FastAPI inicializada")


@app.on_event("startup")
async def startup_event():
    """Evento de inicio de la aplicación"""
    logger.info("=== AI Logistics Optimizer API ===")
    logger.info("Servidor iniciado correctamente")
    logger.info("Documentación disponible en: http://localhost:8000/docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Evento de cierre de la aplicación"""
    logger.info("Servidor detenido")


@app.get("/")
async def root():
    """Endpoint raíz"""
    return {
        "message": "AI Logistics Optimizer API",
        "version": "2.0.0",
        "docs": "/docs",
        "health": "/health",
        "api_versions": {
            "v1": "/analyze-routes (rutas simples)",
            "v2": "/api/v2/analyze-roadmaps (roadmaps multi-destino)"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
