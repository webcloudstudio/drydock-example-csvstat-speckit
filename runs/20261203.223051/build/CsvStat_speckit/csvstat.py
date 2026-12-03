"""CSV integer profile: profile a single-column CSV file of integers.

Usage: python csvstat.py FILE

Exit codes:
  0  profile written to standard output
  1  file unreadable
  2  wrong number of arguments
  3  invalid input (CSV syntax, header, records, or non-integer value)
"""

from __future__ import annotations

import csv
import re
import sys
from fractions import Fraction
from math import floor
from typing import Sequence

EXIT_OK = 0
EXIT_UNREADABLE = 1
EXIT_USAGE = 2
EXIT_INVALID = 3

HEADER_NAME = "value"
OUTPUT_HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"
INTEGER_PATTERN = re.compile(r"-?[0-9]+")


class InvalidInput(Exception):
    """The file was readable but its contents do not form a valid integer column."""


class Unreadable(Exception):
    """The file could not be opened or read."""


def parse_integers(path: str) -> list[int]:
    """Return the integer values of the single `value` column in the CSV file at `path`."""
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle, strict=True))
    except OSError as exc:
        raise Unreadable(f"cannot read {path!r}: {exc.strerror or exc}") from exc
    except UnicodeDecodeError as exc:
        raise InvalidInput(f"file is not valid UTF-8: {exc}") from exc
    except csv.Error as exc:
        raise InvalidInput(f"invalid CSV: {exc}") from exc

    if not rows:
        raise InvalidInput("missing header")
    header = rows[0]
    if header != [HEADER_NAME]:
        raise InvalidInput(f"header must be exactly {HEADER_NAME!r}, got {header!r}")

    data = rows[1:]
    if not data:
        raise InvalidInput("no data records")

    values: list[int] = []
    for line_no, record in enumerate(data, start=2):
        if len(record) != 1:
            raise InvalidInput(f"line {line_no}: expected 1 field, got {len(record)}")
        text = record[0]
        if not INTEGER_PATTERN.fullmatch(text):
            raise InvalidInput(f"line {line_no}: not an integer: {text!r}")
        values.append(int(text))
    return values


def round_half_away_from_zero(value: Fraction) -> str:
    """Format `value` with exactly two decimal places, rounding half away from zero."""
    magnitude = abs(value) * 100
    scaled = floor(magnitude + Fraction(1, 2))
    if scaled == 0:
        return "0.00"
    sign = "-" if value < 0 else ""
    whole, frac = divmod(scaled, 100)
    return f"{sign}{whole}.{frac:02d}"


def median_of(sorted_values: Sequence[int]) -> Fraction:
    n = len(sorted_values)
    middle = n // 2
    if n % 2 == 1:
        return Fraction(sorted_values[middle])
    return Fraction(sorted_values[middle - 1] + sorted_values[middle], 2)


def profile(values: Sequence[int]) -> str:
    """Return the two-line output (header and one data row) for the given integers."""
    ordered = sorted(values)
    rows = len(values)
    total = sum(values)
    mean = Fraction(total, rows)
    median = median_of(ordered)
    fields = [
        HEADER_NAME,
        "integer",
        str(rows),
        "0",
        str(len(set(values))),
        str(ordered[0]),
        str(ordered[-1]),
        str(total),
        round_half_away_from_zero(mean),
        round_half_away_from_zero(median),
    ]
    return f"{OUTPUT_HEADER}\n{','.join(fields)}\n"


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        print("usage: python csvstat.py FILE", file=sys.stderr)
        return EXIT_USAGE

    try:
        values = parse_integers(args[0])
    except Unreadable as exc:
        print(f"csvstat: {exc}", file=sys.stderr)
        return EXIT_UNREADABLE
    except InvalidInput as exc:
        print(f"csvstat: invalid input: {exc}", file=sys.stderr)
        return EXIT_INVALID

    sys.stdout.buffer.write(profile(values).encode("utf-8"))
    sys.stdout.flush()
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
