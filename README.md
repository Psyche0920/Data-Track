# Kaufland Data Track · Fresh Produce Demand Forecasting

A portfolio project from the LEVEL3 Data Science Track. It explores how a retailer can forecast demand for fresh produce at different lead times to support replenishment and product availability. The workflow starts with sales data quality and ends with a plan for monitoring forecast performance over time.

**The Kaufland data is confidential and is therefore not included in this repository.**

## Business problem

Replenishment decisions depend on both **where** demand is forecast and **how far ahead** the forecast is needed. An aggregated product forecast can support distribution planning, while a store–product forecast can support more granular replenishment decisions. The lead time determines the prediction target and which information is available when the forecast is made. Here, `T+n` means forecasting demand `n` days after the forecast date.

## Project workflow

The five stages below describe the track curriculum and its intended deliverables. This portfolio repository includes the Parquet profiler and a reproducible synthetic walkthrough. The forecasting models, dashboards and monitoring pipeline are described at the methodology level.

| Week | Focus | Approach |
| --- | --- | --- |
| 1 | Data quality and exploratory analysis | Inspect schemas, missing values, duplicates and join keys before combining tables. Check join cardinality and examine weekday patterns, seasonality and sales around promotions or holidays. |
| 2 | Product and store segmentation | Build features at two aggregation levels, examine correlations and scale the features. Use K-Means as a baseline, compare it with another clustering method and interpret cluster profiles for business users. |
| 3 | Aggregated demand forecasting | Forecast individual products at T+2 and T+7 from historical demand. Compare simple time-series baselines, linear regression and an advanced model using lag and rolling features. Track experiments with MLflow. |
| 4 | Store–product forecasting | Forecast at T+3 using multiple predictors. Evaluate local models by store–product pair and consider a global model that shares information across series. Inspect feature contributions with SHAP. |
| 5 | Deployment and monitoring | Plan a Streamlit forecasting view, simulate production with historical backtests, monitor shifts in inputs and forecast errors, and compare retraining schedules. |

[Official LEVEL3 Data Science Track and weekly assignments](https://github.com/arkadiahn/LEVEL3-projects/tree/main/data-science)

## Evaluation approach

- **Forecast time.** Derive lagged values and rolling statistics from observations available at the forecast date. Use chronological splits to assess performance on later periods.
- **Comparable baselines.** Compare each candidate with a simple baseline on the same series, dates and forecast horizon. Evaluate aggregated and store-level forecasts at their respective levels.
- **Retail metrics.** Use WMAPE (weighted mean absolute percentage error) to summarize error magnitude relative to actual demand. Use forecast bias to identify systematic over- or under-forecasting. These metrics answer different operational questions, so track both.
- **Ongoing reliability.** Backtest over multiple historical periods to observe how error and bias evolve. Use those results with drift checks to inform when to investigate or retrain.

## Repository contents

| File | Purpose |
| --- | --- |
| `read_parquet.py` | Read each Parquet file inside a ZIP archive and write a JSON profile with row counts, column types, missing values, distinct counts and duplicate rows. |
| `requirements.txt` | Install the profiler dependencies, pandas and PyArrow. |
| `.gitignore` | Allow only reviewed release files and ignore local data and output directories. |
| `LICENSE` | MIT license for the repository code. |

## Run the Parquet profiler with synthetic data

From the repository root, install the dependencies with Python 3.11 or later.

```sh
python -m pip install -r requirements.txt
```

Generate a three-row synthetic table and run the profiler.

```sh
python - <<'PY'
from pathlib import Path
from zipfile import ZipFile

import pandas as pd

archive_path = Path("data/synthetic_example.zip")
archive_path.parent.mkdir(exist_ok=True)
example = pd.DataFrame({
    "product": ["demo_a", "demo_a", "demo_b"],
    "quantity": pd.array([4, 4, None], dtype="Int64"),
})
parquet_bytes = example.to_parquet(index=False)
with ZipFile(archive_path, mode="x") as archive:
    archive.writestr("synthetic_sales.parquet", parquet_bytes)
PY
python read_parquet.py --archive data/synthetic_example.zip --output reports/synthetic_profile.json
```

The terminal shows `synthetic_sales.parquet: rows=3, columns=2`. The JSON report records one duplicate row and one missing quantity. To rerun the profiler, reuse the generated ZIP and run the last command again.

## Data protection

The repository contains no Kaufland datasets, data extracts, notebook outputs, models trained on confidential data, predictions or figures based on real results. The example creates fictional records from scratch. Its ZIP and JSON report stay in Git-ignored directories.
