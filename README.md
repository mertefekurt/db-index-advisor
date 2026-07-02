# db-index-advisor

> Review query notes for missing indexes and table-scan risks.

## Workflow Overview

Review query notes for missing indexes and table-scan risks. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 8

Accepts query review notes. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 8

```bash
python -m pip install -e ".[dev]"
db-index-advisor examples/sample.txt
db-index-advisor examples/sample.txt --json --fail-on medium
python -m db_index_advisor --help
```

## Rule Surface 8

| Rule | Severity | Meaning |
|---|---:|---|
| `table-scan` | high | table scan detected |
| `missing-index` | medium | index is missing |
| `large-table` | low | large table mentioned |

## Validation Notes 8

```bash
ruff check .
pytest
python -m db_index_advisor --help
```

Example risky input:

```text
query orders where customer_id table_scan true index missing
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
