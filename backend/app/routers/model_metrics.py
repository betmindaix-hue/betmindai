from fastapi import APIRouter
from typing import List, Dict, Any

from app.services.model_diagnostics_service import ModelDiagnosticsService

router = APIRouter(prefix="/model-metrics", tags=["model-metrics"])


@router.post("/")
def model_metrics(predictions: List[Dict[str, Any]]):
    return ModelDiagnosticsService.analyze(predictions)