"""Profile a single integer column in a CSV file."""

import argparse
import csv
import sys
from pathlib import Path


HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"


class InvalidCsv(ValueError):
    """Raised when the input does not match the supported CSV shape."""


def _format_ratio(numerator: int, denominator: int) -> str:
    """Format a rational number to two places, rounding ties away from zero."""
    sign = "-" if numerator < 0 else ""
    scaled, remainder = divmod(abs(numerator) * 100, denominator)
    if remainder * 2 >= denominator:
        scaled += 1
    return f"{sign}{scaled // 100}.{scaled % 100:02d}"


def profile(path: Path) -> str:
    """Return the two-line CSV profile for *path*."""
    try:
        stream = path.open("r", encoding="utf-8", newline="")
    except OSError:
        raise
    with stream:
        try:
            reader = csv.reader(stream, strict=True)
            if next(reader, None) != ["value"]:
                raise InvalidCsv("expected a single 'value' column")
            values: list[int] = []
            for row in reader:
                if len(row) != 1 or not row[0] or not row[0].isascii() or not row[0].lstrip("-").isdigit() or row[0].startswith("--"):
                    raise InvalidCsv("records must contain one integer")
                values.append(int(row[0]))
        except (csv.Error, UnicodeError) as exc:
            raise InvalidCsv("invalid CSV input") from exc
    if not values:
        raise InvalidCsv("at least one integer record is required")

    ordered = sorted(values)
    count = len(values)
    middle = count // 2
    if count % 2:
        median_numerator, median_denominator = ordered[middle], 1
    else:
        median_numerator = ordered[middle - 1] + ordered[middle]
        median_denominator = 2
    total = sum(values)
    mean = _format_ratio(total, count)
    median = _format_ratio(median_numerator, median_denominator)
    row = f"value,integer,{count},0,{len(set(values))},{ordered[0]},{ordered[-1]},{total},{mean},{median}"
    return f"{HEADER}\n{row}\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Profile a one-column integer CSV file")
    parser.add_argument("file", type=Path)
    args = parser.parse_args(argv)
    try:
        output = profile(args.file)
    except OSError as exc:
        print(f"csvstat: cannot read file: {exc}", file=sys.stderr)
        return 1
    except InvalidCsv as exc:
        print(f"csvstat: invalid input: {exc}", file=sys.stderr)
        return 3
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
