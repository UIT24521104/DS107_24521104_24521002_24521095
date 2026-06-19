from pathlib import Path
from typing import Any

import joblib
import numpy as np

MODELS_DIR = Path(__file__).resolve().parents[3] / "models"

REQUIRED_ARTIFACTS = (
    "model_cmt.pkl",
    "scaler_cmt.pkl",
    "model_liked.pkl",
    "scaler_liked.pkl",
    "feature_cols.pkl",
    "model_metadata.pkl",
)


class ModelService:
    """Loads and serves ML models, scalers, feature columns, and metadata at startup."""

    def __init__(self) -> None:
        self._model_cmt: Any | None = None
        self._scaler_cmt: Any | None = None
        self._model_liked: Any | None = None
        self._scaler_liked: Any | None = None
        self._feature_cols: list[str] | None = None
        self._metadata: dict[str, Any] | None = None
        self._loaded: bool = False

    @property
    def is_loaded(self) -> bool:
        return self._loaded

    @property
    def feature_cols(self) -> list[str]:
        if not self._loaded or self._feature_cols is None:
            raise RuntimeError("ML models are not loaded")
        return self._feature_cols

    @property
    def metadata(self) -> dict[str, Any]:
        if not self._loaded or self._metadata is None:
            raise RuntimeError("ML models are not loaded")
        return self._metadata

    @property
    def lag_fill_value(self) -> float:
        if not self._loaded or self._metadata is None:
            return 0.0
        return float(self._metadata.get("lag_fill_value", 0))

    def load_models(self) -> None:
        missing = [
            name for name in REQUIRED_ARTIFACTS
            if not (MODELS_DIR / name).exists()
        ]
        if missing:
            raise FileNotFoundError(
                f"Missing model artifacts in {MODELS_DIR}: {', '.join(missing)}"
            )

        self._model_cmt = joblib.load(MODELS_DIR / "model_cmt.pkl")
        self._scaler_cmt = joblib.load(MODELS_DIR / "scaler_cmt.pkl")
        self._model_liked = joblib.load(MODELS_DIR / "model_liked.pkl")
        self._scaler_liked = joblib.load(MODELS_DIR / "scaler_liked.pkl")
        self._feature_cols = joblib.load(MODELS_DIR / "feature_cols.pkl")
        self._metadata = joblib.load(MODELS_DIR / "model_metadata.pkl")
        self._loaded = True

    def predict_cmt(self, features: np.ndarray) -> float:
        if not self._loaded or self._model_cmt is None or self._scaler_cmt is None:
            raise RuntimeError("ML models are not loaded")
        scaled = self._scaler_cmt.transform(features)
        prediction = self._model_cmt.predict(scaled)
        return float(prediction[0])

    def predict_liked(self, features: np.ndarray) -> float:
        if not self._loaded or self._model_liked is None or self._scaler_liked is None:
            raise RuntimeError("ML models are not loaded")
        scaled = self._scaler_liked.transform(features)
        prediction = self._model_liked.predict(scaled)
        return float(prediction[0])


model_service = ModelService()
