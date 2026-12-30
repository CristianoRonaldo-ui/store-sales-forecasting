from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAW_DIR = Path("data/raw")
FIGURES_DIR = Path("figures")
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

train = pd.read_csv(RAW_DIR / "train.csv", parse_dates=["date"])
daily_sales = train.groupby("date")["sales"].sum()

weekday_sales = daily_sales.groupby(daily_sales.index.day_of_week).mean()
month_sales = daily_sales.groupby(daily_sales.index.month).mean()

fig, (ax_week, ax_month) = plt.subplots(1, 2, figsize=(12, 5))

ax_week.bar(DAY_NAMES, weekday_sales)
ax_week.set_title("Average daily sales by weekday")
ax_week.set_ylabel("Sales")

ax_month.bar(month_sales.index, month_sales)
ax_month.set_title("Average daily sales by month")
ax_month.set_xlabel("Month")
ax_month.set_xticks(month_sales.index)

fig.savefig(FIGURES_DIR / "seasonality.png", dpi=150)
