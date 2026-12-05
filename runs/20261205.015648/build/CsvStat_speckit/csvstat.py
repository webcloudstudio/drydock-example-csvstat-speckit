"""csvstat: profile a single-column CSV file of integers.

Usage: python csvstat.py FILE

Reads a UTF-8 CSV file whose only column is named ``value`` and whose data
records are integers matching ``-?[0-9]+``. Writes a one-row profile (with a
header row) to standard output using LF line endings.

Exit codes:
  0  profile written
  1  file unreadable
  2  missing or extra argument
  3  invalid CSV, wrong header, no data records, extra fields, or non-integer value
"""

from __future__ import annotations

import csv
import io
import re
import sys

EXIT_OK = 0
EXIT_UNREADABLE = 1
EXIT_USAGE = 2
EXIT_INVALID = 3

EXPECTED_HEADER = ["value"]
OUTPUT_HEADER = [
    "column",
    "type",
    "rows",
    "nulls",
    "distinct",
    "min",
    "max",
    "sum",
    "mean",
    "median",
]
INTEGER_PATTERN = re.compile(r"-?[0-9]+")


class UnreadableInputError(Exception):
    """The input file could not be opened or read."""


class InvalidInputError(Exception):
    """The input file is not a valid single-column integer CSV."""


def read_values(path: str) -> list[int]:
    """Return the integer values of the data records in the CSV file at ``path``."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
    except OSError as exc:
        raise UnreadableInputError(f"cannot read '{path}': {exc.strerror or exc}") from exc
    except UnicodeDecodeError as exc:
        raise InvalidInputError(f"file is not valid UTF-8: {exc}") from exc
    except csv.Error as exc:
        raise InvalidInputError(f"invalid CSV: {exc}") from exc

    if not rows or rows[0] != EXPECTED_HEADER:
        raise InvalidInputError("header must be exactly one column named 'value'")

    values: list[int] = []
    for record_number, row in enumerate(rows[1:], start=2):
        if len(row) != 1:
            raise InvalidInputError(
                f"record {record_number}: expected exactly one field, found {len(row)}"
            )
        field = row[0]
        if INTEGER_PATTERN.fullmatch(field) is None:
            raise InvalidInputError(f"record {record_number}: not an integer: {field!r}")
        values.append(int(field))

    if not values:
        raise InvalidInputError("no data records after the header")
    return values


def _round_div_half_away(numerator: int, denominator: int) -> int:
    """Divide and round to the nearest integer, ties rounding away from zero.

    ``denominator`` must be positive.
    """
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    sign = -1 if numerator < 0 else 1
    quotient, remainder = divmod(abs(numerator), denominator)
    if 2 * remainder >= denominator:
        quotient += 1
    return sign * quotient


def _format_hundredths(hundredths: int) -> str:
    """Format an integer count of hundredths as a decimal with two places."""
    sign = "-" if hundredths < 0 else ""
    magnitude = abs(hundredths)
    return f"{sign}{magnitude // 100}.{magnitude % 100:02d}"


def profile_values(values: list[int]) -> list[str]:
    """Return the profile fields for a non-empty list of integers."""
    if not values:
        raise ValueError("cannot profile an empty list")
    ordered = sorted(values)
    count = len(ordered)
    total = sum(ordered)

    mean_hundredths = _round_div_half_away(total * 100, count)

    middle = count // 2
    if count % 2 == 1:
        median_hundredths = ordered[middle] * 100
    else:
        median_hundredths = _round_div_half_away(
            (ordered[middle - 1] + ordered[middle]) * 100, 2
        )

    return [
        "value",
        "integer",
        str(count),
        "0",
        str(len(set(ordered))),
        str(ordered[0]),
        str(ordered[-1]),
        str(total),
        _format_hundredths(mean_hundredths),
        _format_hundredths(median_hundredths),
    ]


def render_profile(values: list[int]) -> str:
    """Render the full profile output (header line and data line, LF endings)."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(OUTPUT_HEADER)
    writer.writerow(profile_values(values))
    return buffer.getvalue()


def _fail(message: str) -> None:
    sys.stderr.write(f"csvstat: error: {message}\n")
    sys.stderr.flush()


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)

    if len(args) != 1:
        _fail("expected exactly one argument: python csvstat.py FILE")
        return EXIT_USAGE

    try:
        values = read_values(args[0])
    except UnreadableInputError as exc:
        _fail(str(exc))
        return EXIT_UNREADABLE
    except InvalidInputError as exc:
        _fail(str(exc))
        return EXIT_INVALID

    sys.stdout.buffer.write(render_profile(values).encode("utf-8"))
    sys.stdout.buffer.flush()
    return EXIT_OK


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        # Integers of any length are valid per FR-002; lift the default str/int digit cap.
        sys.set_int_max_str_digits(0)
    sys.exit(main())
