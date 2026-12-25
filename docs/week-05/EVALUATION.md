# Week 05 - Evaluation & Error Analysis

## Dataset Inspection (Pandas)
- Total rows: **32** (Train: **25**, Test: **7** via `GroupShuffleSplit`, `seed=42`)
- Missing text rows: **0**
- Repeated/normalized text groups kept in one split: **4**
- Class counts: `{"bug": 8, "ui": 8, "feature": 8, "docs": 8}`

## Baseline vs. Model (Held-out Test Split)
- Majority-class baseline accuracy: **0.1429**
- TF-IDF + LogisticRegression accuracy: **0.4286**
- Macro F1: **0.3500** | Weighted F1: **0.3429**

## Classification Report
```text
precision    recall  f1-score   support

         bug       0.00      0.00      0.00         3
        docs       0.25      1.00      0.40         1
     feature       1.00      1.00      1.00         2
          ui       0.00      0.00      0.00         1

    accuracy                           0.43         7
   macro avg       0.31      0.50      0.35         7
weighted avg       0.32      0.43      0.34         7
```

## Confusion Matrix (rows=true, cols=pred)
Labels: `['bug', 'docs', 'feature', 'ui']`
```text
[[0 2 0 1]
 [0 1 0 0]
 [0 0 2 0]
 [0 1 0 0]]
```

## Error Analysis
- #2 (`true=bug`, `pred=docs`): Database migration fails with sqlite operational error
- #3 (`true=bug`, `pred=docs`): PATCH /issues/{id} throws unhandled exception when id missing
- #5 (`true=bug`, `pred=ui`): Form submission drops status field on validation retry
- #11 (`true=ui`, `pred=docs`): Align action buttons on issue cards for narrow screens

## Limitations & Reproducibility
- Dataset is small and synthetic; real-world issue phrasing will require expansion and a dedicated dev split for hyperparameter tuning.
- Saved artifact: `ml/issue_classifier.joblib`.