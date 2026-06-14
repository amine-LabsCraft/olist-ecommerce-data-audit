"""Fonctions de nettoyage et de construction de la master_table."""
import pandas as pd
import numpy as np


DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
    "review_creation_date",
    "review_answer_timestamp",
    "shipping_limit_date",
]


def convert_dates(df: pd.DataFrame, date_columns: list) -> pd.DataFrame:
    """Convertit les colonnes en datetime ; coerce les valeurs invalides en NaT."""
    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def aggregate_payments(payments: pd.DataFrame) -> pd.DataFrame:
    """Agrege la table payments par order_id : valeur totale, type principal, nb installments max."""
    main_type = (
        payments.sort_values("payment_value", ascending=False)
                .groupby("order_id")
                .agg(payment_type_main=("payment_type", "first"))
    )
    agg = payments.groupby("order_id").agg(
        payment_value_total=("payment_value", "sum"),
        payment_installments_max=("payment_installments", "max"),
        payment_count=("payment_sequential", "count"),
    )
    return agg.join(main_type).reset_index()


def aggregate_reviews(reviews: pd.DataFrame) -> pd.DataFrame:
    """Agrege la table reviews par order_id : note moyenne / max, nb avis."""
    agg = reviews.groupby("order_id").agg(
        review_score=("review_score", "mean"),
        review_score_max=("review_score", "max"),
        review_count=("review_id", "count"),
    ).reset_index()
    return agg


def aggregate_geolocation(geolocation: pd.DataFrame) -> pd.DataFrame:
    """Agrege la geolocalisation : mediane lat/lng par zip_code_prefix."""
    return geolocation.groupby("geolocation_zip_code_prefix").agg(
        lat=("geolocation_lat", "median"),
        lng=("geolocation_lng", "median"),
    ).reset_index()


def clean_all(tables: dict) -> dict:
    """Applique le nettoyage de base : conversion dates + dedoublonnage."""
    cleaned = {}
    for name, df in tables.items():
        df = df.copy()
        df = convert_dates(df, DATE_COLUMNS)
        if name == "geolocation":
            df = aggregate_geolocation(df)
        else:
            df = df.drop_duplicates()
        cleaned[name] = df
        print(f"[CLEAN] {name}: {df.shape}")
    return cleaned


def _join_log(label, before_left, before_right, after, expected=None):
    line = f"[JOIN {label}]\n  Avant : {before_left} x {before_right}\n  Apres : {after}"
    if expected:
        line += f"\n  Attendu: {expected}"
    print(line)


def build_master_table(tables: dict) -> pd.DataFrame:
    """Realise les jointures sequentielles et retourne la master_table."""
    orders = tables["orders"]
    order_items = tables["order_items"]
    customers = tables["customers"]
    products = tables["products"]
    sellers = tables["sellers"]
    payments_agg = aggregate_payments(tables["payments"])
    reviews_agg = aggregate_reviews(tables["reviews"])
    translations = tables["translations"]

    # 1. orders + order_items
    df = orders.merge(order_items, on="order_id", how="left")
    _join_log("orders+order_items", len(orders), len(order_items), len(df),
              "card(order_items)")

    # 2. + customers
    df = df.merge(customers, on="customer_id", how="left")
    _join_log("+customers", len(df), len(customers), len(df))

    # 3. + products
    df = df.merge(products, on="product_id", how="left")
    _join_log("+products", len(df), len(products), len(df))

    # 4. + sellers
    df = df.merge(sellers, on="seller_id", how="left")
    _join_log("+sellers", len(df), len(sellers), len(df))

    # 5. + payments_agg
    df = df.merge(payments_agg, on="order_id", how="left")
    _join_log("+payments", len(df), len(payments_agg), len(df))

    # 6. + reviews_agg
    df = df.merge(reviews_agg, on="order_id", how="left")
    _join_log("+reviews", len(df), len(reviews_agg), len(df))

    # 7. + translations
    df = df.merge(translations, on="product_category_name", how="left")
    _join_log("+translations", len(df), len(translations), len(df))

    coverage = {
        "customer_id": df["customer_id"].notna().mean(),
        "product_id": df["product_id"].notna().mean(),
        "seller_id": df["seller_id"].notna().mean(),
        "payment_value_total": df["payment_value_total"].notna().mean(),
        "review_score": df["review_score"].notna().mean(),
    }
    print("\n[COVERAGE]")
    for k, v in coverage.items():
        print(f"  {k}: {v:.1%}")

    return df


def detect_temporal_inconsistencies(df: pd.DataFrame) -> dict:
    """Detecte les incoherences temporelles dans la master_table."""
    out = {}
    if "order_delivered_customer_date" in df.columns and "order_purchase_timestamp" in df.columns:
        mask = df["order_delivered_customer_date"] < df["order_purchase_timestamp"]
        out["delivery_before_purchase"] = int(mask.sum())
    if "order_approved_at" in df.columns and "order_purchase_timestamp" in df.columns:
        mask = df["order_approved_at"] < df["order_purchase_timestamp"]
        out["approval_before_purchase"] = int(mask.sum())
    if "order_estimated_delivery_date" in df.columns and "order_status" in df.columns:
        mask = (df["order_status"] == "delivered") & df["order_estimated_delivery_date"].isna()
        out["missing_estimated_for_delivered"] = int(mask.sum())
    return out
