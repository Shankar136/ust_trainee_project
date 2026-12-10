"""Gradebook command-line application."""

import argparse
import sys
from pathlib import Path

from gradebook.errors import GradebookError
from gradebook.models import TraineeRecord
from gradebook.parsing import load_file
from gradebook.reports import list_records, summarise
from gradebook.storage import save, load

WORK = ".working.json"
STATE = "state.json"


def main() -> int:
    parser = argparse.ArgumentParser(prog="gradebook")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("load").add_argument("path")

    add = sub.add_parser("add")
    add.add_argument("name")
    add.add_argument("score", type=int)

    sub.add_parser("list").add_argument(
        "--passing", action="store_true"
    )

    sub.add_parser("report")
    sub.add_parser("save")
    sub.add_parser("load-state")

    args = parser.parse_args()

    try:
        records = load(WORK) if Path(WORK).exists() else []

        if args.command == "load":
            records = load_file(args.path)
            save(records, WORK)
            print("Loaded:", len(records))

        elif args.command == "add":
            records.append(TraineeRecord(args.name, args.score))
            save(records, WORK)
            print("Record added")

        elif args.command == "list":
            for record in list_records(records, args.passing):
                print(record.name, record.score, record.grade)

        elif args.command == "report":
            print(summarise(records))

        elif args.command == "save":
            save(records, STATE)
            print("State saved")

        elif args.command == "load-state":
            save(load(STATE), WORK)
            print("State restored")

        return 0

    except GradebookError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())


# Reflection:
# Keeping validation in the gradebook package makes
# the logic reusable, easier to maintain and test.
# Sprint 1 Retrospective

# START: Writing tests alongside each feature.
# STOP: Leaving testing until the end.
# CONTINUE: Making small and meaningful Git commits.

# Sprint 2 Action:
# Run tests before every Git commit.