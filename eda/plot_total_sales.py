from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAW_DIR = Path("data/raw")
FIGURES_DIR = Path("figures")

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])

daily_sales = train.groupby("date")["sales"].sum()
weekly_average = daily_sales.rolling(7).mean()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(daily_sales, alpha=0.3, label="Daily sales")
ax.plot(weekly_average, label="7-day rolling average")
ax.set_title("Total sales across all stores")
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
ax.legend()

fig.savefig(FIGURES_DIR / "total_sales.png", dpi=150)
