Speckit Tasks

This file lists actionable development tasks derived from `speckit.specify` and `speckit.plan`.

1. Review `speckit.plan` with stakeholders
- Description: Confirm scope, milestones, and acceptance criteria in `speckit.plan`.
- Acceptance: User approval or requested changes recorded.
- Status: not-started
 - Status: completed
- Estimate: 0.5d

2. Implement `speck validate` CLI
- Description: `speck_validate.py <file>` validates front-matter JSON (between <!--speck-meta-start--> and <!--speck-meta-end-->) and body rules.
- Validation rules: title (non-empty, <=8 words), tags (1–3), author (non-empty), created (ISO date), status ∈ {draft,published,archived}, body present (>=1 paragraph). Mark `opinion` optional.
- Behavior: exit code 0 on success; non-zero + human-readable errors on failure. Use stdlib only (`json`, `argparse`, `datetime`, `os`).
- Status: not-started
 - Status: completed
- Estimate: 1d

3. Implement front-matter parser / validator library
- Description: Reusable functions to extract JSON front-matter and validate rules; return structured diagnostics for CLI and indexer.
- API: `parse_front_matter(path) -> (meta_dict, body_text)` and `validate_meta(meta_dict) -> list[str]`.
- Status: not-started
 - Status: completed (validation aborts on published specks with errors)
- Estimate: 0.5d

4. Implement `speck index` generator
- Description: `speck_index.py` scans repository for specks, uses parser/validator, and writes `index.json` containing published specks: [{title, path, tags, created, status}, ...].
- Behavior: skip unpublished/draft specks when building index; error on corrupted front-matter with clear message.
- Status: not-started
 - Status: completed (basic `add`, `list`, `show` implemented)
- Estimate: 1d

5. Implement `speck` CLI (add/list/show) — optional integration
- Description: Minimal management commands: `speck add` (create template file with front-matter), `speck list` (show index or scan), `speck show <name>` (print speck contents).
- Status: not-started
 - Status: completed
- Estimate: 1d

6. Document `index.json` format
- Description: Add a short section to `speckit.specify` and `README.md` explaining `index.json` schema and usage.
- Status: not-started
 - Status: completed
- Estimate: 0.25d

7. Add manual tests & instructions
- Description: Provide example specks (valid/invalid) and step-by-step commands to exercise `speck validate` and `speck index` manually.
- Status: not-started
- Estimate: 0.5d

8. Update README and examples
- Description: Add usage snippets for `speck validate`, `speck index`, and `speck` CLI (if implemented). Ensure spec and plan links.
- Status: not-started
- Estimate: 0.25d

Notes
- Constraints: Python 3.9+, standard library only. Emphasize CLI-boundary validation and clear error messages.
- Delivery: work incrementally; recommended start: #2 `speck validate` then #3 parser library.
