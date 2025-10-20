"""
API Routes Module
Define los endpoints de la API FastAPI.
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
import logging
from services.optimization_service import OptimizationService

logger = logging.getLogger(__name__)
router = APIRouter()

# Instancia global del servicio
optimization_service = OptimizationService()


class AnalyzeRoutesRequest(BaseModel):
    """Request para análisis de rutas"""
    routes: List[Dict[str, Any]] = Field(..., min_items=1, description="Lista de rutas a analizar")


class CalculateImpactRequest(BaseModel):
    """Request para cálculo de impacto"""
    cluster: Dict[str, float] = Field(..., description="Cluster con lat y lon")
    routes: List[Dict[str, Any]] = Field(..., min_items=1, description="Lista de rutas")
    radius: Optional[float] = Field(50.0, ge=1, le=500, description="Radio de influencia en km")


@router.post("/analyze-routes", status_code=status.HTTP_200_OK)
async def analyze_routes(request: AnalyzeRoutesRequest) -> Dict[str, Any]:
    """
    Analiza rutas y genera clusters de optimización.
    
    Args:
        request: AnalyzeRoutesRequest con lista de rutas
        
    Returns:
        Diccionario con clusters y métricas
        
    Raises:
        HTTPException: Si hay error en el procesamiento
    """
    try:
        logger.info(f"Recibida solicitud de análisis con {len(request.routes)} rutas")
        
        result = optimization_service.analyze_routes(request.routes)
        
        logger.info(f"Análisis completado: {len(result['clusters'])} clusters, métricas: {result['metrics']}")
        
        return {
            "clusters": result["clusters"],
            "metrics": result["metrics"]
        }
        
    except ValueError as e:
        logger.error(f"Error de validación: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error en los datos de entrada: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Error interno: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )


@router.post("/calculate-impact", status_code=status.HTTP_200_OK)
async def calculate_impact(request: CalculateImpactRequest) -> Dict[str, Any]:
    """
    Calcula el impacto estimado de implementar un cluster.
    
    Args:
        request: CalculateImpactRequest con cluster, rutas y radio
        
    Returns:
        Diccionario con estimatedSavings
        
    Raises:
        HTTPException: Si hay error en el procesamiento
    """
    try:
        logger.info(
            f"Recibida solicitud de cálculo de impacto para cluster "
            f"({request.cluster.get('lat')}, {request.cluster.get('lon')}) "
            f"con {len(request.routes)} rutas y radio {request.radius}km"
        )
        
        # Validar que el cluster tenga lat y lon
        if 'lat' not in request.cluster or 'lon' not in request.cluster:
            raise ValueError("El cluster debe tener campos 'lat' y 'lon'")
        
        result = optimization_service.calculate_impact(
            cluster=request.cluster,
            raw_routes=request.routes,
            radius=request.radius
        )
        
        logger.info(f"Cálculo de impacto completado: {result['estimatedSavings']}")
        
        return result
        
    except ValueError as e:
        logger.error(f"Error de validación: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error en los datos de entrada: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Error interno: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )


@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check() -> Dict[str, str]:
    """
    Endpoint de health check.
    
    Returns:
        Estado del servicio
    """
    return {
        "status": "healthy",
        "service": "AI Logistics Optimizer",
        "version": "1.0.0"
    }
