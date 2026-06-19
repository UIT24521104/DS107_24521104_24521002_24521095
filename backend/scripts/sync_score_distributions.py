"""Sync global score distributions from product_scores table into model_metadata.pkl."""

import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import joblib
from sqlalchemy import create_engine, text

from app.database.database import DATABASE_URL, STORAGE_DIR

MODELS_DIR = Path(__file__).resolve().parents[2] / "models"
METADATA_PATH = MODELS_DIR / "model_metadata.pkl"


def main() -> None:
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        try:
            rows = conn.execute(
                text("SELECT score_cmt, score_liked FROM product_scores")
            ).fetchall()
        except Exception as exc:
            raise SystemExit(
                f"Table product_scores not found in {STORAGE_DIR / 'shopee.db'}: {exc}"
            ) from exc

    if not rows:
        raise SystemExit("product_scores table is empty.")

    cmt_values = sorted(float(row[0]) for row in rows if row[0] is not None)
    liked_values = sorted(float(row[1]) for row in rows if row[1] is not None)
    if not cmt_values or not liked_values:
        raise SystemExit("product_scores has no valid score values.")

    metadata: dict = {}
    if METADATA_PATH.exists():
        metadata = joblib.load(METADATA_PATH)

    metadata["score_distributions"] = {
        "score_cmt": cmt_values,
        "score_liked": liked_values,
        "n_products": len(rows),
        "source": "product_scores",
    }

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(metadata, METADATA_PATH)

    print(f"Synced {len(rows)} products into {METADATA_PATH}")
    print(f"  score_cmt: min={cmt_values[0]:.6f}, max={cmt_values[-1]:.6f}")
    print(f"  score_liked: min={liked_values[0]:.6f}, max={liked_values[-1]:.6f}")


if __name__ == "__main__":
    main()
