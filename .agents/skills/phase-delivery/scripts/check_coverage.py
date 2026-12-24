#!/usr/bin/env python3
"""Check an existing UTF-8 CSV ledger without writing files or certifying behavior."""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path


DEFAULT_FIELDS = {"batch", "approved", "acceptance"}
FINISHED = {"verified", "verified-existing"}
STATUSES = FINISHED | {"pending", "active", "blocked"}


def read_rows(path, key):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        fields = [f.strip() for f in next(reader, [])]
        if not fields or "" in fields or len(set(fields)) != len(fields):
            raise ValueError(f"{path.name} needs unique, nonblank column names")
        if key not in fields:
            raise ValueError(f"{path.name} has no column {key!r}. Set --id-column.")
        rows = {}
        for values in reader:
            if not values:
                continue
            if len(values) != len(fields):
                raise ValueError(f"{path.name} has a malformed row ending at line {reader.line_num}")
            row = dict(zip(fields, values))
            identifier = row[key].strip()
            if not identifier or identifier in rows:
                raise ValueError(f"{path.name} has a blank or duplicate ID at line {reader.line_num}")
            rows[identifier] = row
    if not rows:
        raise ValueError(f"{path.name} contains no decisions")
    return set(fields), rows


def audit(args):
    columns, rows = read_rows(args.current, args.id_column)
    issues = []
    print(f"Read {len(rows)} unique IDs.")
    if args.baseline:
        old_columns, before = read_rows(args.baseline, args.id_column)
        protected = set(args.protect) | {
            field for field in old_columns
            if field in DEFAULT_FIELDS or field.startswith(("approved_", "acceptance_"))
            or "_override_" in field
        }
        missing = protected - (columns & old_columns)
        if missing:
            raise ValueError("Missing comparison columns " + ", ".join(sorted(missing)))
        for key in sorted(before.keys() - rows.keys()):
            issues.append(f"{key!r} missing from current ledger")
        for key in sorted(rows.keys() - before.keys()):
            issues.append(f"{key!r} added to current ledger")
        for key in sorted(before.keys() & rows.keys()):
            for field in sorted(protected):
                if before[key][field] != rows[key][field]:
                    issues.append(f"{key!r} changed {field!r}")
        print("Compared IDs. Protected columns " + (", ".join(sorted(protected)) or "(none)"))
    else:
        print("No baseline supplied. Missing IDs and requirement changes were not checked.")

    if args.claims or args.handoff:
        required = {"status", "evidence", "commit", "blocker"}
        if args.batch:
            required.add("batch")
        if not required <= columns:
            raise ValueError("Missing status check columns " + ", ".join(sorted(required - columns)))
        counts = Counter()
        for key, row in rows.items():
            if args.batch and row["batch"].strip() != args.batch:
                continue
            status = row["status"].strip()
            counts[status if status in STATUSES else "unknown"] += 1
            if status not in STATUSES:
                issues.append(f"{key!r} has a blank or unknown status")
            elif status in FINISHED:
                for field in ("evidence", "commit"):
                    if not row[field].strip():
                        issues.append(f"{key!r} marked verified without {field}")
                if row["blocker"].strip():
                    issues.append(f"{key!r} marked verified with a remaining blocker")
            else:
                if status == "blocked" and not row["blocker"].strip():
                    issues.append(f"{key!r} blocked without a reason")
                if args.handoff:
                    issues.append(f"{key!r} still {status}")
        if not counts:
            raise ValueError("The selected batch contains no decisions")
        print("Checked statuses " + ", ".join(f"{s}={n}" for s, n in sorted(counts.items())))
    for item in issues:
        print("REVIEW", item)
    print(f"{len(issues)} items flagged. Structural checks only. Verify the actual evidence separately.")
    return int(bool(issues))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path, help="current CSV file")
    parser.add_argument("--id-column", default="key", help="unique ID column, default key")
    parser.add_argument("--baseline", type=Path, help="approved CSV to compare against")
    parser.add_argument("--protect", action="append", default=[], metavar="COLUMN",
                        help="also flag changes to this baseline column, repeat as needed")
    parser.add_argument("--claims", action="store_true", help="check status, evidence, commit and blocker fields")
    parser.add_argument("--handoff", action="store_true", help="also flag every unfinished row")
    parser.add_argument("--batch", help="limit status checks to one batch, leaving ID comparison global")
    args = parser.parse_args()
    if args.protect and not args.baseline:
        parser.error("--protect requires --baseline")
    if args.batch is not None and (not args.batch.strip() or not (args.claims or args.handoff)):
        parser.error("--batch needs a batch name and either --claims or --handoff")
    try:
        return audit(args)
    except (OSError, ValueError, csv.Error) as exc:
        print("Cannot complete the audit.", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
