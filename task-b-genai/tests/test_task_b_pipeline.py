
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pipeline import validate_data

def test_required_task_b_files_exist():
    required = [
        ROOT / "data/processed/customer_questions_clean.csv",
        ROOT / "data/splits/train.csv",
        ROOT / "data/splits/test.csv",
        ROOT / "reports/validation_report.csv"
    ]
    assert all(p.exists() for p in required)

def test_all_validation_rules_pass():
    report = validate_data()
    assert report["passed"].all()

def test_four_intents_are_present():
    df = pd.read_csv(ROOT / "data/processed/customer_questions_clean.csv")
    assert set(df["intent"].unique()) == {"tanya_produk", "pemesanan", "keluhan", "lainnya"}

def test_all_records_are_synthetic():
    df = pd.read_csv(ROOT / "data/processed/customer_questions_clean.csv")
    assert set(df["data_origin"].unique()) == {"synthetic"}
