# Kaufland Data Track · Fresh Produce Demand Forecasting

How much fresh produce should a retailer plan for across its network, and how much will an individual store need? In the LEVEL3 Data Science Track, I explored both questions by comparing product-level forecasts with local and shared models for individual store–product pairs.

**Kaufland data is confidential and is excluded from this repository.** This case study documents the methods I used in the project. The code available here is the standalone Parquet profiling utility.

## 1. Data preparation and exploratory analysis

I checked product identifiers and join keys before combining sales with product and store attributes, opening schedules, price intervals, product availability and promotions. I checked for overlapping offers, distinguished missing observations from recorded zero sales, and kept quantities sold by weight separate from quantities sold by piece.

I explored weekday patterns, seasonal peaks and sales around holiday closures. To examine promotions, I compared stores selling the same product on the same day. This controls for the product and date while leaving other store differences as possible explanations for a sales gap.

## 2. Product seasonality and clustering

I built monthly seasonality profiles and looked for peaks across consecutive three-month windows, including windows that cross the calendar year. I repeated the analysis after excluding sales with matched promotions to see how sensitive the seasonal profiles were to promotional activity.

Before clustering, I screened features for missing values, constants, duplicates and redundancy using Pearson and Spearman correlations. I compared raw features with standardized Z-scores separately for each sales unit.

| Method | What I checked |
| --- | --- |
| K-Means | How a change in the number of centroids affected cluster separation. I also implemented Lloyd's algorithm in NumPy and compared it with scikit-learn using identical initial centers. |
| Ward hierarchical clustering | How groups formed when each merge minimized the increase in within-cluster variance. I compared the resulting partitions with K-Means. |
| HDBSCAN | How changing `min_samples` affected the number of products labeled as noise. This made the coverage trade-off explicit when some products had no clear group. |

I used silhouette scores to assess separation and principal component analysis (PCA) to visualize the groups. For K-Means and Ward, I left out one year at a time, rebuilt the seasonal features, refitted the scaler and compared assignments on common products using the adjusted Rand index (ARI). This tested stability with the feature list held fixed.

## 3. Aggregated demand forecasting

I forecast product sales two and seven days ahead (T+2 and T+7), where T is the close of the forecast day. I compared four reference forecasts: the last observed value, a seven-day mean, the same weekday one week earlier and the corresponding date a year earlier.

I trained a pooled **multiple linear regression** model and a **histogram-based gradient boosting (HGB)** model across product series and horizons. Both used the same groups of sales-history features.

| Feature group | Forecast information |
| --- | --- |
| Recent demand | Last observed sales and short- to medium-term rolling means |
| Weekly patterns | Prior-week sales and the mean and median of recent matching weekdays |
| Annual patterns | Prior-year sales and a moving average around the prior-year reference date |

For regression, I fitted median imputation and standardization on the training data. HGB handled missing values through its tree splits. I compared loss functions, learning rates, tree complexity and regularization on validation data, then scored the models on matching dates.

## 4. Local and global store forecasts

For T+3 forecasts, I compared local models trained for individual store–product pairs with a global model trained across multiple series. The local baselines included historical averages matched by promotion status and weekday, with fallback rules for sparse history.

I used autocorrelation and multiple seasonal-trend decomposition (MSTL) to examine temporal patterns in the training period. I tested groups of features, removed candidates and added selected features back to check their contribution. The inputs covered same-weekday sales, calendar and holiday effects, prior-year references, prices, promotions, planned opening hours and interactions with recent sales.

I compared fixed models with weekly refits and evaluated local and global forecasts on common dates. I used **SHAP** to decompose individual predictions into a reference value and feature contributions, including how promotion and sales-history features affected the model's forecast.

## 5. Monitoring and retraining

I used Streamlit to inspect forecasts and replay historical monitoring scenarios. I compared recent sales, pricing, promotion and opening patterns with weekday-aligned seasonal references using **Wasserstein distance**. Short and long windows helped distinguish recent changes from persistent shifts. I checked forecast errors separately to assess whether a change in inputs affected predictive performance.

I backtested fixed models and scheduled refits using rolling, expanding and full-history training windows. I tracked experiments in MLflow and compared forecast error, bias, training frequency and fitting time when evaluating retraining schedules.

## How I evaluated forecasts

I restricted sales-history features to information available at the forecast origin and used chronological validation and test periods. I compared models on the same target dates within each horizon.

- **WMAPE** divides the sum of absolute forecast errors by total actual sales. It measures the magnitude of error relative to sales volume.
- **Signed bias** uses the track's definition, the difference between total forecast and total actual sales divided by their sum. Positive values indicate overforecasting and negative values indicate underforecasting.

A forecast can have near-zero bias when large positive and negative errors cancel. Reading both metrics together helps distinguish a recurring replenishment imbalance from large day-to-day misses.

## Tools and project context

I used Python, pandas, NumPy and PyArrow for data preparation, scikit-learn for clustering and forecasting, Matplotlib for exploration, SHAP for model interpretation, MLflow for experiment tracking and Streamlit for interactive analysis.

[LEVEL3 Data Science Track and weekly assignments](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science)

## Repository contents

| File | Purpose |
| --- | --- |
| `read_parquet.py` | Read each Parquet file inside a ZIP archive and write a JSON profile with row counts, column types, missing values, distinct counts and duplicate rows. |
| `requirements.txt` | Install the profiler dependencies, pandas and PyArrow. |
| `.gitignore` | Allow only reviewed release files and ignore local data and output directories. |
| `LICENSE` | MIT license for the repository code. |

## Data protection

The public release excludes source records, derived tables, fitted models, predictions, notebook outputs, charts and internal paths. The original analysis notebooks and dashboards remain local. Reports generated by the profiler can contain sensitive metadata and should be kept local.
