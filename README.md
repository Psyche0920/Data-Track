# Kaufland Data Track · Fresh Produce Demand Forecasting

A portfolio project from the LEVEL3 Data Science Track. The project explored how retail sales patterns can inform fresh produce demand forecasting and support replenishment decisions.

**The Kaufland data is confidential and is therefore not included in this repository.**

## Project approach

- **Data preparation and exploration.** Inspect table structure, missing values, duplicates and keys before combining data. Explore weekly patterns, seasonality and possible effects of promotions.
- **Feature engineering and segmentation.** Create features that summarize demand patterns and examine how product or store groups differ.
- **Demand forecasting.** Compare simple baselines with models that learn from individual time series or share information across series. Evaluate models on later time periods to reflect forecasting conditions.

## Run the Parquet profiler

The Python utility reads Parquet files directly from a ZIP archive. It reports row counts, column types, missing values, distinct value counts and duplicate rows. Use a ZIP of synthetic or independently public data.

```sh
python -m pip install -r requirements.txt
python read_parquet.py --archive data/example.zip --output reports/profile.json
```

Requires Python 3.11 or later. The report includes table and column names and statistics from the input. Keep generated reports local when working with confidential data.
