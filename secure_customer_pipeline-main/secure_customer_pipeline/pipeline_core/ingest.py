import csv
import json
from pathlib import Path

from .validation import DataPipelineError


def read_data(file_path):
    """Read customer records from a CSV or JSON file."""
    path = Path(file_path)
    try:
        with path.open("r", encoding="utf-8", newline="") as file:
            if path.suffix.lower() == ".csv":
                return list(csv.DictReader(file))
            if path.suffix.lower() == ".json":
                data = json.load(file)
                if not isinstance(data, list):
                    raise DataPipelineError("JSON input must contain a list of records.")
                return data
            raise DataPipelineError("Unsupported file format. Use CSV or JSON.")
    except (OSError, json.JSONDecodeError) as exc:
        raise DataPipelineError(f"Could not read input file: {exc}") from exc
