from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

from metrics import rmsle

DATA_PATH = Path("data/processed/features.csv")
VALID_DAYS = 16
NUMERIC_FEATURES = ["onpromotion", "days_since_payday", "lag_21", "rolling_mean_28"]
LOG_FEATURES = ["lag_21", "rolling_mean_28"]
MIN_SALES = 100

data = pd.read_csv(DATA_PATH, parse_dates=["date"])
data[LOG_FEATURES] = np.log1p(data[LOG_FEATURES])
data = pd.get_dummies(data, columns=["weekday"], drop_first=True, dtype=int)
weekday_features = [name for name in data.columns if name.startswith("weekday_")]
features = NUMERIC_FEATURES + weekday_features

valid_start = data["date"].max() - pd.Timedelta(days=VALID_DAYS - 1)
train = data[data["date"] < valid_start]
valid = data[data["date"] >= valid_start]
normal_days = (train["sales"] >= MIN_SALES) & (train["lag_21"] >= np.log1p(MIN_SALES))
train = train[normal_days]
print("Train rows:", len(train), "| Valid rows:", len(valid))

model = LinearRegression()
model.fit(train[features], np.log1p(train["sales"]))

predictions = np.expm1(model.predict(valid[features])).clip(min=0)

for name, weight in zip(features, model.coef_):
    print(f"{name}: {weight:.3f}")
print(f"intercept: {model.intercept_:.3f}")
print("Linear regression RMSLE:", round(rmsle(valid["sales"], predictions), 4))
