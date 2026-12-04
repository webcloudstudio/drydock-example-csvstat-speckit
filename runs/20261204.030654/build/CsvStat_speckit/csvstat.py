"""Print descriptive statistics for a one-column integer CSV file."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Sequence

from check_environment import require_environment


HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"
INTEGER = re.compile(r"-?[0-9]+\Z")


class InvalidInput(ValueError):
    """The file is readable but does not match the supported CSV format."""


def _format_ratio_two_places(numerator: int, denominator: int) -> str:
    """Format a rational number to two places, rounding ties away from zero."""
    negative = numerator < 0
    scaled, remainder = divmod(abs(numerator) * 100, denominator)
    if remainder * 2 >= denominator:
        scaled += 1
    sign = "-" if negative and scaled else ""
    return f"{sign}{scaled // 100}.{scaled % 100:02d}"


def profile(path: str | Path) -> str:
    """Read and validate a CSV file, returning its two-line profile."""
    values: list[int] = []
    try:
        with open(path, "r", encoding="utf-8", newline="") as source:
            reader = csv.reader(source, strict=True)
            try:
                header = next(reader)
            except StopIteration as exc:
                raise InvalidInput("CSV must contain a value header and records") from exc
            if header != ["value"]:
                raise InvalidInput("CSV header must be exactly 'value'")
            for row in reader:
                if len(row) != 1 or INTEGER.fullmatch(row[0]) is None:
                    raise InvalidInput("Each record must contain one integer")
                values.append(int(row[0]))
    except (csv.Error, UnicodeError) as exc:
        raise InvalidInput("Input is not valid UTF-8 CSV") from exc
    if not values:
        raise InvalidInput("CSV must contain at least one integer record")

    ordered = sorted(values)
    count = len(values)
    middle = count // 2
    median_numerator = ordered[middle] if count % 2 else ordered[middle - 1] + ordered[middle]
    median_denominator = 1 if count % 2 else 2
    fields = (
        "value", "integer", str(count), "0", str(len(set(values))),
        str(ordered[0]), str(ordered[-1]), str(sum(values)),
        _format_ratio_two_places(sum(values), count),
        _format_ratio_two_places(median_numerator, median_denominator),
    )
    return HEADER + "\n" + ",".join(fields) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    if not require_environment():
        return 1
    parser = argparse.ArgumentParser(description="Profile a single integer CSV column.")
    parser.add_argument("file", help="path to a UTF-8 CSV file")
    args = parser.parse_args(argv)
    try:
        output = profile(args.file)
    except OSError as exc:
        print(f"Unable to read input file: {exc}", file=sys.stderr)
        return 1
    except InvalidInput as exc:
        print(f"Invalid CSV input: {exc}", file=sys.stderr)
        return 3
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
