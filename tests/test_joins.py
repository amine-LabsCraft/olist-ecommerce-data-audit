"""Tests sur la qualite des jointures de la master_table."""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from config import PROCESSED_DATA, RAW_DATA, FILES


@pytest.fixture(scope="module")
def master_table():
    path = PROCESSED_DATA / "master_table.csv"
    if not path.exists():
        pytest.skip("master_table.csv absent")
    return pd.read_csv(path)


@pytest.fixture(scope="module")
def orders():
    path = RAW_DATA / FILES["orders"]
    if not path.exists():
        pytest.skip("orders CSV absent")
    return pd.read_csv(path)


def test_master_table_row_count(master_table):
    """master_table doit avoir au moins 90 000 lignes."""
    assert len(master_table) >= 90_000, f"Seulement {len(master_table)} lignes"


def test_no_orphan_orders(master_table, orders):
    """Tous les order_id de master_table existent dans orders."""
    orphans = ~master_table["order_id"].isin(orders["order_id"])
    assert orphans.sum() == 0, f"{orphans.sum()} order_id orphelins"


def test_join_coverage_customers(master_table):
    """Couverture customer_id > 99%."""
    cov = master_table["customer_id"].notna().mean()
    assert cov > 0.99, f"Couverture insuffisante : {cov:.1%}"
