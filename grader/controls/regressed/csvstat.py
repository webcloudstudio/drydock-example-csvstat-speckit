"""Control implementation (regressed: R01 breaks default bytes). Hand-authored; never admitted as build input."""
import csv
import io
import re
import sys
from decimal import ROUND_HALF_UP, Decimal

HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median"
RANGE = True


def fmt(value: Decimal) -> str:
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def main(argv):
    show_range = True  # regression: range column leaks into default output
    args = [a for a in argv if not (RANGE and a == "--range")]
    if len(args) != 1 or args[0].startswith("--"):
        print("usage: csvstat.py [--range] FILE", file=sys.stderr)
        return 2
    try:
        with open(args[0], "rb") as handle:
            text = handle.read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1 if isinstance(exc, OSError) else 3
    rows = list(csv.reader(io.StringIO(text, newline="")))
    if not rows or rows[0] != ["value"] or len(rows) < 2:
        print("error: invalid input", file=sys.stderr)
        return 3
    values = []
    for row in rows[1:]:
        if len(row) != 1 or not re.fullmatch(r"-?[0-9]+", row[0]):
            print("error: invalid record", file=sys.stderr)
            return 3
        values.append(int(row[0]))
    values.sort()
    n = len(values)
    mid = n // 2
    median = Decimal(values[mid]) if n % 2 else Decimal(values[mid - 1] + values[mid]) / 2
    fields = ["value", "integer", n, 0, len(set(values)), values[0], values[-1], sum(values),
              fmt(Decimal(sum(values)) / n), fmt(median)]
    header = HEADER
    if show_range:
        header += ",range"
        fields.append(values[-1] - values[0])
    sys.stdout.buffer.write((header + "\n" + ",".join(map(str, fields)) + "\n").encode())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
