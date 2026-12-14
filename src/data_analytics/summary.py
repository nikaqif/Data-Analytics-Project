"""CSV loading and descriptive summary helpers."""

import json
from pathlib import Path
from typing import Any

import pandas as pd


def summarize_csv(path: str | Path) -> dict[str, Any]:
    """Load a CSV file and return a JSON-serializable dataset summary."""
    dataframe = pd.read_csv(path)
    descriptive_statistics = json.loads(
        dataframe.describe(include="all").to_json(orient="columns")
    )

    return {
        "rows": int(dataframe.shape[0]),
        "columns": int(dataframe.shape[1]),
        "column_names": [str(column) for column in dataframe.columns],
        "data_types": {
            str(column): str(dtype) for column, dtype in dataframe.dtypes.items()
        },
        "missing_values": {
            str(column): int(count)
            for column, count in dataframe.isna().sum().items()
        },
        "descriptive_statistics": descriptive_statistics,
    }
