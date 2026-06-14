"""Tests sur les indicateurs derives."""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from config import PROCESSED_DATA
from src import indicators


@pytest.fixture(scope="module")
def df_ind():
    path = PROCESSED_DATA / "master_table.csv"
    if not path.exists():
        pytest.skip("master_table.csv absent")
    df = pd.read_csv(path, parse_dates=[
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ])
    return indicators.build_indicators(df)


def test_delai_livraison_non_negatif(df_ind):
    """delai_livraison >= 0 pour les commandes livrees."""
    delivered = df_ind[df_ind["order_status"] == "delivered"]
    invalid = (delivered["delai_livraison"] < 0).sum()
    assert invalid == 0, f"{invalid} delais negatifs"


def test_est_en_retard_boolean(df_ind):
    """est_en_retard ne contient que True / False / NaN."""
    valid = {True, False}
    unique = set(df_ind["est_en_retard"].dropna().unique())
    assert unique.issubset(valid), f"Valeurs inattendues : {unique}"


def test_montant_total_coherent(df_ind):
    """montant_total = price + freight_value."""
    diff = (df_ind["montant_total"] - (df_ind["price"].fillna(0) + df_ind["freight_value"].fillna(0))).abs()
    assert (diff < 0.01).all(), "Incoherence montant_total"


def test_score_vendeur_between_0_1(df_ind):
    """score_vendeur compris dans [0,1]."""
    scores = indicators.compute_seller_scores(df_ind, min_orders=10)
    s = scores["score_vendeur"].dropna()
    assert s.between(0, 1).all(), "Scores vendeur hors [0,1]"
