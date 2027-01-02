from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression

from metrics import rmsle

DATA_PATH = Path("data/processed/features.csv")
VALID_DAYS = 16
FEATURES = ["onpromotion", "days_since_payday", "lag_21", "rolling_mean_28"]

data = pd.read_csv(DATA_PATH, parse_dates=["date"])

valid_start = data["date"].max() - pd.Timedelta(days=VALID_DAYS - 1)
train = data[data["date"] < valid_start]
valid = data[data["date"] >= valid_start]
print("Train rows:", len(train), "| Valid rows:", len(valid))

model = LinearRegression()
model.fit(train[FEATURES], train["sales"])

predictions = model.predict(valid[FEATURES]).clip(min=0)

for name, weight in zip(FEATURES, model.coef_):
    print(f"{name}: {weight:.3f}")
print(f"intercept: {model.intercept_:.3f}")
print("Linear regression RMSLE:", round(rmsle(valid["sales"], predictions), 4))
