"""Create product_scores table from new_data_table when training scores are unavailable."""

import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from sqlalchemy import create_engine, text

from app.database.database import DATABASE_URL, STORAGE_DIR


def main() -> None:
    engine = create_engine(DATABASE_URL)
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE IF NOT EXISTS product_scores (
                    itemid INTEGER PRIMARY KEY,
                    score_cmt REAL NOT NULL,
                    score_liked REAL NOT NULL
                )
                """
            )
        )

        existing = conn.execute(text("SELECT COUNT(*) FROM product_scores")).scalar()
        if existing and existing > 0:
            print(f"product_scores already has {existing} rows — skipped.")
            return

        conn.execute(
            text(
                """
                INSERT INTO product_scores (itemid, score_cmt, score_liked)
                SELECT
                    itemid,
                    CAST(cmt_count AS REAL) / MAX(historical_sold, 1.0) AS score_cmt,
                    CAST(liked_count AS REAL) / MAX(historical_sold, 1.0) AS score_liked
                FROM new_data_table
                WHERE historical_sold > 0
                """
            )
        )
        count = conn.execute(text("SELECT COUNT(*) FROM product_scores")).scalar()
        print(f"Seeded {count} rows into product_scores in {STORAGE_DIR / 'shopee.db'}")


if __name__ == "__main__":
    main()
