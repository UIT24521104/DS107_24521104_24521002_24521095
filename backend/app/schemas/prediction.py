from pydantic import BaseModel

from app.schemas.dashboard import DashboardResponse, DashboardSummary, HistoryPoint
from app.schemas.event import PredictionScores
from app.schemas.product import ProductResponse


class AnalyzeResponse(BaseModel):
    product: ProductResponse
    summary: DashboardSummary
    history: list[HistoryPoint]
    prediction: PredictionScores
