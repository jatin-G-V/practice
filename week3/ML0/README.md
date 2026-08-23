#  Flight Price Prediction using Linear Regression

##  Project Overview

This project analyzes flight booking data and builds a **Linear Regression model** to predict flight ticket prices.

The project covers the complete machine learning workflow:

* Data loading and understanding
* Data cleaning and quality checks
* Exploratory Data Analysis (EDA)
* Categorical feature encoding
* Train-test splitting
* Linear Regression model training
* Model evaluation
* Actual vs Predicted visualization
* Residual analysis

---

##  Dataset

The dataset contains **300,153 flight booking records** with information such as:

* Airline
* Flight
* Source City
* Departure Time
* Number of Stops
* Arrival Time
* Destination City
* Class
* Duration
* Days Left Before Departure
* Price

###  Target Variable

The target variable for this project is:

```text
price
```

---

## 1. 🔍 Data Understanding

The dataset was initially inspected to understand:

* Number of rows and columns
* Data types
* Missing values
* Basic statistical summary
* Unique values in categorical columns

The dataset contains:

```text
300,153 records
```

---

## 2.  Exploratory Data Analysis (EDA)

EDA was performed **before encoding the categorical variables**.

The analysis included:

* Distribution of numerical variables
* Relationship between features and price
* Correlation analysis
* Missing value analysis
* Understanding categorical variables
* Identifying high-cardinality features

### High-Cardinality `flight` Feature

The `flight` column contains **1,561 unique values**.

The PhiK correlation analysis generated a warning because of this high cardinality.

Since `flight` behaves more like a **flight identifier/code** rather than a meaningful numerical feature, it was excluded from the model.

This also prevents unnecessary dimensionality and a large number of additional encoded features.

---

## 3.  Feature Encoding

Categorical variables were converted into numerical form using **One-Hot Encoding**.

For example:

```text
airline

Air India
GO FIRST
Indigo
SpiceJet
Vistara
```

was converted into features such as:

```text
airline_Air_India
airline_GO_FIRST
airline_Indigo
airline_SpiceJet
airline_Vistara
```

One-Hot Encoding was applied to:

* `airline`
* `source_city`
* `departure_time`
* `stops`
* `arrival_time`
* `destination_city`
* `class`

### Final Encoded Dataset

```text
Rows     : 300,153
Columns  : 31
Features : 30
Target   : 1
```

### Final Feature Types

| Feature Type                  | Data Type |
| ----------------------------- | --------- |
| `duration`                    | float     |
| `days_left`                   | integer   |
| `price`                       | integer   |
| Encoded categorical variables | boolean   |

There were **no missing values** in the final encoded dataset.

---

## 4.  Features and Target

The target variable was separated from the input features.

```python
y = df_encoded["price"]

X = df_encoded.drop("price", axis=1)
```

Therefore:

```text
Input Features (X) : 30
Target (y)         : Flight Price
```

---

## 5.  Train-Test Split

The dataset was divided into training and testing sets using `train_test_split`.

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

### Split Result

| Dataset  |    Rows | Features |
| -------- | ------: | -------: |
| Training | 240,122 |       30 |
| Testing  |  60,031 |       30 |

Approximately:

* **80%** of the data was used for training
* **20%** of the data was used for testing

---

## 6.  Linear Regression Model

A Linear Regression model was trained using the training dataset.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X_train, y_train)
```

Predictions were generated using:

```python
y_pred = model.predict(X_test)
```

---

## 7.  Model Evaluation

The model was evaluated using four commonly used regression metrics:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R² Score:", r2)
```

### Results

| Metric   |        Result |
| -------- | ------------: |
| MAE      |      4,553.29 |
| MSE      | 45,720,769.76 |
| RMSE     |      6,761.71 |
| R² Score |        0.9113 |

### Interpretation

The model achieved an **R² score of 0.9113**, meaning that the Linear Regression model explains approximately **91.13% of the variation in flight prices** in the test dataset.

The **MAE of approximately ₹4,553** means that, on average, the model's predictions differ from the actual prices by around ₹4,553.

The RMSE is higher than the MAE because RMSE gives greater importance to larger prediction errors.

---

## 8.  Actual vs Predicted Price

An Actual vs Predicted scatter plot was created to visualize the model's predictions.

```python
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.3)

plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted Flight Prices")

plt.show()
```

### Interpretation

In an ideal regression model, the points would lie close to the diagonal line:

```text
Predicted Price = Actual Price
```

The plot shows that the model captures the general relationship between actual and predicted prices.

However, noticeable deviations are present, particularly for some **higher-priced flights**, where the model tends to underestimate the actual price.

---

## 9.  Residual Analysis

Residuals were calculated as:

```python
residuals = y_test - y_pred
```

A residual plot was created using:

```python
plt.figure(figsize=(8, 5))
plt.scatter(y_pred, residuals, alpha=0.3)
plt.axhline(y=0, linestyle='--')

plt.xlabel("Predicted Price")
plt.ylabel("Residuals")
plt.title("Residual Plot")

plt.show()
```

### Residual Interpretation

| Residual | Meaning                         |
| -------- | ------------------------------- |
| `0`      | Prediction matches actual value |
| Positive | Model underpredicted            |
| Negative | Model overpredicted             |

The residual plot shows a **clear pattern and increasing spread at higher predicted prices**.

This indicates that the errors are not completely random and that Linear Regression does not capture all the underlying relationships in flight pricing.

---

## 10.  Final Conclusion

The Linear Regression model provides a strong baseline for flight price prediction.

With an **R² score of 0.9113**, the model explains a large proportion of the variation in flight prices.

However, the Actual vs Predicted plot and residual analysis indicate that:

* The model struggles with some high-priced flights.
* Prediction errors increase at higher price levels.
* Residuals are not completely random.
* Flight pricing contains nonlinear patterns that Linear Regression cannot fully capture.

---

##  Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **Scikit-learn**
* **PhiK**

---

##  Project Workflow

```text
Raw Dataset
     ↓
Data Understanding
     ↓
Data Cleaning & Quality Checks
     ↓
Exploratory Data Analysis (EDA)
     ↓
Remove / Exclude High-Cardinality Flight Identifier
     ↓
One-Hot Encoding
     ↓
Feature & Target Selection
     ↓
Train-Test Split
     ↓
Linear Regression
     ↓
Predictions
     ↓
Model Evaluation
     ↓
Actual vs Predicted Plot
     ↓
Residual Analysis
     ↓
Final Conclusion
```

---

##  Key Results

```text
Dataset Size       : 300,153 rows
Input Features     : 30
Training Data      : 240,122 rows
Testing Data       : 60,031 rows
MAE                : ₹4,553.29
RMSE               : ₹6,761.71
R² Score           : 0.9113
```

**Overall:** Linear Regression achieved a strong baseline performance with an **R² of 91.13%**, while residual analysis indicates that more advanced nonlinear models may improve prediction accuracy, especially for higher-priced flights.
