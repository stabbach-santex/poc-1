"""
Endpoints de la API para análisis de Roadmaps
"""

from fastapi import APIRouter, HTTPException
from typing import List
from models.roadmap_models import (
    AnalyzeRoadmapsRequest, AnalyzeRoadmapsResponse,
    CalculateImpactRequest, CalculateImpactResponse,
    Roadmap
)
from services.roadmap_optimization_service import RoadmapOptimizationService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v2", tags=["roadmaps"])

# Instancia del servicio
optimization_service = RoadmapOptimizationService()


@router.post("/analyze-roadmaps", response_model=AnalyzeRoadmapsResponse)
async def analyze_roadmaps(request: AnalyzeRoadmapsRequest):
    """
    Analiza roadmaps y genera clusters de optimización
    
    Args:
        request: Request con lista de roadmaps
        
    Returns:
        Clusters identificados, métricas y recomendaciones
        
    Ejemplo de uso:
    ```
    POST /api/v2/analyze-roadmaps
    {
      "roadmaps": [
        {
          "roadmapId": "RM-001",
          "trackingNumber": "TRK-12345",
          ...
        }
      ]
    }
    ```
    """
    try:
        logger.info(f"Recibida solicitud de análisis de {len(request.roadmaps)} roadmaps")
        
        if not request.roadmaps:
            raise HTTPException(status_code=400, detail="La lista de roadmaps no puede estar vacía")
        
        # Analizar roadmaps
        result = optimization_service.analyze_roadmaps(request.roadmaps)
        
        logger.info(f"Análisis completado: {len(result.clusters)} clusters identificados")
        
        return result
        
    except ValueError as e:
        logger.error(f"Error de validación: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error en análisis de roadmaps: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@router.post("/calculate-impact", response_model=CalculateImpactResponse)
async def calculate_impact(request: CalculateImpactRequest):
    """
    Calcula el impacto estimado de implementar un cluster
    
    Args:
        request: Request con cluster y roadmaps
        
    Returns:
        Estimación de impacto (ahorro, costos, CO2)
        
    Ejemplo de uso:
    ```
    POST /api/v2/calculate-impact
    {
      "cluster": {
        "lat": -32.5,
        "lon": -61.5
      },
      "roadmaps": [...],
      "radius": 50
    }
    ```
    """
    try:
        logger.info(f"Calculando impacto para cluster en ({request.cluster['lat']}, {request.cluster['lon']})")
        
        if not request.roadmaps:
            raise HTTPException(status_code=400, detail="La lista de roadmaps no puede estar vacía")
        
        # Calcular impacto
        result = optimization_service.calculate_cluster_impact(
            request.cluster,
            request.roadmaps,
            request.radius
        )
        
        logger.info(f"Impacto calculado: {result['estimatedSavings']['potentialSaving']:.2f} km de ahorro")
        
        return CalculateImpactResponse(**result)
        
    except ValueError as e:
        logger.error(f"Error de validación: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error en cálculo de impacto: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@router.get("/roadmap-summary/{roadmap_id}")
async def get_roadmap_summary(roadmap_id: str):
    """
    Obtiene un resumen de un roadmap específico
    
    Args:
        roadmap_id: ID del roadmap
        
    Returns:
        Resumen del roadmap
    """
    # TODO: Implementar cuando se tenga base de datos
    raise HTTPException(status_code=501, detail="Endpoint no implementado aún")


@router.get("/health")
async def health_check():
    """
    Health check del servicio de roadmaps
    
    Returns:
        Estado del servicio
    """
    return {
        "status": "healthy",
        "service": "AI Logistics Optimizer - Roadmaps API",
        "version": "2.0.0",
        "features": [
            "Multi-destination roadmaps",
            "Segment-level analysis",
            "Underutilization detection",
            "Empty return optimization"
        ]
    }
