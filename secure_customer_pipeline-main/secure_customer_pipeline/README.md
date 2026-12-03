# Secure Customer Data Intake & File Integrity Pipeline

A modular Python project for reading customer CSV/JSON data, normalizing and validating records, preventing output path traversal, recording audit logs, and generating SHA-256 file digests.

## Project structure

```text
secure_customer_pipeline/
├── pipeline_core/
│   ├── __init__.py
│   ├── ingest.py
│   ├── validation.py
│   └── security.py
├── input/
│   └── customers.csv
├── output/
├── logs/
│   └── pipeline.log
├── main.py
├── tests.py
└── README.md
```

## Requirements

Python 3.9 or later. The project uses only Python standard-library modules.

## Run the pipeline

From this directory, run:

```bash
python main.py
```

The program reads `input/customers.csv`, accepts valid customer rows, writes `output/clean_customers.csv`, records events in `logs/pipeline.log`, and prints the SHA-256 digest.

## Run tests

```bash
python -m unittest -v
```

The tests cover valid records, invalid customer IDs, malformed emails, invalid pincodes, negative spend, path traversal, and SHA-256 hashing.

## Validation rules

- Customer ID: uppercase `C` followed by exactly three digits (example: `C101`).
- Email: must contain a valid-looking local part, `@`, and domain extension.
- Pincode: exactly six numeric digits.
- Spend: numeric and greater than or equal to zero.

## Security notes

- Files are read in text mode for CSV/JSON ingestion and binary mode for hashing.
- SHA-256 hashing reads fixed-size chunks, so the entire file is never loaded into memory.
- Output paths are resolved and checked to ensure they remain inside the designated output directory.
- Rejected records and pipeline failures are written to the audit log.
