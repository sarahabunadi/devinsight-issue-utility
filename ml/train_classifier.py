from __future__ import annotations

import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline

SEED = 42
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "week-05" / "issues_labeled.csv"
OUT_DIR = ROOT / "docs" / "week-05"
MODEL_PATH = ROOT / "ml" / "issue_classifier.joblib"


def normalize_group_key(text: str) -> str:
    return " ".join(text.lower().strip().split())


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df["text"] = df["text"].fillna("").astype(str)

    missing_count = int((df["text"].str.strip() == "").sum())
    class_counts = df["category"].value_counts().to_dict()
    df["group_key"] = df["text"].map(normalize_group_key)
    repeated_groups = int((df["group_key"].value_counts() > 1).sum())

    # Group split keeps identical/near-identical texts in the same partition (train vs test)
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=SEED)
    train_idx, test_idx = next(splitter.split(df, df["category"], groups=df["group_key"]))

    train_df = df.iloc[train_idx].copy()
    test_df = df.iloc[test_idx].copy()

    # Baseline: majority class
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(train_df["text"], train_df["category"])
    base_preds = baseline.predict(test_df["text"])
    base_acc = accuracy_score(test_df["category"], base_preds)

    # Model pipeline: TF-IDF + Logistic Regression (fitted ONLY on train split)
    clf = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, strip_accents="unicode")),
            ("model", LogisticRegression(max_iter=1000, random_state=SEED)),
        ]
    )
    clf.fit(train_df["text"], train_df["category"])
    preds = clf.predict(test_df["text"])

    acc = accuracy_score(test_df["category"], preds)
    labels = sorted(df["category"].unique())
    report_dict = classification_report(test_df["category"], preds, labels=labels, output_dict=True, zero_division=0)
    report_txt = classification_report(test_df["category"], preds, labels=labels, zero_division=0)
    cm = confusion_matrix(test_df["category"], preds, labels=labels)

    joblib.dump({"pipeline": clf, "seed": SEED, "labels": labels}, MODEL_PATH)

    errors = []
    for row, pred in zip(test_df.itertuples(), preds):
        if row.category != pred:
            errors.append({"id": row.id, "text": row.text, "true": row.category, "pred": pred})

    summary = {
        "seed": SEED,
        "rows_total": len(df),
        "train_rows": len(train_df),
        "test_rows": len(test_df),
        "missing_text_rows": missing_count,
        "repeated_text_groups": repeated_groups,
        "class_counts": class_counts,
        "baseline_accuracy": round(float(base_acc), 4),
        "model_accuracy": round(float(acc), 4),
        "macro_f1": round(float(report_dict["macro avg"]["f1-score"]), 4),
        "weighted_f1": round(float(report_dict["weighted avg"]["f1-score"]), 4),
        "errors": errors,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    md = [
        "# Week 05 - Evaluation & Error Analysis",
        "",
        "## Dataset Inspection (Pandas)",
        f"- Total rows: **{len(df)}** (Train: **{len(train_df)}**, Test: **{len(test_df)}** via `GroupShuffleSplit`, `seed={SEED}`)",
        f"- Missing text rows: **{missing_count}**",
        f"- Repeated/normalized text groups kept in one split: **{repeated_groups}**",
        f"- Class counts: `{json.dumps(class_counts)}`",
        "",
        "## Baseline vs. Model (Held-out Test Split)",
        f"- Majority-class baseline accuracy: **{base_acc:.4f}**",
        f"- TF-IDF + LogisticRegression accuracy: **{acc:.4f}**",
        f"- Macro F1: **{report_dict['macro avg']['f1-score']:.4f}** | Weighted F1: **{report_dict['weighted avg']['f1-score']:.4f}**",
        "",
        "## Classification Report",
        "```text",
        report_txt.strip(),
        "```",
        "",
        "## Confusion Matrix (rows=true, cols=pred)",
        f"Labels: `{labels}`",
        "```text",
        str(cm),
        "```",
        "",
        "## Error Analysis",
    ]
    if errors:
        for err in errors:
            md.append(f"- #{err['id']} (`true={err['true']}`, `pred={err['pred']}`): {err['text']}")
    else:
        md.append("- No misclassifications on the current held-out split (small synthetic dataset).")

    md.extend(
        [
            "",
            "## Limitations & Reproducibility",
            "- Dataset is small and synthetic; real-world issue phrasing will require expansion and a dedicated dev split for hyperparameter tuning.",
            "- Saved artifact: `ml/issue_classifier.joblib`.",
        ]
    )
    (OUT_DIR / "EVALUATION.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
