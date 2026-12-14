import json

import pandas as pd

from data_analytics.cli import main


def test_main_writes_summary_to_nested_output_directory(tmp_path):
    csv_path = tmp_path / "sample.csv"
    output_path = tmp_path / "reports" / "nested" / "summary.json"
    pd.DataFrame({"value": [1, 2]}).to_csv(csv_path, index=False)

    main([str(csv_path), "--output", str(output_path)])

    summary = json.loads(output_path.read_text(encoding="utf-8"))
    assert summary["rows"] == 2
    assert summary["column_names"] == ["value"]
