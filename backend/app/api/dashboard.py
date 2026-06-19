from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.dashboard import DashboardResponse
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

dashboard_service = DashboardService()


@router.get("/{product_id}", response_model=DashboardResponse)
def get_dashboard(
    product_id: int,
    db: Session = Depends(get_db),
) -> DashboardResponse:
    return dashboard_service.get_dashboard(db, product_id)
