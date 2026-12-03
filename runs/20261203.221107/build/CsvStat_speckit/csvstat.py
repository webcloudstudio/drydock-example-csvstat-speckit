"""CSV integer profile command-line tool.

Usage: python csvstat.py FILE

Reads a UTF-8 CSV file with exactly one column named ``value`` followed by one
or more integer records, and writes a one-row profile to standard output.

Exit codes:
    0  success
    1  the file is unreadable
    2  wrong number of positional arguments
    3  invalid CSV content (bad header, no records, extra fields, non-integer)
"""

from __future__ import annotations

import csv
import io
import re
import sys
from collections.abc import Sequence
from fractions import Fraction
from typing import TextIO

EXIT_OK = 0
EXIT_UNREADABLE = 1
EXIT_USAGE = 2
EXIT_INVALID = 3

HEADER_NAME = "value"
OUTPUT_HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"
INTEGER_PATTERN = re.compile(r"-?[0-9]+")


class InvalidInput(Exception):
    """Raised when the CSV content violates the specification."""


class UnreadableInput(Exception):
    """Raised when the input file cannot be opened or read."""


def parse_values(lines: Sequence[str]) -> list[int]:
    """Parse CSV lines (header first) into a list of integers.

    Raises InvalidInput for any content that violates the specification.
    """
    try:
        rows = list(csv.reader(lines))
    except csv.Error as exc:
        raise InvalidInput(f"invalid CSV: {exc}") from exc

    if not rows:
        raise InvalidInput("file is empty: missing header")

    header = rows[0]
    if header != [HEADER_NAME]:
        raise InvalidInput(f"header must be exactly '{HEADER_NAME}', got {header!r}")

    values: list[int] = []
    for line_number, row in enumerate(rows[1:], start=2):
        if len(row) != 1:
            raise InvalidInput(
                f"record on line {line_number} must have exactly one field, got {len(row)}"
            )
        text = row[0]
        if not INTEGER_PATTERN.fullmatch(text):
            raise InvalidInput(f"non-integer value on line {line_number}: {text!r}")
        values.append(int(text))

    if not values:
        raise InvalidInput("no data records after the header")
    return values


def round_half_away_from_zero_hundredths(value: Fraction) -> int:
    """Return ``value`` multiplied by 100 and rounded half away from zero."""
    scaled = value * 100
    magnitude = abs(scaled)
    rounded = int(magnitude + Fraction(1, 2))  # floor(|x| + 1/2)
    return -rounded if scaled < 0 else rounded


def format_hundredths(hundredths: int) -> str:
    """Format an integer count of hundredths as a two-decimal string."""
    sign = "-" if hundredths < 0 else ""
    magnitude = abs(hundredths)
    return f"{sign}{magnitude // 100}.{magnitude % 100:02d}"


def median_of(sorted_values: list[int]) -> Fraction:
    count = len(sorted_values)
    middle = count // 2
    if count % 2 == 1:
        return Fraction(sorted_values[middle])
    return Fraction(sorted_values[middle - 1] + sorted_values[middle], 2)


def profile(values: list[int]) -> str:
    """Return the two-line profile output (header and one data row, LF-terminated)."""
    ordered = sorted(values)
    rows = len(values)
    total = sum(values)
    mean = format_hundredths(round_half_away_from_zero_hundredths(Fraction(total, rows)))
    median = format_hundredths(round_half_away_from_zero_hundredths(median_of(ordered)))
    fields = [
        HEADER_NAME,
        "integer",
        str(rows),
        "0",
        str(len(set(values))),
        str(ordered[0]),
        str(ordered[-1]),
        str(total),
        mean,
        median,
    ]
    return f"{OUTPUT_HEADER}\n{','.join(fields)}\n"


def read_lines(path: str) -> list[str]:
    """Read the file as UTF-8 and split it into lines for csv.reader.

    Uses ``io.StringIO(newline="")`` so line endings are recognised without
    altering characters inside quoted fields.
    """
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError as exc:
        raise InvalidInput(f"file is not valid UTF-8: {exc}") from exc
    except OSError as exc:
        raise UnreadableInput(f"cannot read {path!r}: {exc.strerror or exc}") from exc
    return list(io.StringIO(text, newline=""))


def run(argv: Sequence[str], stdout: TextIO, stderr: TextIO) -> int:
    """Execute the tool with ``argv`` (excluding the program name)."""
    if len(argv) != 1:
        print(
            f"usage: csvstat.py FILE (got {len(argv)} arguments)",
            file=stderr,
        )
        return EXIT_USAGE

    try:
        lines = read_lines(argv[0])
        values = parse_values(lines)
    except UnreadableInput as exc:
        print(f"error: {exc}", file=stderr)
        return EXIT_UNREADABLE
    except InvalidInput as exc:
        print(f"error: {exc}", file=stderr)
        return EXIT_INVALID

    stdout.write(profile(values))
    return EXIT_OK


def main() -> int:
    return run(sys.argv[1:], sys.stdout, sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
