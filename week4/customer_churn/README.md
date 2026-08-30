# Customer Churn Prediction

## Overview

A machine learning project for predicting customer churn using customer
demographic, service, contract, and billing information.

The main objective is to identify customers who are likely to churn so that
they can be targeted for retention efforts.

Since missing an actual churner can be costly, **Recall is used as the primary
evaluation metric**.

---

## Problem Statement

Customer churn is an important business problem because losing existing
customers can negatively affect revenue and growth.

The goal of this project is to build a classification model that predicts
whether a customer is likely to churn based on their available demographic,
service, contract, and billing information.

The project follows a complete machine learning workflow from data preparation
and feature engineering to model training, evaluation, error analysis, and
inference using a saved pipeline.

---

## Dataset

The dataset contains customer-level information including:

- Customer demographics
- Account and tenure information
- Services used by customers
- Contract details
- Billing information
- Churn status

The target variable is **Churn**, which contains two classes:

- `Yes` — Customer churned
- `No` — Customer did not churn

The dataset contains **7,043 customer records and 21 columns**.

The dataset is split into training, validation, and test sets. The test set is
kept untouched until final model evaluation.

> Dataset files are kept locally and are not uploaded to GitHub.

---

## Project Structure

```text
customer_churn/
│
├── model/
│   └── final_pipeline.joblib
│
├── features.py
├── predict_model.ipynb
├── spark_feature_engineering.ipynb
├── train_model.ipynb
├── comparison.md
├── requirements.txt
└── README.md

```
## Notebooks

### Notebook 1 — Model Development
Covers the complete model development workflow:
* Data understanding and exploration
* Data cleaning
* Evaluation strategy
* Baseline Logistic Regression
* Feature engineering
* Missing-value handling
* Categorical encoding
* Feature scaling
* Random Forest
* XGBoost
* Hyperparameter tuning
* Model comparison
* Final test evaluation
* Error analysis
* Model visualizations
* Final pipeline creation and saving

**Models evaluated include:**
* Logistic Regression
* Random Forest
* XGBoost

The final preprocessing and model workflow is saved as a single Scikit-learn `Pipeline`.

### Notebook 2 — Load & Predict
Demonstrates the inference workflow using the saved pipeline. It loads unseen customer data and generates:
* Churn predictions
* Churn probabilities

No retraining or separate preprocessing is performed. The saved pipeline automatically performs the required feature engineering, preprocessing, and prediction.

### Notebook 3 — Spark Feature Engineering
Demonstrates selected feature-engineering transformations using PySpark, including:
* `AvgMonthlySpend`
* `TenureGroup`

---

## Evaluation Strategy

The dataset is divided into:
* **Training set:** 4,930 records
* **Validation set:** 1,056 records
* **Test set:** 1,057 records

The data split uses a classification-appropriate strategy with a fixed random seed to make the experiment reproducible.

* **Recall** is used as the primary evaluation metric because the main objective is to identify as many actual churners as possible.
* **Precision** is also considered to understand the trade-off between identifying churners and generating false positive predictions.
* The test set is kept untouched until final model evaluation.

---

## Feature Engineering

Several features were created from the raw customer data:

* **TenureGroup**: Customer tenure is divided into groups (`0-12`, `13-24`, `25-48`, `49+`). This allows the model to capture different churn patterns across customer tenure ranges.
* **TotalServices**: Counts the number of additional services used by a customer, including Online Security, Online Backup, Device Protection, Tech Support, Streaming TV, and Streaming Movies.
* **AvgMonthlySpend**: Calculated as:
  $$\text{AvgMonthlySpend} = \frac{\text{TotalCharges}}{\text{tenure}}$$
  This represents the customer's average monthly spending.
* **IsHighMonthlyCharge**: Indicates whether the customer's monthly charge is above the training-data median monthly charge.
* **HasSupport**: Indicates whether the customer has either Online Security or Tech Support.

---

## Feature Engineering Concepts

### 1. One-Hot Encoding
One-Hot Encoding converts a categorical feature into multiple binary columns, where each column represents one category. For example, a `Contract` feature containing Month-to-month, One year, and Two year can be converted into separate 0/1 columns. It is useful for categorical variables where the categories do not have a natural order.
> **Limitation/Risk:** It can create a large number of features when a categorical variable contains many unique categories.

### 2. Ordinal / Label Encoding
Ordinal Encoding assigns numerical values to categories that have a meaningful order, such as Low, Medium, and High. Label Encoding also converts categories into numerical labels, but it should not be used blindly for nominal categories because the numerical values may create a false sense of ordering. It is useful when categories have a genuine ordinal relationship.
> **Limitation/Risk:** Incorrectly encoding unordered categories can cause the model to interpret arbitrary numerical values as meaningful rankings.

### 3. Target / Mean Encoding
Target or Mean Encoding replaces each category with a statistic calculated from the target variable, such as the average churn rate for that category. It can be useful for high-cardinality categorical variables because it represents a category using a numerical value instead of creating many one-hot columns.
> **Limitation/Risk:** It can cause target leakage if target information from validation or test data is used while creating the encoding. It should be calculated using training data only, with appropriate cross-validation when needed.

### 4. Scaling / Standardization
Scaling puts numerical features on comparable scales. Standardization adjusts a feature based on its mean and standard deviation. It is useful for models such as Logistic Regression, KNN, SVM, and neural networks where feature magnitude can affect model training. Tree-based models such as Random Forest and XGBoost generally do not require scaling because they make decisions using feature thresholds rather than distance or feature magnitude.
> **Limitation/Risk:** Scaling does not remove outliers, and extreme values can still influence the mean and standard deviation.

### 5. Missing-Value Imputation
Missing-value imputation replaces missing values with estimated values instead of removing the affected records. For numerical variables, common strategies include mean or median imputation. For categorical variables, the most frequent category can be used. It is useful when missing values would otherwise prevent a model from training or reduce the amount of available data.
> **Limitation/Risk:** The imputed value is only an estimate and may not represent the actual missing value.

### 6. Binning
Binning converts a continuous numerical variable into a smaller number of ranges or groups. For example, customer tenure can be divided into groups such as 0-12, 13-24, 25-48, and 49+ months. It is useful when the relationship between a numerical feature and the target may differ across ranges.
> **Limitation/Risk:** Binning can remove useful information because different values within the same bin are treated as belonging to the same group.

### 7. Interaction Features
Interaction features combine two or more existing features to represent a relationship that may not be captured by the individual features alone. For example, combining contract type and tenure could capture different churn patterns for customers with different contract and tenure combinations. They are useful when the effect of one feature may depend on another feature.
> **Limitation/Risk:** Creating too many interaction features can increase model complexity and lead to overfitting.

### 8. Ratio Features
Ratio features divide one numerical feature by another to represent a relative relationship. For example:
$$\text{AvgMonthlySpend} = \frac{\text{TotalCharges}}{\text{tenure}}$$
This can provide a more meaningful measure of customer spending than using `TotalCharges` alone.
> **Limitation/Risk:** Ratios can become undefined or unstable when the denominator is zero or very small, so appropriate handling is required.

### 9. Date / Time Features
Date and time values can be transformed into useful features such as year, month, day, day of week, or elapsed time. For example, a signup date could be converted into the number of days or months since signup. They are useful when time-related patterns can influence the prediction.
> **Limitation/Risk:** Date-derived features can introduce future information if they use information that would not have been available at prediction time.

### 10. Target Leakage
Target leakage occurs when a feature contains information about the target that would not be available when making a real-world prediction. For example, using a customer's cancellation date to predict whether the customer will churn would leak future information into the model. Leakage can produce unrealistically high validation or test performance and cause the model to perform poorly on genuinely unseen data.
> **Limitation/Risk:** Leakage can make a model appear much better during development than it actually is in production. To prevent leakage, transformations that learn information from the data should be fitted using training data only, and all features must represent information available at prediction time.

---

## Model Comparison

Validation Recall was used as the primary comparison metric.

| Model | Validation Recall | Validation Precision |
| :--- | :--- | :--- |
| **Engineered Logistic Regression** | **0.5643** | **0.6556** |
| Tuned XGBoost | 0.5286 | 0.6607 |
| Tuned Random Forest | 0.5214 | 0.6320 |
| Logistic Regression Baseline | 0.4750 | 0.6456 |

The **Engineered Logistic Regression** achieved the highest validation Recall among the evaluated models.

---

## Final Model Evaluation

The Engineered Logistic Regression was selected as the final model based on its validation Recall.

**Final performance on the untouched test set:**

| Metric | Test Score |
| :--- | :--- |
| **Recall** | 0.4733 |
| **Precision** | 0.6617 |
| **ROC-AUC** | 0.8436 |
| **Average Precision** | 0.6577 |

The difference between validation Recall (0.5643) and test Recall (0.4733) shows that performance decreased on the unseen test data. This highlights the importance of evaluating the final model on a completely untouched test set.

---

## Error Analysis

The final model produced false negatives, meaning some customers who actually churned were predicted as non-churners.

**Contract-level analysis:**

| Contract | No Churn | Churn |
| :--- | :--- | :--- |
| **Month-to-month** | 57.5% | 42.5% |
| **One year** | 85.6% | 14.4% |
| **Two year** | 98.0% | 2.0% |

**Among the false negatives:**
* **Month-to-month:** 110
* **One year:** 33
* **Two year:** 5

This indicates that the model misses a substantial number of churners in the month-to-month segment. Improving churn detection for this high-risk segment could be an area for future improvement.

---

## Final Pipeline

The complete trained pipeline is saved at:
`model/final_pipeline.joblib`

**Pipeline Flow:**
```text
Raw Customer Data
       ↓
Feature Engineering
       ↓
Missing-Value Handling
       ↓
Categorical Encoding
       ↓
Feature Scaling
       ↓
Logistic Regression
       ↓
Churn Prediction
```
## Technologies
 
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib
- PySpark
- Jupyter Notebook
## Installation
 
Clone the repository and install the required dependencies:
 
```bash
pip install -r requirements.txt
```
 
## Running the Project
 
- Run `notebooks/notebook1.ipynb` to prepare the data, engineer features, train and evaluate the models, and save the final pipeline.
- Run `notebooks/notebook2.ipynb` to load the saved pipeline and generate predictions for unseen customer data.
- Run `notebooks/notebook3.ipynb` to explore the PySpark feature-engineering implementation.
## Conclusion
 
This project demonstrates a complete customer churn prediction workflow, including data preparation, feature engineering, model development, hyperparameter tuning, evaluation, error analysis, and deployment-ready pipeline creation.
 
The **Engineered Logistic Regression** achieved the highest validation Recall among the evaluated models and was selected as the final model. On the untouched test set, the model achieved:
 
- **Recall:** 0.4733
- **Precision:** 0.6617
- **ROC-AUC:** 0.8436
The results also show that improving the detection of actual churners, particularly among month-to-month customers, remains an important area for future model improvement.
 
