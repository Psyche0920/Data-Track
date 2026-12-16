# Kaufland · Fresh Produce Demand Forecasting

I forecast daily fruit and vegetable sales to support inventory planning and store replenishment. I compared a shared model with separate models for each store–product pair.

[LEVEL3 Data Science Track](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science) · [Public Code](#public-code)

**[▶ Watch the 75-second demo](https://raw.githubusercontent.com/Psyche0920/Data-Track/main/Weijia_Han_Demand_Forecasting.mp4)** · [Download MP4](https://github.com/Psyche0920/Data-Track/raw/refs/heads/main/Weijia_Han_Demand_Forecasting.mp4?download=1)

Will a store have enough tomatoes in three days? Follow five weeks of work from raw sales records to a replenishment dashboard. All figures and charts in the demo are fictional.

[![Dashboard concept showing a projected stock shortfall using synthetic data](forecast-preview.jpg)](https://raw.githubusercontent.com/Psyche0920/Data-Track/main/Weijia_Han_Demand_Forecasting.mp4)

## Project Overview

| Week | Focus | Methods |
| --- | --- | --- |
| W1 | Data preparation and exploration | Data validation, interval joins, seasonality and promotion analysis |
| W2 | Product segmentation | K-Means, Ward hierarchical clustering, HDBSCAN and PCA |
| W3 | Aggregated forecasting | Multiple linear regression and histogram-based gradient boosting |
| W4 | Store-level forecasting | Local and global boosted trees, SHAP explanations |
| W5 | Monitoring and retraining | Drift detection, historical backtesting and scheduled refits |

## Forecasting Strategy

| | Aggregated forecasts | Store-level forecasts |
| --- | --- | --- |
| Forecast unit | Product across stores | Store–product pair |
| Horizon | 2 and 7 days ahead | 3 days ahead |
| Inputs | Sales lags, rolling averages, weekly and annual references | Sales history, prices, promotions, holidays and planned opening hours |
| Models | Regression and boosting across product series | Local models per pair and one shared global model |
| Baselines | Last observed sales, seven-day mean, weekly and annual references | Historical averages matched by weekday and promotion status |

## Model Development & Evaluation

| Component | Approach |
| --- | --- |
| Clustering | Implemented K-Means in NumPy and checked it against scikit-learn. Used principal component analysis (PCA) to visualize groups. |
| Cluster validation | Measured separation with silhouette scores and stability across years with the adjusted Rand index. Checked how often HDBSCAN left products unassigned. |
| Time-series analysis | Used the autocorrelation function (ACF) and seasonal decomposition (MSTL) to identify recurring patterns. |
| Feature selection | Screened correlated inputs. Removed and restored features to measure their effect on validation error. |
| Hyperparameter tuning | Compared loss functions, learning rates and tree complexity. |
| Forecast evaluation | Tested models on the same dates at each horizon. Measured error with WMAPE and systematic over- or underforecasting with signed bias. |
| Explainability | Used SHAP to explain how individual features influenced each forecast. |
| Drift monitoring | Used Wasserstein distance to detect shifts in sales and pricing. Checked whether forecast errors also increased. |
| Retraining | Compared fixed models with scheduled refits using rolling, expanding and full-history windows. |

## Technology Stack

| Category | Tools |
| --- | --- |
| Data processing | Python, pandas, NumPy, PyArrow |
| Machine learning | scikit-learn |
| Visualization and dashboards | Matplotlib, Streamlit |
| Explainability | SHAP |
| Experiment tracking | MLflow |

## Public Code

[Parquet profiler](read_parquet.py) · [Dependencies](requirements.txt)

The profiler checks zipped Parquet tables for missing values, duplicate rows and column types.

## Data Confidentiality

**Kaufland data is confidential.** This public case study excludes datasets, original notebooks, dashboards, trained models, predictions and derived reports.
