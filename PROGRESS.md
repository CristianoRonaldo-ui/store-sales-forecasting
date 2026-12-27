# Project Progress

Goal: forecast daily store sales and compare a simple baseline, linear regression, and tree-based models.

## Milestones

- [x] 1. Setup
- [ ] 2. Exploratory data analysis
- [ ] 3. Problem framing and baseline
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
