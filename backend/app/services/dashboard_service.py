from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.database.models import Product, ProductEvent
from app.schemas.dashboard import DashboardResponse, DashboardSummary, HistoryPoint
from app.schemas.product import ProductResponse


class DashboardService:
    def get_dashboard(self, db: Session, product_id: int) -> DashboardResponse:
        product = (
            db.query(Product).filter(Product.product_id == product_id).first()
        )
        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product {product_id} not found",
            )

        events = (
            db.query(ProductEvent)
            .filter(ProductEvent.product_id == product_id)
            .order_by(ProductEvent.timestamp, ProductEvent.event_id)
            .all()
        )

        history = [
            HistoryPoint(
                timestamp=event.timestamp,
                historical_sold=event.historical_sold,
                liked_count=event.liked_count,
                cmt_count=event.cmt_count,
                stock=event.stock,
            )
            for event in events
        ]

        if events:
            latest = events[-1]
            summary = DashboardSummary(
                current_sold=latest.historical_sold,
                current_stock=latest.stock,
                obs_rank=len(events),
            )
        else:
            summary = DashboardSummary(
                current_sold=0,
                current_stock=0,
                obs_rank=0,
            )

        return DashboardResponse(
            product=ProductResponse.model_validate(product),
            summary=summary,
            history=history,
        )
