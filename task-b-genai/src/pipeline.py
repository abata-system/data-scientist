
from pathlib import Path
import argparse
import json
import re
import unicodedata
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
SPLITS = ROOT / "data" / "splits"
REPORTS = ROOT / "reports"

INTENTS = ["tanya_produk", "pemesanan", "keluhan", "lainnya"]
LABEL_ALIASES = {
    "tanya produk": "tanya_produk",
    "produk": "tanya_produk",
    "pemesanan_pesanan": "pemesanan",
    "keluhan_pelanggan": "keluhan",
    "lain": "lainnya",
    "other": "lainnya"
}

def assess_data():
    path = RAW / "customer_questions_raw.csv"
    df = pd.read_csv(path)
    canonical = set(INTENTS)
    report = {
        "dataset": "customer_questions_raw.csv",
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "missing_question_text": int(df["question_text"].isna().sum() + df["question_text"].astype(str).str.strip().eq("").sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "duplicate_question_text": int(df["question_text"].fillna("").astype(str).str.strip().duplicated().sum()),
        "missing_intent": int(df["intent"].isna().sum()),
        "noncanonical_intent_labels": int((~df["intent"].fillna("").astype(str).str.strip().isin(canonical)).sum()),
        "unique_intents": sorted(df["intent"].dropna().astype(str).unique().tolist()),
        "text_length_min": int(df["question_text"].fillna("").astype(str).str.len().min()),
        "text_length_median": float(df["question_text"].fillna("").astype(str).str.len().median()),
        "text_length_max": int(df["question_text"].fillna("").astype(str).str.len().max()),
        "data_origin_values": sorted(df["data_origin"].dropna().astype(str).unique().tolist())
    }
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "data_assessment_summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    df["intent"].fillna("MISSING").value_counts().rename_axis("intent").reset_index(name="count").to_csv(REPORTS / "raw_class_distribution.csv", index=False)
    return report

def normalize_text(value):
    if pd.isna(value):
        return ""
    text = unicodedata.normalize("NFKC", str(value))
    text = re.sub(r"\s+", " ", text).strip()
    return text

def clean_data():
    df = pd.read_csv(RAW / "customer_questions_raw.csv")
    before = len(df)
    log = []

    df["question_text_clean"] = df["question_text"].apply(normalize_text)
    blank_mask = df["question_text_clean"].eq("")
    removed_blank = int(blank_mask.sum())
    df = df.loc[~blank_mask].copy()
    log.append({"step": "Remove empty question", "rows_affected": removed_blank, "reason": "Pertanyaan kosong tidak dapat digunakan untuk klasifikasi."})

    df["intent_clean"] = df["intent"].fillna("").astype(str).str.strip().str.lower()
    df["intent_clean"] = df["intent_clean"].replace(LABEL_ALIASES)
    invalid_mask = ~df["intent_clean"].isin(INTENTS)
    invalid_count = int(invalid_mask.sum())
    if invalid_count:
        df = df.loc[~invalid_mask].copy()
    log.append({"step": "Normalize intent labels", "rows_affected": invalid_count, "reason": "Alias label dinormalisasi; label yang tidak dikenal dikeluarkan untuk ditinjau."})

    before_dedup = len(df)
    df = df.drop_duplicates(subset=["question_text_clean"], keep="first").copy()
    removed_dupes = before_dedup - len(df)
    log.append({"step": "Remove duplicate question text", "rows_affected": removed_dupes, "reason": "Pertanyaan identik dipertahankan satu kali."})

    df["intent"] = df["intent_clean"]
    df["question_text"] = df["question_text_clean"]
    df["data_origin"] = "synthetic"
    df["source_type"] = df["source_type"].fillna("synthetic_scenario_generation")
    df = df[["question_id", "question_text", "intent", "scenario_id", "scenario_topic", "source_type", "data_origin"]]
    df = df.sort_values(["intent", "scenario_id", "question_id"]).reset_index(drop=True)

    PROCESSED.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED / "customer_questions_clean.csv", index=False)
    pd.DataFrame(log).to_csv(REPORTS / "cleaning_log.csv", index=False)
    return df, pd.DataFrame(log)

def analyze_class_distribution():
    df = pd.read_csv(PROCESSED / "customer_questions_clean.csv")
    counts = df["intent"].value_counts().reindex(INTENTS, fill_value=0)
    total = int(counts.sum())
    distribution = pd.DataFrame({
        "intent": counts.index,
        "count": counts.values,
        "percentage": (counts.values / total * 100).round(2)
    })
    max_count = int(counts.max())
    min_count = int(counts[counts > 0].min()) if (counts > 0).any() else 0
    ratio = float(max_count / min_count) if min_count else None
    distribution["max_min_imbalance_ratio"] = ratio
    distribution["imbalance_flag"] = "IMBALANCED" if ratio is not None and ratio >= 1.5 else "BALANCED_OR_MILD"
    REPORTS.mkdir(parents=True, exist_ok=True)
    distribution.to_csv(REPORTS / "class_distribution.csv", index=False)
    return distribution

def prepare_splits(test_size=0.2, random_state=42):
    df = pd.read_csv(PROCESSED / "customer_questions_clean.csv")
    train_parts, test_parts = [], []
    for intent in INTENTS:
        subset = df[df["intent"] == intent].copy()
        groups = sorted(subset["scenario_id"].unique().tolist())
        if len(groups) < 5:
            raise ValueError(f"Intent {intent} memerlukan setidaknya 5 scenario group untuk group-aware split.")
        train_groups, test_groups = train_test_split(
            groups, test_size=test_size, random_state=random_state
        )
        train_parts.append(subset[subset["scenario_id"].isin(train_groups)])
        test_parts.append(subset[subset["scenario_id"].isin(test_groups)])
    train = pd.concat(train_parts, ignore_index=True).sample(frac=1, random_state=random_state).reset_index(drop=True)
    test = pd.concat(test_parts, ignore_index=True).sample(frac=1, random_state=random_state).reset_index(drop=True)

    SPLITS.mkdir(parents=True, exist_ok=True)
    train.to_csv(SPLITS / "train.csv", index=False)
    test.to_csv(SPLITS / "test.csv", index=False)

    overlap = set(train["scenario_id"]) & set(test["scenario_id"])
    split_report = pd.DataFrame([
        {"split": "train", "rows": len(train), "unique_scenarios": train["scenario_id"].nunique()},
        {"split": "test", "rows": len(test), "unique_scenarios": test["scenario_id"].nunique()}
    ])
    split_report.to_csv(REPORTS / "train_test_distribution.csv", index=False)
    integrity = {
        "test_size_target": test_size,
        "random_state": random_state,
        "train_rows": int(len(train)),
        "test_rows": int(len(test)),
        "scenario_group_overlap_count": int(len(overlap)),
        "scenario_group_overlap": sorted(overlap),
        "all_intents_in_train": sorted(train["intent"].unique().tolist()) == sorted(INTENTS),
        "all_intents_in_test": sorted(test["intent"].unique().tolist()) == sorted(INTENTS),
        "split_strategy": "stratified-by-intent group split; scenario_id is kept wholly in one split"
    }
    (REPORTS / "split_integrity.json").write_text(json.dumps(integrity, indent=2, ensure_ascii=False), encoding="utf-8")
    return train, test, integrity

def validate_data():
    clean = pd.read_csv(PROCESSED / "customer_questions_clean.csv")
    train = pd.read_csv(SPLITS / "train.csv")
    test = pd.read_csv(SPLITS / "test.csv")
    allowed = set(INTENTS)
    overlap = set(train["scenario_id"]) & set(test["scenario_id"])
    checks = [
        ("question_id unik", clean["question_id"].is_unique, len(clean), "Setiap pertanyaan memiliki ID unik."),
        ("question_text tidak kosong", bool(clean["question_text"].astype(str).str.strip().ne("").all()), len(clean), "Tidak ada teks pertanyaan kosong."),
        ("tidak ada pertanyaan duplikat", bool(~clean["question_text"].duplicated().any()), len(clean), "Teks pertanyaan unik setelah cleaning."),
        ("label sesuai taxonomy", bool(set(clean["intent"].unique()).issubset(allowed)), len(clean), "Seluruh label termasuk empat intent yang disepakati."),
        ("satu scenario satu intent", bool(clean.groupby("scenario_id")["intent"].nunique().max() == 1), clean["scenario_id"].nunique(), "Setiap kelompok skenario hanya memiliki satu label intent."),
        ("seluruh data ditandai sintetis", bool(set(clean["data_origin"].unique()) == {"synthetic"}), len(clean), "Tidak ada data pelanggan nyata."),
        ("seluruh intent ada di train", set(train["intent"].unique()) == allowed, len(train), "Keempat intent muncul pada data latih."),
        ("seluruh intent ada di test", set(test["intent"].unique()) == allowed, len(test), "Keempat intent muncul pada data uji."),
        ("tidak ada scenario leakage", len(overlap) == 0, len(train) + len(test), "Satu scenario_id tidak muncul di train dan test sekaligus."),
        ("train dan test tidak tumpang tindih ID", len(set(train["question_id"]) & set(test["question_id"])) == 0, len(train) + len(test), "ID pertanyaan train dan test terpisah."),
    ]
    report = pd.DataFrame(checks, columns=["validation_rule", "passed", "records_checked", "notes"])
    report["status"] = np.where(report["passed"], "PASS", "CHECK")
    REPORTS.mkdir(parents=True, exist_ok=True)
    report.to_csv(REPORTS / "validation_report.csv", index=False)
    return report

def run_all():
    assessment = assess_data()
    clean, cleaning_log = clean_data()
    distribution = analyze_class_distribution()
    train, test, split_integrity = prepare_splits()
    validation = validate_data()
    return assessment, cleaning_log, distribution, split_integrity, validation

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Abata Task B - DS dataset preparation for Gen AI")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--assess", action="store_true")
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--distribution", action="store_true")
    parser.add_argument("--split", action="store_true")
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()
    if args.all:
        result = run_all()
        print("Pipeline Task B selesai.")
        print("Assessment:", result[0])
        print("Distribution:\\n", result[2].to_string(index=False))
        print("Split integrity:", result[3])
        print("Validation:\\n", result[4].to_string(index=False))
    else:
        if args.assess: print(assess_data())
        if args.clean: print(clean_data()[1].to_string(index=False))
        if args.distribution: print(analyze_class_distribution().to_string(index=False))
        if args.split: print(prepare_splits()[2])
        if args.validate: print(validate_data().to_string(index=False))
