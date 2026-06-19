from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.event import PredictionScores
from app.schemas.prediction import AnalyzeResponse
from app.services.dashboard_service import DashboardService
from app.services.model_service import model_service
from app.services.prediction_service import PredictionService

router = APIRouter(tags=["prediction"])

dashboard_service = DashboardService()


def get_prediction_service() -> PredictionService:
    return PredictionService(model_service)


@router.post("/predict/{product_id}", response_model=PredictionScores)
def predict_product(
    product_id: int,
    db: Session = Depends(get_db),
    prediction_service: PredictionService = Depends(get_prediction_service),
) -> PredictionScores:
    if not model_service.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Models not loaded. Place model files (.pkl) in the models/ directory.",
        )
    return prediction_service.predict_for_product(db, product_id)


@router.post("/analyze/{product_id}", response_model=AnalyzeResponse)
def analyze_product(
    product_id: int,
    db: Session = Depends(get_db),
    prediction_service: PredictionService = Depends(get_prediction_service),
) -> AnalyzeResponse:
    if not model_service.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Models not loaded. Place model files (.pkl) in the models/ directory.",
        )
    dashboard = dashboard_service.get_dashboard(db, product_id)
    prediction = prediction_service.predict_for_product(db, product_id)

    return AnalyzeResponse(
        product=dashboard.product,
        summary=dashboard.summary,
        history=dashboard.history,
        prediction=prediction,
    )
