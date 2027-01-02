from pathlib import Path

import pandas as pd

INPUT_PATH = Path("data/processed/scope.csv")
OUTPUT_PATH = Path("data/processed/features.csv")
SERIES_KEYS = ["store_nbr", "family"]
LAG_DAYS = 21
HORIZON = 16
WINDOW = 28

data = pd.read_csv(INPUT_PATH, parse_dates=["date"])
data = data.sort_values(SERIES_KEYS + ["date"])

day = data["date"].dt.day
data["weekday"] = data["date"].dt.day_of_week
data["days_since_payday"] = day.where(day < 15, day - 15)
data.loc[data["date"].dt.is_month_end, "days_since_payday"] = 0

data["lag_21"] = data.groupby(SERIES_KEYS)["sales"].shift(LAG_DAYS)

data["rolling_mean_28"] = data.groupby(SERIES_KEYS)["sales"].transform(
    lambda sales: sales.shift(HORIZON).rolling(WINDOW).mean()
)

one_series = data[(data["store_nbr"] == 44) & (data["family"] == "GROCERY I")]
print("Feature value:", one_series["rolling_mean_28"].iloc[-1])
print("Manual check: ", one_series["sales"].iloc[-44:-16].mean())

data = data.dropna()
data.to_csv(OUTPUT_PATH, index=False)
print("Rows saved:", len(data), "| Columns:", list(data.columns))
