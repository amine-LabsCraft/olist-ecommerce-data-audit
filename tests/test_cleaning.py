"""Tests sur la master_table nettoyee."""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from config import PROCESSED_DATA


@pytest.fixture(scope="module")
def master_table():
    path = PROCESSED_DATA / "master_table.csv"
    if not path.exists():
        pytest.skip("master_table.csv absent — executer 02_cleaning d'abord")
    return pd.read_csv(path)


def test_no_null_in_critical_columns(master_table):
    """order_id et customer_id ne doivent pas avoir de NaN."""
    for col in ["order_id", "customer_id"]:
        assert master_table[col].isna().sum() == 0, f"NaN dans {col}"


def test_no_duplicate_order_items(master_table):
    """Pas de (order_id, order_item_id) en doublon."""
    if "order_item_id" in master_table.columns:
        dupes = master_table.duplicated(subset=["order_id", "order_item_id"]).sum()
        assert dupes == 0, f"{dupes} doublons sur (order_id, order_item_id)"


def test_delivery_date_after_purchase(master_table):
    """Pour les commandes livrees, la date de livraison >= date d'achat."""
    delivered = master_table[master_table["order_status"] == "delivered"].copy()
    delivered["p"] = pd.to_datetime(delivered["order_purchase_timestamp"], errors="coerce")
    delivered["d"] = pd.to_datetime(delivered["order_delivered_customer_date"], errors="coerce")
    invalid = ((delivered["d"] < delivered["p"]) & delivered["d"].notna()).sum()
    assert invalid == 0, f"{invalid} commandes avec livraison avant achat"


def test_price_positive(master_table):
    """price > 0 et freight_value >= 0."""
    p = master_table["price"].dropna()
    f = master_table["freight_value"].dropna()
    assert (p > 0).all(), "Des prix <= 0 detectes"
    assert (f >= 0).all(), "Des frais < 0 detectes"


def test_review_score_range(master_table):
    """review_score doit etre entre 1 et 5."""
    scores = master_table["review_score"].dropna()
    assert scores.between(1, 5).all(), "Notes hors plage [1-5]"
