# Model Comparison & Selection Reasoning

## Evaluation Setup

- **Primary metric:** Recall (missing an actual churner is costlier than a false alarm, since it means the company fails to target that customer with retention efforts)
- **Secondary metric:** Precision (supporting metric only)
- **Split:** 70% train / 15% validation / 15% test, stratified, `random_state=42`
- Validation set used for model comparison and tuning; test set kept untouched until the final model was selected.

## Validation Set Comparison

| Model | Validation Recall | Validation Precision |
|---|---|---|
| **Engineered Logistic Regression** | **0.5643** | 0.6556 |
| Tuned XGBoost | 0.5286 | 0.6607 |
| Tuned Random Forest | 0.5214 | 0.6320 |
| Logistic Regression (Baseline) | 0.4750 | 0.6456 |

### Notes on how each score was reached

- **Baseline Logistic Regression** — trained on raw `tenure` and `MonthlyCharges` only, no feature engineering. Recall: 0.4750.
- **Engineered Logistic Regression** — same model family, but with engineered features (`TenureGroup`, `TotalServices`, `AvgMonthlySpend`, `IsHighMonthlyCharge`, `HasSupport`) plus full preprocessing (imputation, scaling, one-hot encoding). Recall improved ~8.9 points to 0.5643.
- **Random Forest** — untuned model showed heavy overfitting (train Recall 0.9954 vs. validation 0.5143). Complexity-control experiments (`max_depth`, `min_samples_leaf`) reduced overfitting but never beat the default's validation Recall. After `RandomizedSearchCV` (5-fold CV, scoring=recall), best config reached CV Recall 0.5161 → validation Recall 0.5214.
- **XGBoost** — untuned model generalized better than Random Forest (train 0.6300 vs. validation 0.5357). Depth experiments showed validation Recall peaking at shallow depth (`max_depth=2`: 0.5429) and degrading with deeper trees. After `RandomizedSearchCV`, best config reached CV Recall 0.5298 → validation Recall 0.5286 — essentially flat versus the untuned model, showing a better CV score doesn't guarantee better held-out performance.

## Why Engineered Logistic Regression Was Selected

1. **Highest validation Recall** (0.5643) among all four models — directly aligned with the chosen primary metric.
2. **Competitive precision** (0.6556) — close to XGBoost's 0.6607, so the recall gain wasn't bought at a steep precision cost.
3. **Simplicity** — a linear model with engineered features outperformed two tuned tree ensembles, and is easier to interpret, maintain, and deploy.
4. **No leakage** — all engineered features use only information available at prediction time; the median used for `IsHighMonthlyCharge` was computed from training data only and reused for validation/test.

