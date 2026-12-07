import os
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

RAW = Path("data/raw")

# table name -> CSV file name (match your actual downloaded names)
FILES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# columns that should be real dates, not text
DATE_COLS = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "order_items": ["shipping_limit_date"],
    "order_reviews": ["review_creation_date", "review_answer_timestamp"],
}

# columns to index so joins are fast
INDEXES = {
    "customers": ["customer_id", "customer_unique_id"],
    "orders": ["order_id", "customer_id"],
    "order_items": ["order_id", "product_id", "seller_id"],
    "order_payments": ["order_id"],
    "order_reviews": ["order_id"],
    "products": ["product_id"],
    "sellers": ["seller_id"],
    "geolocation": ["geolocation_zip_code_prefix"],
}


def get_engine(target: str):
    if target == "sqlite":
        return create_engine("sqlite:///olist.db")
    if target == "postgres":
        url = os.environ.get("DATABASE_URL")
        if not url:
            sys.exit(
                "Set DATABASE_URL, e.g. postgresql+psycopg2://user:password@localhost:5432/olist"
            )
        return create_engine(url)
    sys.exit("Usage: python src/load_data.py [sqlite|postgres]")


def main(target: str):
    engine = get_engine(target)

    for table, filename in FILES.items():
        csv_path = RAW / filename
        if not csv_path.exists():
            sys.exit(
                f"Missing file: {csv_path}\n"
                "Place all 9 Olist CSV files in data/raw/ and run again."
            )

        df = pd.read_csv(
            csv_path,
            dtype={
                "customer_zip_code_prefix": str,
                "seller_zip_code_prefix": str,
                "geolocation_zip_code_prefix": str,
            },
        )

        for col in DATE_COLS.get(table, []):
            df[col] = pd.to_datetime(df[col], errors="coerce")

        df.to_sql(table, engine, if_exists="replace", index=False, chunksize=10_000)
        print(f"{table:<22} {len(df):>9,} rows loaded")

    with engine.begin() as conn:
        for table, cols in INDEXES.items():
            for col in cols:
                conn.execute(
                    text(f"CREATE INDEX IF NOT EXISTS idx_{table}_{col} ON {table}({col})")
                )
    print("Indexes created. Done.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sqlite")
