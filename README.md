# Data Analytics Project

A small Python starter project for exploring CSV datasets. It reports dataset
dimensions, column types, missing values, and descriptive statistics as JSON.

## Setup

Python 3.10 or newer is required.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Usage

Place a CSV file in a local `data` directory, then run:

```powershell
csv-summary data\your-dataset.csv
```

Write the summary to a file instead of the console:

```powershell
csv-summary data\your-dataset.csv --output summary.json
```

The output path may be nested; parent directories will be created automatically.
The generated JSON includes row and column counts, column names and data types,
missing-value counts, and descriptive statistics for each column.

Run the test suite with:

```powershell
python -m pytest
```
