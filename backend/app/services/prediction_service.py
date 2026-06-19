from __future__ import annotations

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.database.models import Product, ProductEvent
from app.schemas.event import PredictionScores
from app.services.feature_service import (
    build_features_for_event,
    build_features_for_latest,
    features_to_array,
)
from app.services.model_service import ModelService
from app.services.score_distribution_service import score_distribution_service


class PredictionService:
    def __init__(self, model_service: ModelService) -> None:
        self._model_service = model_service

    def _get_product_or_404(self, db: Session, product_id: int) -> Product:
        product = db.query(Product).filter(Product.product_id == product_id).first()
        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product {product_id} not found",
            )
        return product

    def _get_events(self, db: Session, product_id: int) -> list[ProductEvent]:
        return (
            db.query(ProductEvent)
            .filter(ProductEvent.product_id == product_id)
            .order_by(ProductEvent.timestamp, ProductEvent.event_id)
            .all()
        )

    def _ensure_distributions(self, db: Session) -> None:
        metadata = self._model_service.metadata if self._model_service.is_loaded else None
        score_distribution_service.ensure_loaded(db, metadata)

    def _predict_raw(
        self, features: dict[str, float]
    ) -> tuple[float, float, float, float]:
        feature_array = features_to_array(
            features, self._model_service.feature_cols
        )
        score_cmt = self._model_service.predict_cmt(feature_array)
        score_liked = self._model_service.predict_liked(feature_array)
        return (
            score_cmt,
            score_liked,
            float(features.get("delta_cmt", 0.0)),
            float(features.get("delta_liked", 0.0)),
        )

    def _score_delta(
        self,
        product: Product,
        events: list[ProductEvent],
        target_event: ProductEvent,
        metric: str,
        current_score: float,
    ) -> float | None:
        sorted_events = sorted(events, key=lambda e: (e.timestamp, e.event_id))
        idx = next(
            (i for i, e in enumerate(sorted_events) if e.event_id == target_event.event_id),
            -1,
        )
        if idx <= 0:
            return None

        previous_event = sorted_events[idx - 1]
        prev_features = build_features_for_event(product, events, previous_event)
        prev_array = features_to_array(prev_features, self._model_service.feature_cols)
        if metric == "cmt":
            prev_score = self._model_service.predict_cmt(prev_array)
        else:
            prev_score = self._model_service.predict_liked(prev_array)
        return current_score - prev_score

    def _build_prediction_scores(
        self,
        db: Session,
        product: Product,
        events: list[ProductEvent],
        target_event: ProductEvent,
        features: dict[str, float],
    ) -> PredictionScores:
        self._ensure_distributions(db)

        score_cmt, score_liked, delta_cmt, delta_liked = self._predict_raw(features)
        score_delta_cmt = self._score_delta(
            product, events, target_event, "cmt", score_cmt
        )
        score_delta_liked = self._score_delta(
            product, events, target_event, "liked", score_liked
        )

        cmt_insight = score_distribution_service.build_insight(
            score_cmt,
            "cmt",
            delta_engagement=delta_cmt,
            score_delta=score_delta_cmt,
        )
        liked_insight = score_distribution_service.build_insight(
            score_liked,
            "liked",
            delta_engagement=delta_liked,
            score_delta=score_delta_liked,
        )

        return PredictionScores(
            score_cmt=round(score_cmt, 6),
            score_liked=round(score_liked, 6),
            cmt=cmt_insight,  # type: ignore[arg-type]
            liked=liked_insight,  # type: ignore[arg-type]
        )

    def predict_for_product(self, db: Session, product_id: int) -> PredictionScores:
        product = self._get_product_or_404(db, product_id)
        events = self._get_events(db, product_id)

        if not events:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"No events found for product {product_id}. Add at least one event before predicting.",
            )

        features = build_features_for_latest(product, events)
        if features is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unable to build features for prediction",
            )

        sorted_events = sorted(events, key=lambda e: (e.timestamp, e.event_id))
        latest = sorted_events[-1]
        return self._build_prediction_scores(db, product, events, latest, features)

    def predict_for_event(
        self,
        db: Session,
        product: Product,
        events: list[ProductEvent],
        target_event: ProductEvent,
    ) -> PredictionScores:
        features = build_features_for_event(product, events, target_event)
        return self._build_prediction_scores(
            db, product, events, target_event, features
        )
