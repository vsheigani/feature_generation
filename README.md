# Feature Generation

Feature generation utilities for time series data, producing a consolidated
feature matrix that combines technical indicators and tsfresh-style
time-series statistics.

## What It Creates

The output is a wide feature set suitable for modeling or research. Examples:

- Technical analysis indicators from `pandas_ta` such as `sma`, `ema`, `rsi`,
  `macd`, `bbands`, `atr`, and `vwap`.
- tsfresh-style time-series features such as `autocorrelation`,
  `partial_autocorrelation`, `agg_autocorrelation`, `quantile`,
  `linear_trend`, `agg_linear_trend`, `number_crossing_m`,
  `ratio_beyond_r_sigma`, `linear_trend_timewise`, `fourier_entropy`, and
  `query_similarity_count`.

## Setup

This project uses `uv` for package management.

1) Install `uv` (see https://docs.astral.sh/uv/).
2) Create the virtual environment and install dependencies:

```
uv venv
uv pip install -r requirements.txt
```

Alternatively, if you prefer using the `pyproject.toml`:

```
uv pip install -e .
```

## Notes

- `FCParameters.py` contains the tsfresh configuration parameters used for
  feature extraction.
- Feature calculation runs in parallel using Python's `multiprocessing`.
- `create_ta_features` builds technical analysis indicators using `pandas_ta`.
  Please read the `pandas_ta` documentation for setup and indicator usage.
- `create_ts_features` creates time series features using the `tsfresh` library.