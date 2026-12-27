from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
TABLE_NAMES = ["stores", "oil", "holidays_events", "transactions", "test"]

for name in TABLE_NAMES:
    table = pd.read_csv(RAW_DIR / f"{name}.csv")
    print(f"\n=== {name} ===")
    print("Shape:", table.shape)
    print(table.head(3))
    print("Missing values:", table.isna().sum().sum())
