"""Generate placeholder ML artifacts for local development and testing."""

import sys
from datetime import datetime
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import joblib
import lightgbm as lgb
import numpy as np
from sklearn.preprocessing import RobustScaler

from app.services.feature_service import FEATURE_COLUMNS

MODELS_DIR = Path(__file__).resolve().parents[2] / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)
X = rng.random((100, len(FEATURE_COLUMNS)))

scaler_cmt = RobustScaler()
X_cmt = scaler_cmt.fit_transform(X)
model_cmt = lgb.LGBMRegressor(n_estimators=10, verbose=-1)
model_cmt.fit(X_cmt, rng.random(100))

scaler_liked = RobustScaler()
X_liked = scaler_liked.fit_transform(X)
model_liked = lgb.LGBMRegressor(n_estimators=10, verbose=-1)
model_liked.fit(X_liked, rng.random(100))

joblib.dump(model_cmt, MODELS_DIR / "model_cmt.pkl")
joblib.dump(scaler_cmt, MODELS_DIR / "scaler_cmt.pkl")
joblib.dump(model_liked, MODELS_DIR / "model_liked.pkl")
joblib.dump(scaler_liked, MODELS_DIR / "scaler_liked.pkl")
joblib.dump(FEATURE_COLUMNS, MODELS_DIR / "feature_cols.pkl")

metadata = {
    "version": "1.0",
    "model_type": "LightGBM",
    "targets": ["score_cmt", "score_liked"],
    "n_features": len(FEATURE_COLUMNS),
    "feature_cols": FEATURE_COLUMNS,
    "cold_start_supported": True,
    "lag_fill_value": 0,
    "growth_formula": "delta / max(lag1,1)",
    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "score_distributions": {
        "score_cmt": sorted(rng.random(500).tolist()),
        "score_liked": sorted(rng.random(500).tolist()),
        "n_products": 500,
        "source": "placeholder",
    },
}
joblib.dump(metadata, MODELS_DIR / "model_metadata.pkl")

print(f"Placeholder artifacts written to {MODELS_DIR}")
print("  model_cmt.pkl")
print("  scaler_cmt.pkl")
print("  model_liked.pkl")
print("  scaler_liked.pkl")
print("  feature_cols.pkl")
print("  model_metadata.pkl")
