from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
OUTPUT_PATH = Path("data/processed/scope.csv")
STORES = [44, 45, 47, 3, 49]
FAMILIES = ["GROCERY I", "BEVERAGES", "PRODUCE"]
START_DATE = "2015-07-01"
KEYS = ["date", "store_nbr", "family"]

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])

in_scope = (
    train["store_nbr"].isin(STORES)
    & train["family"].isin(FAMILIES)
    & (train["date"] >= START_DATE)
)
scope = train.loc[in_scope, KEYS + ["sales", "onpromotion"]]
print("Rows before:", len(scope))

all_dates = pd.date_range(START_DATE, scope["date"].max())
full_grid = pd.MultiIndex.from_product([all_dates, STORES, FAMILIES], names=KEYS)
scope = scope.set_index(KEYS).reindex(full_grid, fill_value=0).reset_index()

print("Rows after:", len(scope))
print(scope[scope["date"] == "2016-12-25"].head(3))

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
scope.to_csv(OUTPUT_PATH, index=False)
print("Saved to", OUTPUT_PATH)
