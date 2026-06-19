from __future__ import annotations

import math
from typing import Any, Literal

import numpy as np
from sqlalchemy import text
from sqlalchemy.orm import Session

ScoreTier = Literal["poor", "average", "good"]
MetricType = Literal["cmt", "liked"]

TIER_LABELS: dict[ScoreTier, str] = {
    "poor": "Cần cải thiện",
    "average": "Ổn định",
    "good": "Rất tốt",
}

METRIC_LABELS: dict[MetricType, str] = {
    "cmt": "bình luận",
    "liked": "lượt thích",
}


class ScoreDistributionService:
    """Maps raw model scores to global percentile ranks using training distribution."""

    def __init__(self) -> None:
        self._cmt_values: np.ndarray | None = None
        self._liked_values: np.ndarray | None = None

    @property
    def is_loaded(self) -> bool:
        return self._cmt_values is not None and self._liked_values is not None

    def load_from_metadata(self, metadata: dict[str, Any]) -> bool:
        distributions = metadata.get("score_distributions")
        if not distributions:
            return False

        cmt = distributions.get("score_cmt")
        liked = distributions.get("score_liked")
        if not cmt or not liked:
            return False

        self._cmt_values = np.sort(np.asarray(cmt, dtype=np.float64))
        self._liked_values = np.sort(np.asarray(liked, dtype=np.float64))
        return True

    def load_from_db(self, db: Session) -> bool:
        try:
            rows = db.execute(
                text("SELECT score_cmt, score_liked FROM product_scores")
            ).fetchall()
        except Exception:
            return False

        if not rows:
            return False

        cmt_values = [float(row[0]) for row in rows if row[0] is not None]
        liked_values = [float(row[1]) for row in rows if row[1] is not None]
        if not cmt_values or not liked_values:
            return False

        self._cmt_values = np.sort(np.asarray(cmt_values, dtype=np.float64))
        self._liked_values = np.sort(np.asarray(liked_values, dtype=np.float64))
        return True

    def ensure_loaded(self, db: Session | None, metadata: dict[str, Any] | None) -> None:
        if self.is_loaded:
            return
        if metadata and self.load_from_metadata(metadata):
            return
        if db is not None and self.load_from_db(db):
            return
        raise RuntimeError(
            "Score distributions are not loaded. Run scripts/sync_score_distributions.py "
            "or ensure product_scores table exists in shopee.db."
        )

    def percentile(self, score: float, metric: MetricType) -> float:
        values = self._values_for(metric)
        rank = float(np.searchsorted(values, score, side="right"))
        return round(rank / len(values) * 100, 1)

    def tier(self, percentile: float) -> ScoreTier:
        if percentile >= 75:
            return "good"
        if percentile >= 25:
            return "average"
        return "poor"

    def rank_1_to_10(self, percentile: float) -> int:
        return max(1, min(10, math.ceil(percentile / 10)))

    def top_percent(self, percentile: float) -> int:
        return max(1, min(100, round(100 - percentile)))

    def description(self, score: float, percentile: float, metric: MetricType) -> str:
        metric_label = METRIC_LABELS[metric]
        p_val = round(percentile)

        if percentile >= 80:
            return f"Mức xuất sắc. Lượng {metric_label} đang tốt hơn {p_val}% các sản phẩm khác cùng tệp."
        if percentile >= 60:
            return f"Mức tốt. Lượng {metric_label} đang tốt hơn {p_val}% các sản phẩm khác cùng tệp."
        if percentile >= 40:
            return f"Mức trung bình. Lượng {metric_label} đang tốt hơn {p_val}% các sản phẩm khác cùng tệp."
            
        return f"Mức cần cải thiện. Lượng {metric_label} chỉ đang tốt hơn {p_val}% các sản phẩm khác cùng tệp."

    def build_insight(
        self,
        score: float,
        metric: MetricType,
        delta_engagement: float | None = None,
        score_delta: float | None = None,
    ) -> dict[str, Any]:
        percentile = self.percentile(score, metric)
        tier = self.tier(percentile)
        return {
            "score": round(score, 6),
            "percentile": percentile,
            "rank": self.rank_1_to_10(percentile),
            "tier": tier,
            "tier_label": TIER_LABELS[tier],
            "top_percent": self.top_percent(percentile),
            "description": self.description(score, percentile, metric),
            "delta_engagement": (
                round(delta_engagement, 4) if delta_engagement is not None else None
            ),
            "score_delta": round(score_delta, 6) if score_delta is not None else None,
        }

    def distributions_for_metadata(self) -> dict[str, list[float]]:
        if not self.is_loaded:
            raise RuntimeError("Score distributions are not loaded")
        return {
            "score_cmt": self._cmt_values.tolist(),  # type: ignore[union-attr]
            "score_liked": self._liked_values.tolist(),  # type: ignore[union-attr]
        }

    def _values_for(self, metric: MetricType) -> np.ndarray:
        if not self.is_loaded:
            raise RuntimeError("Score distributions are not loaded")
        return self._cmt_values if metric == "cmt" else self._liked_values  # type: ignore[return-value]


score_distribution_service = ScoreDistributionService()
