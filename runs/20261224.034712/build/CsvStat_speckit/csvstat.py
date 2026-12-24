"""csvstat: profile a single-column CSV file of integers.

Usage: python csvstat.py FILE

Exit codes:
  0  success; profile written to standard output
  1  the file cannot be read
  2  missing or extra argument
  3  invalid input (CSV syntax, header, no records, extra fields, non-integer)
"""

from __future__ import annotations

import csv
import io
import math
import re
import sys
from fractions import Fraction
from typing import Sequence

EXIT_OK = 0
EXIT_UNREADABLE = 1
EXIT_USAGE = 2
EXIT_INVALID = 3

HEADER_LINE = "column,type,rows,nulls,distinct,min,max,sum,mean,median"
COLUMN_NAME = "value"
INTEGER_PATTERN = re.compile(r"-?[0-9]+")


class InvalidInputError(Exception):
    """The file was readable but its contents are not a valid integer profile input."""


def format_fixed_two(value: Fraction) -> str:
    """Format a rational to two decimal places, rounding half away from zero."""
    negative = value < 0
    hundredths = math.floor(abs(value) * 100 + Fraction(1, 2))
    if hundredths == 0:
        negative = False
    sign = "-" if negative else ""
    return f"{sign}{hundredths // 100}.{hundredths % 100:02d}"


def parse_values(text: str) -> list[int]:
    """Parse CSV text with a single 'value' column of integers and return the integers."""
    try:
        rows = list(csv.reader(io.StringIO(text)))
    except csv.Error as exc:
        raise InvalidInputError(f"invalid CSV: {exc}") from exc

    if not rows or rows[0] != [COLUMN_NAME]:
        raise InvalidInputError(f"header must be exactly one column named '{COLUMN_NAME}'")

    records = rows[1:]
    if not records:
        raise InvalidInputError("no data records after the header")

    values: list[int] = []
    for number, row in enumerate(records, start=1):
        if len(row) != 1:
            raise InvalidInputError(
                f"record {number}: expected exactly one field, found {len(row)}"
            )
        field = row[0]
        if INTEGER_PATTERN.fullmatch(field) is None:
            raise InvalidInputError(f"record {number}: not an integer: {field!r}")
        values.append(int(field))
    return values


def profile(values: Sequence[int]) -> str:
    """Return the two-line profile output (with trailing LF) for a non-empty list of integers."""
    count = len(values)
    total = sum(values)
    mean = Fraction(total, count)

    ordered = sorted(values)
    middle = count // 2
    if count % 2:
        median = Fraction(ordered[middle])
    else:
        median = Fraction(ordered[middle - 1] + ordered[middle], 2)

    fields = [
        COLUMN_NAME,
        "integer",
        str(count),
        "0",
        str(len(set(values))),
        str(ordered[0]),
        str(ordered[-1]),
        str(total),
        format_fixed_two(mean),
        format_fixed_two(median),
    ]
    return HEADER_LINE + "\n" + ",".join(fields) + "\n"


def run(path: str) -> tuple[int, str, str]:
    """Profile the file at path. Returns (exit_code, stdout_text, stderr_text)."""
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError as exc:
        return EXIT_INVALID, "", f"invalid CSV: file is not valid UTF-8 ({exc})\n"
    except OSError as exc:
        reason = exc.strerror or type(exc).__name__
        return EXIT_UNREADABLE, "", f"cannot read {path}: {reason}\n"

    try:
        values = parse_values(text)
    except InvalidInputError as exc:
        return EXIT_INVALID, "", f"error: {exc}\n"

    return EXIT_OK, profile(values), ""


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        sys.stderr.write("usage: python csvstat.py FILE\n")
        return EXIT_USAGE

    code, stdout_text, stderr_text = run(args[0])
    if stderr_text:
        sys.stderr.write(stderr_text)
    if stdout_text:
        # Write bytes so the output uses LF line endings on every platform.
        sys.stdout.buffer.write(stdout_text.encode("utf-8"))
        sys.stdout.buffer.flush()
    return code


if __name__ == "__main__":
    sys.exit(main())
