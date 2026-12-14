# Kaufland Data Track · Fresh Produce Demand Forecasting

A portfolio project from the LEVEL3 Data Science Track. The project explored how retail sales patterns can inform fresh produce demand forecasting and support replenishment decisions.

**The Kaufland data is confidential and is therefore not included in this repository.**

## Project approach

- **Data preparation and exploration.** Inspect table structure, missing values, duplicates and keys before combining data. Explore weekly patterns, seasonality and possible effects of promotions.
- **Feature engineering and segmentation.** Create features that summarize demand patterns and examine how product or store groups differ.
- **Demand forecasting.** Compare simple baselines with models that learn from individual time series or share information across series. Evaluate models on later time periods to reflect forecasting conditions.

## Run the Parquet profiler with synthetic data

The runnable example covers data profiling. Segmentation and forecasting are described above as project methods. The profiler reads Parquet files directly from a ZIP archive and reports row counts, column types, missing values, distinct value counts and duplicate rows.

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

The report includes names and statistics from its input. Keep reports from confidential data local.
