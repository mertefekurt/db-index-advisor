# DB Index Advisor

Review query notes for missing indexes and table-scan risks. This repo keeps the work close to the terminal: clear input, predictable output, and no service to babysit.

## Project card

<img src="assets/readme-cover.svg" alt="DB Index Advisor cover" width="100%" />

| Detail | Value |
| --- | --- |
| Area | developer tools |
| Command | `db-index-advisor` |
| Example | `examples/sample.txt` |

## What would make me stop a review

| Stopper | Level | Why it matters |
| --- | --- | --- |
| `table-scan` | high | table scan detected |
| `missing-index` | medium | index is missing |
| `large-table` | low | large table mentioned |

## Run from a fresh clone

```bash
git clone https://github.com/mertefekurt/db-index-advisor.git
cd db-index-advisor
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
db-index-advisor examples/sample.txt
db-index-advisor examples/sample.txt --json
```
