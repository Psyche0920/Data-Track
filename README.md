# Kaufland · Fresh Produce Demand Forecasting

**Weijia Han** · [LEVEL3 Data Science Track](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science) · Five-week project

Should every store use the same forecasting model? I compared a shared model with separate models for each store and product. I also built a Streamlit dashboard to review forecasts against actual sales.

**Video case study · 1 min 45 sec · English**

https://github.com/user-attachments/assets/2a23ac01-f548-490f-b39b-6bc98154a79e

[Download the 1080p video](https://raw.githubusercontent.com/Psyche0920/Data-Track/main/media/Weijia_Han_Forecasting_Case_Study_EN.mp4) · [Forecasting strategy](#forecasting-strategy) · [Public code](#public-code)

**Kaufland data is confidential and is excluded from this repository.** The video uses independently generated synthetic data. All charts, forecasts and metrics illustrate the methods. The dashboard is a reconstruction.

## Five weeks of work

| Week | Question | What I built or tested |
| --- | --- | --- |
| 1 · Data preparation | What was known on each forecast date? | Matched sales to active prices, promotions and opening hours. Checked duplicates, missing records and units. |
| 2 · Segmentation | Which products peak in the same season? | Implemented K-Means in NumPy and verified it against scikit-learn. Compared Ward clustering and HDBSCAN. |
| 3 · Product forecasts | Can a model beat a seasonal baseline? | Backtested linear regression and histogram-based gradient boosting on the same dates. |
| 4 · Store forecasts | When does a shared model help? | Compared local and global models by store. Removed inputs one at a time and used SHAP to explain individual forecasts. |
| 5 · Monitoring | When is retraining worth the cost? | Tracked changes in sales and error. Compared retraining schedules and built a dashboard for forecast review. |

## Forecasting strategy

| | Product planning | Store replenishment |
| --- | --- | --- |
| Forecast unit | Daily sales of one product across stores | Daily sales of one product at one store |
| Horizon | 2 and 7 days ahead | 3 days ahead |
| Baselines | Last sale, seven-day mean, weekly and annual references | Historical averages matched by weekday and promotion status |
| Inputs | Sales lags, rolling averages and seasonal references | Sales history, prices, promotions, holidays and planned opening hours |
| Models | Multiple linear regression and gradient boosting | Separate boosted trees per store–product pair and one shared model |

## How I evaluated the models

| Check | Method |
| --- | --- |
| Cluster quality | Visualized groups with principal component analysis (PCA). Measured separation with silhouette scores and stability across years with the adjusted Rand index. Checked how often HDBSCAN left products unassigned. |
| Seasonality | Used the autocorrelation function (ACF) and seasonal decomposition (MSTL) to identify recurring patterns. |
| Feature selection | Screened correlated inputs. Removed and restored features to measure their effect on validation error. |
| Forecast quality | Trained on earlier dates and tested on later ones. Measured error size with weighted mean absolute percentage error (WMAPE) and direction with signed bias. |
| Drift and retraining | Used Wasserstein distance to detect changes in sales and prices. Compared a fixed model with scheduled refits using rolling, expanding and full-history windows. |

### What the simulation shows

At **0:45**, the shared model has lower overall WMAPE but wins in only three of six simulated stores. At **1:30**, the dashboard shows why store-level review matters. Store B's local model has lower test error than the shared model (8.28% vs. 8.89%).

## Tools

| Task | Tools |
| --- | --- |
| Data preparation | Python, pandas, NumPy, PyArrow |
| Modeling and explanation | scikit-learn, SHAP |
| Visualization and experiment tracking | Matplotlib, Streamlit, MLflow |

## Public code

The [Parquet profiler](read_parquet.py) checks zipped Parquet tables for missing values, duplicate rows and column types. The [dependencies](requirements.txt) cover this utility only.

The original notebooks, training data, model artifacts, predictions, dashboards and derived reports remain private.
