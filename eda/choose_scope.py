from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])
train["is_zero"] = train["sales"] == 0

for column in ["family", "store_nbr"]:
    stats = train.groupby(column).agg(
        total_sales=("sales", "sum"),
        zero_share=("is_zero", "mean"),
    )
    stats["sales_share"] = stats["total_sales"] / stats["total_sales"].sum()
    top = stats.sort_values("sales_share", ascending=False).head(10)

    print(f"\n=== Top 10 by {column} ===")
    print(top[["sales_share", "zero_share"]].round(3))
