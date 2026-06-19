import numpy as np

from app.database.models import Product, ProductEvent
from app.services.model_service import model_service

# Canonical feature order used when building feature dicts (must match training pipeline).
FEATURE_COLUMNS: list[str] = [
    "price",
    "flag",
    "cb_option",
    "has_discount",
    "discount_pct",
    "is_set_bo",
    "is_ao",
    "is_quan",
    "for_men",
    "for_women",
    "is_unisex",
    "mat_cotton",
    "mat_lua_kate",
    "mat_dui",
    "style_form_rong",
    "style_ke_caro",
    "has_freesize",
    "lag1_historical_sold",
    "lag1_liked_count",
    "lag1_cmt_count",
    "lag1_stock",
    "lag1_rating_star",
    "lag1_rating_count",
    "lag1_one_rating",
    "lag1_two_rating",
    "lag1_three_rating",
    "lag1_four_rating",
    "lag1_five_rating",
    "delta_historical_sold",
    "delta_liked",
    "delta_cmt",
    "growth_sold",
    "growth_liked",
    "growth_cmt",
    "obs_rank",
]


def _lag_fill_value() -> float:
    return model_service.lag_fill_value if model_service.is_loaded else 0.0


def _zero_lag_features() -> dict[str, float]:
    fill = _lag_fill_value()
    return {
        "lag1_historical_sold": fill,
        "lag1_liked_count": fill,
        "lag1_cmt_count": fill,
        "lag1_stock": fill,
        "lag1_rating_star": fill,
        "lag1_rating_count": fill,
        "lag1_one_rating": fill,
        "lag1_two_rating": fill,
        "lag1_three_rating": fill,
        "lag1_four_rating": fill,
        "lag1_five_rating": fill,
    }


def _lag_from_event(event: ProductEvent) -> dict[str, float]:
    return {
        "lag1_historical_sold": float(event.historical_sold),
        "lag1_liked_count": float(event.liked_count),
        "lag1_cmt_count": float(event.cmt_count),
        "lag1_stock": float(event.stock),
        "lag1_rating_star": float(event.rating_star),
        "lag1_rating_count": float(event.rating_count),
        "lag1_one_rating": float(event.one_rating),
        "lag1_two_rating": float(event.two_rating),
        "lag1_three_rating": float(event.three_rating),
        "lag1_four_rating": float(event.four_rating),
        "lag1_five_rating": float(event.five_rating),
    }


def _compute_delta_and_growth(
    current: ProductEvent, lag: dict[str, float]
) -> dict[str, float]:
    delta_sold = float(current.historical_sold) - lag["lag1_historical_sold"]
    delta_liked = float(current.liked_count) - lag["lag1_liked_count"]
    delta_cmt = float(current.cmt_count) - lag["lag1_cmt_count"]

    return {
        "delta_historical_sold": delta_sold,
        "delta_liked": delta_liked,
        "delta_cmt": delta_cmt,
        "growth_sold": delta_sold / max(lag["lag1_historical_sold"], 1.0),
        "growth_liked": delta_liked / max(lag["lag1_liked_count"], 1.0),
        "growth_cmt": delta_cmt / max(lag["lag1_cmt_count"], 1.0),
    }


def _static_features(product: Product) -> dict[str, float]:
    return {
        "price": float(product.price),
        "flag": float(product.flag),
        "cb_option": float(product.cb_option),
        "has_discount": 0.0,
        "discount_pct": 0.0,
        "is_set_bo": float(product.is_set_bo),
        "is_ao": float(product.is_ao),
        "is_quan": float(product.is_quan),
        "for_men": float(product.for_men),
        "for_women": float(product.for_women),
        "is_unisex": float(product.is_unisex),
        "mat_cotton": float(product.mat_cotton),
        "mat_lua_kate": float(product.mat_lua_kate),
        "mat_dui": float(product.mat_dui),
        "style_form_rong": float(product.style_form_rong),
        "style_ke_caro": float(product.style_ke_caro),
        "has_freesize": float(product.has_freesize),
    }


def build_features_for_event(
    product: Product,
    events: list[ProductEvent],
    target_event: ProductEvent,
) -> dict[str, float]:
    """Build feature vector for a specific event within chronological history."""
    sorted_events = sorted(events, key=lambda e: (e.timestamp, e.event_id))
    obs_rank = 0
    previous_event: ProductEvent | None = None

    for idx, event in enumerate(sorted_events, start=1):
        if event.event_id == target_event.event_id:
            obs_rank = idx
            break
        previous_event = event

    if obs_rank == 0:
        obs_rank = len(sorted_events)

    lag = _lag_from_event(previous_event) if previous_event else _zero_lag_features()
    temporal = _compute_delta_and_growth(target_event, lag)

    features = _static_features(product)
    features.update(lag)
    features.update(temporal)
    features["obs_rank"] = float(obs_rank)
    return features


def build_features_for_latest(
    product: Product,
    events: list[ProductEvent],
) -> dict[str, float] | None:
    """Build feature vector for the most recent event (by timestamp, then event_id)."""
    if not events:
        return None

    sorted_events = sorted(events, key=lambda e: (e.timestamp, e.event_id))
    latest = sorted_events[-1]
    return build_features_for_event(product, events, latest)


def features_to_array(
    features: dict[str, float],
    feature_cols: list[str] | None = None,
) -> np.ndarray:
    cols = feature_cols if feature_cols is not None else model_service.feature_cols
    return np.array(
        [[float(features.get(col, 0.0)) for col in cols]],
        dtype=np.float64,
    )
