"""Run with python -m openpolicy."""

import argparse
import csv
import json
import sys
from pathlib import Path
from .core import monitor_file, score_files


def main(argv=None):
    parser = argparse.ArgumentParser(description="OpenPolicy India — compare options or monitor indicators.")
    subs = parser.add_subparsers(dest="command", required=True)
    score = subs.add_parser("score", help="Rank policy options by weighted score")
    score.add_argument("--criteria", required=True)
    score.add_argument("--scores", required=True)
    monitor = subs.add_parser("monitor", help="Calculate progress from baseline to target")
    monitor.add_argument("--input", required=True)
    for command in (score, monitor):
        command.add_argument("--format", choices=["json", "csv"], default="json")
        command.add_argument("--output", help="Output path. Existing files will not be overwritten.")
    args = parser.parse_args(argv)
    try:
        rows = score_files(args.criteria, args.scores) if args.command == "score" else monitor_file(args.input)
        handle = Path(args.output).open("x", encoding="utf-8", newline="") if args.output else sys.stdout
        try:
            if args.format == "json":
                print(json.dumps(rows, ensure_ascii=False, indent=2, allow_nan=False), file=handle)
            else:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows({k: ("N/A" if v is None else v) for k, v in row.items()} for row in rows)
        finally:
            if args.output:
                handle.close()
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
