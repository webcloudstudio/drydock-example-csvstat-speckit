"""csvstat: profile a single-column CSV file of integers.

Usage: python csvstat.py FILE

Exit codes:
  0  success; profile written to standard output
  1  file unreadable
  2  wrong number of arguments
  3  invalid input (CSV syntax, header, no records, extra fields, non-integer)
"""

from __future__ import annotations

import csv
import io
import re
import sys
from fractions import Fraction

EXIT_OK = 0
EXIT_UNREADABLE = 1
EXIT_USAGE = 2
EXIT_INVALID = 3

HEADER_NAME = "value"
OUTPUT_HEADER = ["column", "type", "rows", "nulls", "distinct", "min", "max", "sum", "mean", "median"]
INTEGER_PATTERN = re.compile(r"-?[0-9]+")


class InvalidInput(Exception):
    """Raised when the CSV content violates the specification."""


class Profile:
    """Integer column profile. Numerical fields are exact integers or Fractions."""

    def __init__(self, rows: int, distinct: int, minimum: int, maximum: int,
                 total: int, mean: Fraction, median: Fraction) -> None:
        self.rows = rows
        self.distinct = distinct
        self.minimum = minimum
        self.maximum = maximum
        self.total = total
        self.mean = mean
        self.median = median


class Diagnostic(Exception):
    """Carries an exit code and a message for stderr."""

    def __init__(self, code: int, message: str) -> None:
        self.code = code
        self.message = message


def parse_values(text: str) -> list[int]:
    """Parse CSV text with header `value` and one or more integer records."""
    try:
        records = list(csv.reader(io.StringIO(text, newline="")))
    except csv.Error as exc:
        raise InvalidInput(f"invalid CSV: {exc}") from exc

    if not records:
        raise InvalidInput("missing header")
    header = records[0]
    if header != [HEADER_NAME]:
        raise InvalidInput(f"header must be exactly one column named '{HEADER_NAME}'")
    data = records[1:]
    if not data:
        raise InvalidInput("no data records")

    values: list[int] = []
    for line_no, record in enumerate(data, start=2):
        if len(record) != 1:
            raise InvalidInput(f"line {line_no}: expected exactly one field, found {len(record)}")
        field = record[0]
        if not INTEGER_PATTERN.fullmatch(field):
            raise InvalidInput(f"line {line_no}: not an integer: {field!r}")
        values.append(int(field))
    return values


def round_half_away(value: Fraction) -> Fraction:
    """Round to two decimal places, halves away from zero, returning the scaled integer as Fraction."""
    scaled = abs(value) * 100
    rounded = int(scaled + Fraction(1, 2))
    return Fraction(rounded if value >= 0 else -rounded, 100)


def format_two_places(value: Fraction) -> str:
    """Format a Fraction as X.XX, rounding half away from zero, never printing -0.00."""
    rounded = round_half_away(value)
    if rounded == 0:
        return "0.00"
    sign = "-" if rounded < 0 else ""
    scaled = int(abs(rounded) * 100)
    return f"{sign}{scaled // 100}.{scaled % 100:02d}"


def build_profile(values: list[int]) -> Profile:
    """Compute the profile for a non-empty list of integers."""
    if not values:
        raise InvalidInput("no data records")
    ordered = sorted(values)
    count = len(ordered)
    total = sum(ordered)
    if count % 2 == 1:
        median = Fraction(ordered[count // 2])
    else:
        median = Fraction(ordered[count // 2 - 1] + ordered[count // 2], 2)
    return Profile(
        rows=count,
        distinct=len(set(ordered)),
        minimum=ordered[0],
        maximum=ordered[-1],
        total=total,
        mean=Fraction(total, count),
        median=median,
    )


def render(profile: Profile) -> str:
    """Render the profile as the exact two-line CSV output with LF endings."""
    row = [
        HEADER_NAME,
        "integer",
        str(profile.rows),
        "0",
        str(profile.distinct),
        str(profile.minimum),
        str(profile.maximum),
        str(profile.total),
        format_two_places(profile.mean),
        format_two_places(profile.median),
    ]
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(OUTPUT_HEADER)
    writer.writerow(row)
    return buffer.getvalue()


def profile_file(path: str) -> str:
    """Read the file at path and return the rendered profile. Raises Diagnostic on failure."""
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise Diagnostic(EXIT_UNREADABLE, f"cannot read {path!r}: {exc.strerror or exc}") from exc

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise Diagnostic(EXIT_INVALID, f"invalid CSV: file is not valid UTF-8: {exc}") from exc

    try:
        values = parse_values(text)
    except InvalidInput as exc:
        raise Diagnostic(EXIT_INVALID, f"invalid input: {exc}") from exc
    return render(build_profile(values))


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        sys.stderr.write("usage: csvstat.py FILE\n")
        return EXIT_USAGE
    try:
        output = profile_file(args[0])
    except Diagnostic as diag:
        sys.stderr.write(f"csvstat: {diag.message}\n")
        return diag.code
    sys.stdout.write(output)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
