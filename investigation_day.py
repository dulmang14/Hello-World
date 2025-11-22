from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta


def calculate_tenth_day(start_date: date) -> date:
    """Return the 10th day of the investigation period.

    The start date counts as day 1, so the 10th day is nine days after
    the start date.
    """

    return start_date + timedelta(days=9)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Calculate the 10th day of a 10-day investigation period "
            "(start date counts as day 1)."
        )
    )
    parser.add_argument(
        "start_date",
        help="Start date in YYYY-MM-DD format",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        start = datetime.strptime(args.start_date, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"Invalid date format: {args.start_date}. Use YYYY-MM-DD.") from exc

    tenth_day = calculate_tenth_day(start)
    print(tenth_day.isoformat())


if __name__ == "__main__":
    main()
