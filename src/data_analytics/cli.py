"""Command-line entry point for CSV summaries."""

import argparse
import json
from pathlib import Path
from typing import Sequence

from data_analytics.summary import summarize_csv


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Summarize the contents of a CSV dataset."
    )
    parser.add_argument("csv_path", type=Path, help="Path to the input CSV file")
    parser.add_argument(
        "--output",
        type=Path,
        help="Write the JSON summary to this file instead of standard output",
    )
    args = parser.parse_args(argv)

    result = json.dumps(summarize_csv(args.csv_path), indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result + "\n", encoding="utf-8")
    else:
        print(result)


if __name__ == "__main__":
    main()
