from pathlib import Path

import numpy as np
import pandas as pd

DATA_PATH = Path("data/processed/scope.csv")
VALID_DAYS = 16
MATCH_KEYS = ["store_nbr", "family", "weekday"]


def rmsle(actual, predicted):
    """Return the root mean squared logarithmic error."""
    log_error = np.log1p(predicted) - np.log1p(actual)
    return np.sqrt(np.mean(log_error**2))


data = pd.read_csv(DATA_PATH, parse_dates=["date"])
data["weekday"] = data["date"].dt.day_of_week

valid_start = data["date"].max() - pd.Timedelta(days=VALID_DAYS - 1)
train = data[data["date"] < valid_start]
valid = data[data["date"] >= valid_start]

for name, part in [("Train", train), ("Valid", valid)]:
    print(name, part["date"].min().date(), "to", part["date"].max().date(), len(part))

last_week = train[train["date"] >= valid_start - pd.Timedelta(days=7)]
last_week = last_week[MATCH_KEYS + ["sales"]].rename(columns={"sales": "prediction"})
valid = valid.merge(last_week, on=MATCH_KEYS, how="left")

print(valid[(valid["store_nbr"] == 44) & (valid["family"] == "GROCERY I")].head(8))
print("Rows:", len(valid), "| Missing predictions:", valid["prediction"].isna().sum())
print("Baseline RMSLE:", round(rmsle(valid["sales"], valid["prediction"]), 4))
