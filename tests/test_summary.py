import json

import pandas as pd

from data_analytics.summary import summarize_csv


def test_summarize_csv_reports_schema_missing_values_and_statistics(tmp_path):
    csv_path = tmp_path / "sample.csv"
    pd.DataFrame(
        {
            "score": [40, 10, None],
            "group": ["A", "B", "B"],
        }
    ).to_csv(csv_path, index=False)

    summary = summarize_csv(csv_path)

    assert summary["rows"] == 3
    assert summary["columns"] == 2
    assert summary["column_names"] == ["score", "group"]
    assert summary["missing_values"] == {"score": 1, "group": 0}
    assert summary["descriptive_statistics"]["score"]["mean"] == 25
    json.dumps(summary)
