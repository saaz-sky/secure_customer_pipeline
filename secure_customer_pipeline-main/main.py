import csv
import logging
from pathlib import Path

from pipeline_core import (
    DataPipelineError,
    read_data,
    validate_record,
    safe_output_path,
    sha256_file
)


BASE = Path(__file__).resolve().parent

INPUT_FILE = BASE / "input" / "customers.csv"
OUTPUT_DIR = BASE / "output"
LOG_DIR = BASE / "logs"

OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)


logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s"
)


def run_pipeline():

    try:
        records = read_data(INPUT_FILE)

        clean_records = []

        for row_number, record in enumerate(records, start=2):

            try:
                clean_records.append(validate_record(record))

            except DataPipelineError as error:
                logging.warning(
                    "Rejected row %s: %s",
                    row_number,
                    error
                )

                print(f"Rejected row {row_number}: {error}")

        output_file = safe_output_path(
            "clean_customers.csv",
            OUTPUT_DIR
        )

        with output_file.open(
            "w",
            encoding="utf-8",
            newline=""
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["cid", "email", "pin", "spend"]
            )

            writer.writeheader()
            writer.writerows(clean_records)

        digest = sha256_file(output_file)

        logging.info(
            "Pipeline completed. Valid records: %s",
            len(clean_records)
        )

        logging.info("SHA-256: %s", digest)

        print("Valid Records:", len(clean_records))
        print("Output File:", output_file)
        print("SHA-256:", digest)

    except (DataPipelineError, OSError, ValueError) as error:

        logging.exception("Pipeline failed")
        print("Pipeline Error:", error)


if __name__ == "__main__":
    run_pipeline()