# Project Progress

Goal: forecast daily store sales and compare a simple baseline, linear regression, and tree-based models.

## Milestones

- [x] 1. Setup
- [x] 2. Exploratory data analysis
- [x] 3. Problem framing and baseline
- [ ] 4. Features and linear regression
- [ ] 5. Tree-based models
- [ ] 6. Error analysis
- [ ] 7. Code refactoring and tests
- [ ] 8. Streamlit dashboard
- [ ] 9. README, deployment, and demo video

## Session 1 (2026-12-24)

Done: created the project folder, Git repository, .gitignore, virtual environment (Python 3.12.10), and requirements.txt.

Decisions:
- Added .gitignore before anything else, because Git keeps tracking files that were already committed.
- Kept raw data out of the repository, because it is large and must be downloaded from Kaggle.
- Pinned library versions, so results can be reproduced later.
- Installed only pandas and matplotlib for now; other libraries will be added when a milestone needs them.

Next: download the Kaggle data, set up the folder structure, and look at each table.

## Session 2 (2026-12-27)

Done: downloaded the Kaggle data into data/raw, inspected the train table and all side tables, and confirmed that each train row is one date, one store, and one product family (1684 x 54 x 33 = 3,000,888 rows).

Findings:
- Four dates are missing from train, all on December 25 (stores were most likely closed).
- The test set covers the 16 days right after train ends (from 2017-08-16), so the task is a 16-day forecast.
- Oil prices have 43 missing values and seem to skip weekends.

Decisions:
- Add the missing December 25 dates back before creating lag features, because shifting by rows would otherwise pick the wrong day.
- Forward fill oil prices, because the last known price is the only one available at that time.
- Do not use same-day transactions as a feature, because they are unknown at prediction time (data leakage).

Next: plot total sales over time to see trend and seasonality, then choose a small set of stores and product families.

## Session 3 (2026-12-29)

Done: plotted total sales, weekday and monthly seasonality, ranked families and stores, and chose a small scope for training.

Findings:
- Sales grow over the years, peak in December, and drop close to zero on January 1.
- Sunday is the strongest weekday and Thursday is the weakest.
- PRODUCE is recorded as almost zero for long periods before June 2015, and BEVERAGES jumps at the same times. This looks like a change in how data was recorded, but it is not confirmed.

Decisions:
- Use stores 44, 45, 47, 3, 49 and families GROCERY I, BEVERAGES, PRODUCE, because they sell the most and 15 series train quickly.
- Use data from 2015-07-01 onward, because the earlier on/off periods would teach the model wrong patterns.

Next: start milestone 3: build the scoped dataset, split train/validation by time (last 16 days), choose a metric, and build a seasonal naive baseline (same weekday, last known week).

## Session 4 (2027-01-01)

Done: built the scoped dataset (11,655 rows), split train and validation by time, wrote the RMSLE metric, and scored a seasonal naive baseline.

Result: baseline RMSLE = 0.1707 on validation (2017-07-31 to 2017-08-15, 240 rows). Every later model must beat this on the same rows.

Decisions:
- Filled the missing December 25 rows with zero sales, assuming the stores were closed.
- Split by time instead of randomly, because a random split lets the model see days right next to the ones it predicts.
- Used the last 16 days for validation, because the Kaggle test set also covers 16 days.
- Chose RMSLE, because it measures relative error, so high-volume series do not dominate the score.
- Predicted every validation day from the last week of train only, because later sales are unknown at prediction time.

Next: start milestone 4: build date, promotion, and lag features that are known at prediction time, then train a linear regression. Check whether promotions and paydays explain the low predictions on August 1-2.

## Session 5 (2027-01-02)

Done: built calendar, payday, lag, and rolling mean features, moved RMSLE into a shared module, and trained a linear regression.

Results on the same 240 validation rows (RMSLE):
- Seasonal naive baseline: 0.1707
- Linear regression, 4 numeric features: 0.1418
- Added one-hot weekday: 0.1468
- Switched sales to log scale: 0.1492
- Removed closed days from train: 0.1338 (best)

Decisions:
- Used lag 21, because lags under 16 days need sales that are unknown at prediction time, and 21 keeps the same weekday.
- Shifted the rolling mean by 16 days, for the same reason.
- Predicted log sales, because weekday effects are closer to percentages than fixed amounts, and RMSLE is measured on logs.
- Removed December 25, January 1, and the rows whose lag falls on them from train only. Validation was not changed.

Caution: four versions were compared on one 16-day window, so 0.1338 may be slightly optimistic.

Next: set up MLflow to log these runs, add holiday features, and check the model on more than one validation window.
