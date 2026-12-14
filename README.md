# Kaufland · Fresh Produce Demand Forecasting

Can one model forecast daily fruit and vegetable sales as accurately as a separate model for each store and product? I tested both approaches for retail replenishment as part of the [LEVEL3 Data Science Track](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science).

## Forecast design

| Decision | Horizon | Models and inputs |
| --- | --- | --- |
| Plan demand across stores | 2 and 7 days ahead | Compared multiple linear regression and histogram-based gradient boosting against four baselines using recent, weekly and annual sales history. |
| Replenish individual stores | 3 days ahead | Compared local and global boosting models using sales history, prices, promotions, holidays and opening hours. Used SHAP to explain individual forecasts. |

## How I tested the models

- **Product segmentation.** Compared K-Means, Ward clustering and HDBSCAN on seasonal sales profiles. Checked cluster stability across years and how often HDBSCAN left products unassigned.
- **Backtesting.** Scored models on identical dates using WMAPE for error magnitude and signed bias for systematic over- or underforecasting.
- **Drift.** Used Wasserstein distance to flag shifts in sales and pricing. Compared retraining schedules in MLflow and reviewed forecasts in Streamlit.

## Public code

[Parquet profiler](read_parquet.py) · [Dependencies](requirements.txt)

The profiler checks zipped Parquet tables for missing values, duplicate rows and column types. Kaufland data is confidential. This repository excludes the original notebooks, trained models and all data-derived outputs.
