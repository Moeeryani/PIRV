# Optional CSV checks

Use Python 3.9+ with no extra dependencies. Run from the skill directory or specify the absolute script path. Use local UTF-8 comma-separated files with headers, one row per stable ID. A UTF-8 BOM, quoted commas and multiline fields are supported. For other formats, use the project's own tools or compare the source documents directly. Do not create or convert a ledger just to run this script.

## Examples

Check blank or duplicate IDs and compare an existing ledger against its approved baseline. Include the regression column if that text should be reviewed too.

```sh
python3 scripts/check_coverage.py current.csv --baseline approved.csv --protect regression --claims
```

Check one batch at handoff. ID and protected text comparison still covers the full ledger.

```sh
python3 scripts/check_coverage.py current.csv --baseline approved.csv --handoff --batch A
```

For another project, match its own ID and acceptance columns. Repeat `--protect` for other fields.

```sh
python3 scripts/check_coverage.py current.csv --baseline approved.csv --id-column story --protect acceptance
```

The default ID column is `key`. A baseline enables ID comparison and protects `batch`, `approved`, `acceptance`, fields starting with `approved_` or `acceptance_`, and fields containing `_override_` when present in the baseline. Inspect any flagged changes against the relevant approval.

Use `--claims` only with the columns `status`, `evidence`, `commit` and `blocker`. A `verified` or `verified-existing` row requires nonempty evidence and commit fields and no blocker. A `blocked` row needs a reason. Both `active` and `pending` are allowed during work. `--handoff` also flags every unfinished row. The script cannot check whether a supplied test ran, a commit exists or a blocker is resolved.

Exit code **0** means the selected structural checks passed. **1** means review the reported differences or incomplete claims. **2** means the input or options prevented a complete audit. Never report a structural pass as functional verification.
