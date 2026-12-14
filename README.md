# Kaufland · Fresh Produce Demand Forecasting

I forecast daily fruit and vegetable sales across the retail network and at individual stores to support replenishment decisions. For store-level forecasts, I tested whether one shared model could replace a separate model for each store–product pair.

[LEVEL3 Data Science Track](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science) · [Public code](#public-code)

## Project overview

| Stage | What I did |
| --- | --- |
| Data preparation & exploration | Matched sales to price and promotion intervals, checked overlapping offers and distinguished missing days from zero sales. Compared promotions across stores selling the same product on the same day. |
| Product segmentation | Compared K-Means, Ward hierarchical clustering and HDBSCAN on seasonal sales profiles. Implemented K-Means from scratch in NumPy and checked it against scikit-learn. |
| Product forecasts · 2 and 7 days ahead | Benchmarked multiple linear regression and histogram-based gradient boosting against four baselines. Used lagged sales, rolling averages and weekly and annual references. |
| Store forecasts · 3 days ahead | Compared local and global boosting models using sales history, prices, promotions, holidays and planned opening hours. Used SHAP to explain individual forecasts. |
| Monitoring & retraining | Replayed historical forecasts in Streamlit, monitored distribution shifts with Wasserstein distance and tracked retraining experiments in MLflow. |

## Model selection and validation

**Cluster stability.** I used PCA to visualize product groups and silhouette scores to assess separation. For K-Means and Ward, I left out one year at a time, rebuilt features and compared assignments using the adjusted Rand index. For HDBSCAN, I checked how often products remained unassigned as I varied `min_samples`.

**Feature selection.** I used the autocorrelation function (ACF) and seasonal decomposition (MSTL) to identify recurring patterns in training data. I added feature groups, removed individual inputs and tested whether restoring them improved validation accuracy. I also tuned the boosting loss, learning rate and tree complexity.

**Forecast accuracy.** I compared models on the same dates at each horizon, using only sales history available when issuing each forecast. I used weighted mean absolute percentage error (WMAPE) to measure error relative to sales volume and signed bias to detect systematic overforecasting or underforecasting.

**Retraining.** I compared fixed models with scheduled refits on rolling, expanding and full-history windows. I checked whether drift alerts coincided with higher forecast errors and weighed accuracy against fitting time.

## Public code

[read_parquet.py](read_parquet.py) profiles zipped Parquet tables for missing values, duplicate rows and column types. [requirements.txt](requirements.txt) lists its dependencies.

**Kaufland data is confidential.** The original notebooks, dashboards, trained models, predictions and data-derived reports are excluded from this public case study.
