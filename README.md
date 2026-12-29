# 🏠 Housing Price Prediction

[![Validate notebook](https://github.com/DavidAshraf2332/Housing-Price-Prediction/actions/workflows/validate-notebook.yml/badge.svg)](https://github.com/DavidAshraf2332/Housing-Price-Prediction/actions/workflows/validate-notebook.yml)

Regression models that predict house prices from 12 property features, with leakage-free preprocessing and cross-validated model selection.

**Notebook:** [notebooks/housing_price_prediction.ipynb](notebooks/housing_price_prediction.ipynb)

## Business problem
Sellers, buyers and agents need a consistent starting estimate of what a property is worth, and want to know which characteristics go with higher prices. This project explores how far basic property attributes can take that estimate. It is a learning and portfolio project, not a valuation tool.

## Objectives
- Explore how property features relate to price.
- Build a reproducible scikit-learn pipeline.
- Compare Linear Regression (baseline) with tree-based models.
- Report performance and limitations honestly.

## Dataset
`data/Housing.csv`: **545 rows × 13 columns**. Its source, currency, area unit and collection date are not documented.

| Feature | Type | Meaning |
|---|---|---|
| `price` | numeric | House price (target), 1.75M to 13.3M, median 4.34M |
| `area` | numeric | Property area, 1,650 to 16,200 |
| `bedrooms` | numeric | Number of bedrooms (1–6) |
| `bathrooms` | numeric | Number of bathrooms (1–4) |
| `stories` | numeric | Number of stories (1–4) |
| `parking` | numeric | Parking spaces (0–3) |
| `mainroad` | yes/no | Main road access |
| `guestroom` | yes/no | Has a guest room |
| `basement` | yes/no | Has a basement |
| `hotwaterheating` | yes/no | Has hot water heating |
| `airconditioning` | yes/no | Has air conditioning |
| `prefarea` | yes/no | In a preferred area |
| `furnishingstatus` | category | furnished, semi-furnished, unfurnished |

## Data cleaning
- No missing values and no exact duplicate rows. Six rows share all features with an earlier row but have a different price; they are kept.
- Positive values and allowed categories are asserted in the notebook.
- Outliers are flagged (price 15, area 12) but **not deleted**. Filtering training rows alone did not improve Linear Regression (CV RMSE 1,034,111 vs 1,021,454).

## Exploratory data analysis
- Price is right-skewed (skew 1.21).
- Area (r = 0.54) and bathrooms (r = 0.52) have the strongest correlation with price.
- Unfurnished houses have the lowest median price.

![Price distribution](images/price_distribution.png)
![Correlation heatmap](images/correlation_heatmap.png)

## Machine learning workflow
1. 70/30 train/test split, `random_state=42` (381 / 164 rows).
2. `ColumnTransformer` inside a `Pipeline`: `MinMaxScaler` for numbers, `OneHotEncoder(drop="first")` for categories, fitted on training data only.
3. Nested cross-validation on the training set: 5-fold inner grid search, 5-fold × 2 outer scoring.
4. Select by CV RMSE, then report test performance.

**Models:** Dummy (mean), Linear Regression, Decision Tree, Random Forest, Gradient Boosting.
**Metrics:** R², MAE, MSE, RMSE.

## Results
MAE and RMSE are in price units; MSE is in squared price units (×10¹²).

| Model | CV R² | CV MAE | CV MSE | CV RMSE | Test R² | Test MAE | Test MSE | Test RMSE |
|---|---|---|---|---|---|---|---|---|
| **Linear Regression** | **0.664** | **751,890** | **1.052** | **1,021,454** | **0.646** | **920,393** | **1.523** | **1,234,107** |
| Random Forest | 0.633 | 766,510 | 1.148 | 1,065,967 | 0.610 | 946,459 | 1.680 | 1,296,314 |
| Gradient Boosting | 0.626 | 778,569 | 1.176 | 1,077,790 | 0.599 | 968,854 | 1.726 | 1,313,753 |
| Decision Tree | 0.478 | 933,139 | 1.635 | 1,271,209 | 0.428 | 1,186,486 | 2.464 | 1,569,783 |
| Dummy (mean) | -0.016 | 1,367,347 | 3.158 | 1,773,691 | -0.000 | 1,617,712 | 4.307 | 2,075,234 |

![Model comparison](images/model_comparison.png)

## Selected model: Linear Regression
It has the lowest CV RMSE and also ranks first on the test set. It beats Random Forest in 7 of 10 folds and Gradient Boosting in 8 of 10. The margin is modest (smaller than the fold-to-fold variation). A likely explanation is that the effects are largely additive and the dataset is too small for flexible models to gain from extra complexity.

![Actual vs predicted](images/actual_vs_predicted.png)
![Feature importance](images/feature_importance.png)

The most influential features are area, bathrooms, stories and air conditioning.

## Changes from the original notebook
The original is kept unchanged in [`notebooks/original/`](notebooks/original/).

| Original | Now | Reason |
|---|---|---|
| Price and area outliers removed before the split | All rows kept | Test data influenced which rows were removed |
| `get_dummies` and manual scaling | `ColumnTransformer` + `Pipeline` | Same encoding and scaler, safe inside cross-validation |
| One model, one split | Five models, nested CV | Fairer comparison |
| `distplot` (deprecated) | `histplot` and `countplot` | Current API, suited to counts |
| Two bar plots of room counts by category | Price-focused charts with interpretations | More relevant to the goal |

**Why is R² lower than before?** The original workflow gives R² 0.7101 (reproduced in the notebook), measured on a test set with extreme houses removed. The new 0.646 is on an unfiltered test set, so the two are not comparable.

## Repository structure
```
Housing-Price-Prediction/
├── .github/workflows/validate-notebook.yml
├── data/Housing.csv
├── images/
├── notebooks/
│   ├── housing_price_prediction.ipynb
│   └── original/Housing_LinearRegression_original.ipynb
├── scripts/check_notebook.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and usage
Requires Python 3.11 or newer.
```bash
git clone https://github.com/DavidAshraf2332/Housing-Price-Prediction.git
cd Housing-Price-Prediction
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/housing_price_prediction.ipynb
```
Then choose **Run → Run All Cells**.

## Technologies
Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Jupyter, GitHub Actions.

## Limitations
- Small dataset (545 rows) with undocumented origin.
- No detailed location, property age or condition.
- Median absolute percentage error on the test set is 14.6%; only 61% of predictions fall within 20%.
- Expensive houses tend to be under-predicted.
- Not validated for real-world use.

## Future improvements
- Log-transformed target and interaction terms, judged by cross-validation.
- More data and richer location features.
- Prediction intervals and validation on newer data.

## Contact
**David Ashraf**
- Email: davidashraf2332@gmail.com
- LinkedIn: https://www.linkedin.com/in/david-ashraf-368132252
