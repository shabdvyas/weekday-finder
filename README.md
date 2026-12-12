# Weekday Finder

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Stdlib](https://img.shields.io/badge/stdlib-only-orange)

Find the day of the week for any date — past, present, or future.

## Features

- Accepts many date formats (`2027-01-15`, `29-07-2010`, `15 January 2027`, …)
- Shows the weekday, the day number of the year, and the same date in nearby years
- `--today` for the current date and `--until` for days until / since a date
- `--month YYYY-MM` prints a full month calendar

## How to Run

```bash
python3 weekday_finder.py 2027-01-15
python3 weekday_finder.py 29-07-2010
python3 weekday_finder.py --today
python3 weekday_finder.py --month 2027-02
python3 weekday_finder.py 2026-12-25 --until
```

## Example Output

```
$ python3 weekday_finder.py 2027-01-15
2027-01-15 is a Friday (15th January 2027, day 15 of 2027)

Same date in nearby years:
  2026-01-15 -> Thursday
  2027-01-15 -> Friday
  2028-01-15 -> Saturday
  2029-01-15 -> Monday
```

## Author

Shabd Vyas
