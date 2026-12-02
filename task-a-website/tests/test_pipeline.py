
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pipeline import validate_data

def test_processed_files_exist():
    for name in ["orders_clean.csv", "order_items_clean.csv", "order_addons_clean.csv", "menu_catalog.csv"]:
        assert (ROOT / "data" / "processed" / name).exists()

def test_validation_rules_pass():
    report = validate_data()
    assert report["passed"].all()

def test_all_orders_are_marked_synthetic():
    orders = pd.read_csv(ROOT / "data" / "processed" / "orders_clean.csv")
    assert set(orders["data_origin"].unique()) == {"synthetic"}
