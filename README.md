Expenses CLI (spec-first, stdlib-only)

Principles enforced:
- Spec-first: simple CLI for add/list/total
- Standard library only: uses json, argparse, datetime, os
- Simplicity: plain functions and dicts, no classes
- Incremental delivery: minimal feature set implemented
- Manual testing required: see examples below
- JSON database: `expenses.json` auto-created if missing; program errors when file is corrupted

Usage examples (manual testing):

Add an expense:

```bash
python main.py add --amount 12.50 --category food --description "lunch"
```

List all expenses:

```bash
python main.py list
```

List by category:

```bash
python main.py list --category food
```

Show summary (total + breakdown by category):

```bash
python main.py summary
```

Behavior notes:
- If `expenses.json` does not exist it will be created as an empty list.
- If `expenses.json` contains invalid JSON or is not a list, the program exits with an error.
- All CLI inputs are validated in `main.py` and bad inputs are rejected early.

Architecture:
- `main.py`: CLI and input validation (argparse). Validates at boundary and rejects bad input early.
- `logic.py`: Business logic (add, list, total, summary) implemented as plain functions.
- `storage.py`: JSON read/write, auto-create database file, and corruption detection.

Next steps you may request:
- Add edit/remove commands
- Add CSV import/export
- Add date-range filtering for list

Speck tools (validator, indexer, CLI)

Validate a speck file:

```bash
python speck_validate.py specks/limit-test-scope.md
```

Build an index of published specks (writes `index.json`):

```bash
python speck_index.py --dir specks --out index.json
```

Minimal speck CLI (add/list/show):

```bash
python speck_cli.py add --title "My Speck" --tags tag1,tag2 --author Alice --status draft --body "Short body"
python speck_cli.py list --out index.json
python speck_cli.py show spec-first-approach
```
