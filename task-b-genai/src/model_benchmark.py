
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)

ROOT = Path(__file__).resolve().parents[1]
SPLITS = ROOT / "data" / "splits"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"
LABELS = ["tanya_produk", "pemesanan", "keluhan", "lainnya"]

def benchmark_models():
    train = pd.read_csv(SPLITS / "train.csv")
    test = pd.read_csv(SPLITS / "test.csv")
    X_train, y_train = train["question_text"], train["intent"]
    X_test, y_test = test["question_text"], test["intent"]

    models = {
        "TF-IDF word (1,2) + Logistic Regression": Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)),
            ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced", random_state=42))
        ]),
        "TF-IDF word (1,2) + LinearSVC": Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)),
            ("classifier", LinearSVC(class_weight="balanced", random_state=42))
        ])
    }

    result_rows = []
    prediction_map = {}
    REPORTS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    for idx, (name, model) in enumerate(models.items(), start=1):
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        prediction_map[name] = pred.tolist()
        metrics = {
            "model_configuration": name,
            "accuracy": accuracy_score(y_test, pred),
            "precision_macro": precision_score(y_test, pred, average="macro", zero_division=0),
            "recall_macro": recall_score(y_test, pred, average="macro", zero_division=0),
            "f1_macro": f1_score(y_test, pred, average="macro", zero_division=0),
            "f1_weighted": f1_score(y_test, pred, average="weighted", zero_division=0),
            "imbalance_handling": "class_weight=balanced"
        }
        result_rows.append(metrics)

        report = classification_report(y_test, pred, labels=LABELS, output_dict=True, zero_division=0)
        pd.DataFrame(report).T.to_csv(REPORTS / f"classification_report_model_{idx}.csv")

        cm = confusion_matrix(y_test, pred, labels=LABELS)
        cm_df = pd.DataFrame(cm, index=LABELS, columns=LABELS)
        cm_df.to_csv(REPORTS / f"confusion_matrix_model_{idx}.csv")

        fig, ax = plt.subplots(figsize=(7, 5))
        im = ax.imshow(cm, interpolation="nearest")
        ax.set_title(f"Confusion Matrix – Model {idx}")
        ax.set_xlabel("Predicted label")
        ax.set_ylabel("True label")
        ax.set_xticks(range(len(LABELS)), LABELS, rotation=25, ha="right")
        ax.set_yticks(range(len(LABELS)), LABELS)
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                ax.text(j, i, str(cm[i, j]), ha="center", va="center")
        fig.colorbar(im, ax=ax)
        fig.tight_layout()
        fig.savefig(FIGURES / f"confusion_matrix_model_{idx}.png", dpi=160)
        plt.close(fig)

    results = pd.DataFrame(result_rows).sort_values("f1_macro", ascending=False)
    results.to_csv(REPORTS / "model_comparison.csv", index=False)
    winner = results.iloc[0].to_dict()
    summary = {
        "evaluation_type": "exploratory baseline comparison for DS support",
        "test_rows": int(len(test)),
        "same_train_test_split": True,
        "primary_selection_metric": "f1_macro",
        "recommended_baseline": winner["model_configuration"],
        "recommended_baseline_f1_macro": float(winner["f1_macro"]),
        "caution": "Synthetic data only. Results are not evidence of real-customer performance and are not a production model selection."
    }
    (REPORTS / "model_comparison_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    predictions = test[["question_id", "question_text", "intent"]].copy()
    for i, (name, pred) in enumerate(prediction_map.items(), start=1):
        predictions[f"prediction_model_{i}"] = pred
    predictions.to_csv(REPORTS / "test_predictions_baseline.csv", index=False)
    return results, summary

if __name__ == "__main__":
    results, summary = benchmark_models()
    print(results.to_string(index=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))
