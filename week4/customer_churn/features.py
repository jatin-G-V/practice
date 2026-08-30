import pandas as pd
import numpy as np


def create_features(df, monthly_charge_median):
    data = df.copy()

    # Convert TotalCharges to numeric
    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"].astype(str).str.strip(),
        errors="coerce"
    )

    # Treat missing TotalCharges as 0
    data["TotalCharges"] = data["TotalCharges"].fillna(0)

    # 1. Tenure group
    data["TenureGroup"] = pd.cut(
        data["tenure"],
        bins=[-1, 12, 24, 48, np.inf],
        labels=["0-12", "13-24", "25-48", "49+"]
    )

    # 2. Total additional services
    service_cols = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    data["TotalServices"] = (
        data[service_cols]
        .eq("Yes")
        .sum(axis=1)
    )

    # 3. Average monthly spend
    data["AvgMonthlySpend"] = (
        data["TotalCharges"] /
        data["tenure"].replace(0, np.nan)
    )

    # 4. High monthly charge indicator
    data["IsHighMonthlyCharge"] = (
        data["MonthlyCharges"] > monthly_charge_median
    ).astype(int)

    # 5. Support indicator
    data["HasSupport"] = (
        (data["OnlineSecurity"] == "Yes") |
        (data["TechSupport"] == "Yes")
    ).astype(int)

    return data