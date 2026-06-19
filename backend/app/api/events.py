import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Product, ProductEvent
from app.schemas.event import EventCreate, EventCreateResponse, EventResponse
from app.services.model_service import model_service
from app.services.prediction_service import PredictionService

logger = logging.getLogger("events")

router = APIRouter(prefix="/events", tags=["events"])


def get_prediction_service() -> PredictionService:
    return PredictionService(model_service)


@router.post("", response_model=EventCreateResponse, status_code=201)
def create_event(
    payload: EventCreate,
    db: Session = Depends(get_db),
    prediction_service: PredictionService = Depends(get_prediction_service),
) -> EventCreateResponse:
    product = db.query(Product).filter(Product.product_id == payload.product_id).first()
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product {payload.product_id} not found",
        )

    event = ProductEvent(**payload.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)

    events = (
        db.query(ProductEvent)
        .filter(ProductEvent.product_id == payload.product_id)
        .order_by(ProductEvent.timestamp, ProductEvent.event_id)
        .all()
    )

    if model_service.is_loaded:
        prediction = prediction_service.predict_for_event(db, product, events, event)
        return EventCreateResponse(event_id=event.event_id, prediction=prediction)
    else:
        logger.warning("Models not loaded, skipping prediction for event %s", event.event_id)
        return EventCreateResponse(event_id=event.event_id)


@router.get("/{product_id}", response_model=list[EventResponse])
def list_events(
    product_id: int,
    db: Session = Depends(get_db),
) -> list[EventResponse]:
    product = db.query(Product).filter(Product.product_id == product_id).first()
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
    return [EventResponse.model_validate(e) for e in events]
