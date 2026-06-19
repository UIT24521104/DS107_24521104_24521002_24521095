from datetime import date

from pydantic import BaseModel

from app.schemas.product import ProductResponse


class DashboardSummary(BaseModel):
    current_sold: int
    current_stock: int
    obs_rank: int


class HistoryPoint(BaseModel):
    timestamp: date
    historical_sold: int
    liked_count: int
    cmt_count: int
    stock: int


class DashboardResponse(BaseModel):
    product: ProductResponse
    summary: DashboardSummary
    history: list[HistoryPoint]
