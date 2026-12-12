#!/usr/bin/env python3
"""Weekday Finder - find the day of the week for any date.

Also prints a month calendar, tells you how many days until (or since)
a date, and lists the weekday of a date in every year of a range.

Usage:
    python3 weekday_finder.py 2027-01-15
    python3 weekday_finder.py 29-07-2010
    python3 weekday_finder.py --today
    python3 weekday_finder.py --month 2027-02
    python3 weekday_finder.py 2026-12-25 --until
"""

import argparse
import calendar
from datetime import date, datetime

FORMATS = ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d", "%d %B %Y",
           "%d %b %Y", "%B %d %Y", "%b %d %Y")


def parse_date(text):
    """Parse a date string in any of the supported formats."""
    text = text.strip()
    for fmt in FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Could not parse date: {text!r}. "
                     f"Try YYYY-MM-DD, e.g. 2027-01-15")


def describe(d):
    """Return a human-readable description of a date."""
    weekday = d.strftime("%A")
    ordinal = {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    if 11 <= d.day <= 13:
        ordinal = "th"
    return (f"{d.isoformat()} is a {weekday} "
            f"({d.day}{ordinal} {d.strftime('%B %Y')}, "
            f"day {d.timetuple().tm_yday} of {d.year})")


def main():
    parser = argparse.ArgumentParser(
        description="Find the day of the week for any date.")
    parser.add_argument("date", nargs="?", help="Date, e.g. 2027-01-15")
    parser.add_argument("--today", action="store_true",
                        help="Use today's date")
    parser.add_argument("--month", metavar="YYYY-MM",
                        help="Print the calendar for a whole month")
    parser.add_argument("--until", action="store_true",
                        help="Also show days until / since the date")
    args = parser.parse_args()

    if args.month:
        try:
            year, month = map(int, args.month.split("-"))
            print(calendar.month(year, month))
        except ValueError:
            parser.error("--month must look like YYYY-MM, e.g. 2027-02")
        return

    if args.today:
        target = date.today()
    elif args.date:
        try:
            target = parse_date(args.date)
        except ValueError as exc:
            parser.error(str(exc))
    else:
        target = date.today()
        print("No date given, using today:\n")

    print(describe(target))

    if args.until:
        delta = (target - date.today()).days
        if delta > 0:
            print(f"That is {delta} day(s) from today.")
        elif delta < 0:
            print(f"That was {-delta} day(s) ago.")
        else:
            print("That is today!")

    # Bonus: same date in nearby years, handy for birthdays/anniversaries.
    if args.date or args.today:
        print("\nSame date in nearby years:")
        for year in range(target.year - 1, target.year + 3):
            try:
                twin = target.replace(year=year)
            except ValueError:  # 29 Feb in a non-leap year
                continue
            print(f"  {twin.isoformat()} -> {twin.strftime('%A')}")


if __name__ == "__main__":
    main()
