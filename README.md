# Python Data Analysis

A lightweight Python command-line tool for validating retail sales CSV files and generating revenue summaries. This example uses entirely fictional records.

## Features

- Validates required headers, order IDs, quantities and unit prices.
- Detects duplicate order IDs and reports rejected rows with line numbers.
- Aggregates revenue by product category using decimal arithmetic.
- Exports a reproducible JSON report.
- Includes unit tests and requires no third-party dependencies.

## Requirements

Python 3.9 or later.

## Run

```bash
python analyze.py data/sample_sales.csv
python analyze.py data/sample_sales.csv --output report.json
```

## Example results

| Metric | Value |
|---|---:|
| Accepted rows | 5 |
| Rejected rows | 2 |
| Total revenue (demo currency units) | 1724.00 |
| Books | 550.00 |
| Electronics | 999.00 |
| Stationery | 175.00 |

The currency is unspecified because this is synthetic demonstration data.

## Tests

```bash
python -m unittest -v
```

The sample illustrates duplicate detection and validation of negative quantities.

## Structure

- `analyze.py` — CSV validation, aggregation, and command-line interface
- `data/sample_sales.csv` — fictional sales data
- `test_analyze.py` — automated checks
- `.gitignore` — temporary and generated files

This project is an AI-assisted starter example for learning Python data analysis and automation. Review and adapt it before using it with real datasets.
