<img src="assets/readme-cover.svg" alt="DB Index Advisor cover" width="100%" />

# DB Index Advisor

Review query notes for missing indexes and table-scan risks.

![stack](https://img.shields.io/badge/stack-Python-be185d?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-4b5563?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-2563eb?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-16a34a?style=flat-square)

## Workflow

1. Collect the review notes or exported records.
2. Run `db-index-advisor` against the file.
3. Read the findings in Markdown, or switch to JSON for automation.
4. Fail CI only at the severity level you care about.

## Checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `table-scan` | high | table scan detected |
| `missing-index` | medium | index is missing |
| `large-table` | low | large table mentioned |

## Command line

```bash
python -m pip install -e ".[dev]"
db-index-advisor examples/sample.txt
db-index-advisor examples/sample.txt --json --fail-on medium
```

## Sample risky input

```text
query orders where customer_id table_scan true index missing
```

## Project shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
