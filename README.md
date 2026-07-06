# DB Index Advisor

This repository turns a tiny plain text into reviewable signals for database review.

![DB Index Advisor cover](assets/readme-cover.svg)

## Decision points

- `table-scan` - table scan detected (high); add or verify suitable index.
- `missing-index` - index is missing (medium); create index for filter or join key.
- `large-table` - large table mentioned (low); estimate query cost.

## Inspection line

![Workflow diagram](assets/readme-diagram.svg)

## Fresh clone path

```bash
git clone https://github.com/mertefekurt/db-index-advisor.git
cd db-index-advisor
python -m pip install -e ".[dev]"
db-index-advisor examples/sample.txt
```

## Maintenance rhythm

```bash
ruff check .
pytest
python -m db_index_advisor --help
```
