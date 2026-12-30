from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAW_DIR = Path("data/raw")
FIGURES_DIR = Path("figures")
STORES = [44, 45, 47, 3, 49]
FAMILIES = ["GROCERY I", "BEVERAGES", "PRODUCE"]

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])

in_scope = train["store_nbr"].isin(STORES) & train["family"].isin(FAMILIES)
scope = train[in_scope]
print("Rows in scope:", len(scope))

daily = scope.pivot_table(
    index="date", columns="family", values="sales", aggfunc="sum"
)

fig, axes = plt.subplots(3, 1, figsize=(12, 9), sharex=True)
for ax, family in zip(axes, FAMILIES):
    ax.plot(daily[family].rolling(7).mean())
    ax.set_title(family)
    ax.set_ylabel("Sales")

fig.savefig(FIGURES_DIR / "scope_sales.png", dpi=150)
