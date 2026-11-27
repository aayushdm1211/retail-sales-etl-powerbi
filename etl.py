import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# ---------- CONFIG (change only the password) ----------
CSV_PATH    = "data/Sample - Superstore.csv"
DB_USER     = "root"
DB_PASSWORD = "YOUR_PASSWORD"
DB_HOST     = "localhost"
DB_PORT     = 3306
DB_NAME     = "retail_sales"


def get_engine():
    url = f"mysql+pymysql://{DB_USER}:{quote_plus(DB_PASSWORD)}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(url)


# ---------- EXTRACT ----------
def extract():
    df = pd.read_csv(CSV_PATH, encoding="latin-1")
    print(f"Extracted {df.shape[0]} rows and {df.shape[1]} columns")
    return df


# ---------- TRANSFORM ----------
def transform(df):
    # 1. Clean column names: "Order ID" -> "order_id"
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(" ", "_").str.replace("-", "_"))

    # 2. Check missing values and duplicates
    print("\nMissing values per column:")
    print(df.isnull().sum())
    before = len(df)
    df = df.drop_duplicates()
    print("\nDuplicates removed:", before - len(df))
    df = df.dropna(subset=["order_id", "customer_id", "product_id"])

    # 3. Fix data types
    df["postal_code"] = df["postal_code"].fillna(0).astype(int).astype(str).str.zfill(5)
    df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")

    # 4. Three calculated columns
    df["profit_margin"] = np.round(
        np.where(df["sales"] != 0, df["profit"] / df["sales"] * 100, 0), 2
    )
    df["order_month"] = df["order_date"].dt.month
    df["order_year"] = df["order_date"].dt.year

    # 5. Split into 3 tables
    customers = df[["customer_id", "customer_name", "segment"]].drop_duplicates(subset="customer_id")
    products = df[["product_id", "category", "sub_category", "product_name"]].drop_duplicates(subset="product_id")
    orders = df[["row_id", "order_id", "order_date", "ship_date", "ship_mode",
                 "customer_id", "product_id", "city", "state", "postal_code",
                 "region", "sales", "quantity", "discount", "profit",
                 "profit_margin", "order_month", "order_year"]]
    return customers, products, orders


# ---------- LOAD ----------
def load(customers, products, orders):
    engine = get_engine()
    # Empty the tables first so the pipeline can be re-run safely
    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS = 0"))
        for table in ["orders", "products", "customers"]:
            conn.execute(text(f"TRUNCATE TABLE {table}"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS = 1"))

    customers.to_sql("customers", engine, if_exists="append", index=False)
    products.to_sql("products", engine, if_exists="append", index=False)
    orders.to_sql("orders", engine, if_exists="append", index=False, chunksize=1000)
    print(f"\nLoaded {len(customers)} customers, {len(products)} products, {len(orders)} orders")


if __name__ == "__main__":
    raw = extract()
    customers, products, orders = transform(raw)
    load(customers, products, orders)
    print("ETL finished successfully")