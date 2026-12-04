"""Profile a single integer column from a CSV file."""

import csv
import re
import sys
from pathlib import Path


_INTEGER = re.compile(r"-?[0-9]+\Z")
_OUTPUT_HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"


class InvalidInput(Exception):
    """The file is readable but does not match the supported CSV format."""


def _fixed_two(numerator: int, denominator: int = 1) -> str:
    """Format a rational number to cents, rounding ties away from zero."""
    sign = "-" if numerator < 0 else ""
    cents, remainder = divmod(abs(numerator) * 100, denominator)
    if remainder * 2 >= denominator:
        cents += 1
    return f"{sign}{cents // 100}.{cents % 100:02d}"


def _read_values(path: Path) -> list[int]:
    try:
        with path.open("r", encoding="utf-8", newline="") as stream:
            reader = csv.reader(stream, strict=True)
            if next(reader, None) != ["value"]:
                raise InvalidInput("expected a single 'value' header")
            values: list[int] = []
            for row in reader:
                if len(row) != 1 or _INTEGER.fullmatch(row[0]) is None:
                    raise InvalidInput("expected one integer value per record")
                values.append(int(row[0]))
    except (csv.Error, UnicodeError) as exc:
        raise InvalidInput("invalid CSV input") from exc
    if not values:
        raise InvalidInput("expected at least one data record")
    return values


def _profile(values: list[int]) -> str:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        median = _fixed_two(ordered[middle])
    else:
        median = _fixed_two(ordered[middle - 1] + ordered[middle], 2)
    mean = _fixed_two(sum(values), len(values))
    row = ",".join(
        (
            "value",
            "integer",
            str(len(values)),
            "0",
            str(len(set(values))),
            str(min(values)),
            str(max(values)),
            str(sum(values)),
            mean,
            median,
        )
    )
    return f"{_OUTPUT_HEADER}\n{row}\n"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: csvstat.py FILE", file=sys.stderr)
        return 2
    try:
        values = _read_values(Path(args[0]))
    except OSError as exc:
        print(f"csvstat.py: cannot read file: {exc}", file=sys.stderr)
        return 1
    except InvalidInput as exc:
        print(f"csvstat.py: invalid input: {exc}", file=sys.stderr)
        return 3
    sys.stdout.write(_profile(values))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
