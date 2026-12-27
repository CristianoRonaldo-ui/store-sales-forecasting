from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])

print("Shape:", train.shape)
print(train.head())
print(train.dtypes)
print("Date range:", train["date"].min(), "to", train["date"].max())

n_dates = train["date"].nunique()
n_stores = train["store_nbr"].nunique()
n_families = train["family"].nunique()

print("Dates:", n_dates, "| Stores:", n_stores, "| Families:", n_families)
print("Expected rows:", n_dates * n_stores * n_families)
print("Actual rows:", len(train))

calendar_days = (train["date"].max() - train["date"].min()).days + 1
print("Calendar days in range:", calendar_days)

all_dates = pd.date_range(train["date"].min(), train["date"].max())
missing_dates = all_dates.difference(train["date"].unique())
print("Missing dates:", missing_dates)
