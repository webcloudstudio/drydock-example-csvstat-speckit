"""Tests for csvstat.py: act on the CLI, read the result back, compare to expected."""

from __future__ import annotations

import csv
import io
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_ROOT))

import csvstat  # noqa: E402

CLI = APP_ROOT / "csvstat.py"
HEADER_LINE = "column,type,rows,nulls,distinct,min,max,sum,mean,median"


def run_cli(*args: str | Path) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True)


def write_csv(tmp_path: Path, content: bytes, name: str = "in.csv") -> Path:
    path = tmp_path / name
    path.write_bytes(content)
    return path


def parse_output(stdout: bytes) -> list[list[str]]:
    rows = list(csv.reader(io.StringIO(stdout.decode("utf-8"), newline="")))
    return rows


def profile_row(tmp_path: Path, content: bytes) -> list[str]:
    result = run_cli(write_csv(tmp_path, content))
    assert result.returncode == 0
    rows = parse_output(result.stdout)
    assert len(rows) == 2
    return rows[1]


# --- Acceptance scenarios ----------------------------------------------------

def test_s1_valid_three_rows_exact_output(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n1\n2\n3\n"))
    assert result.returncode == 0
    assert result.stderr == b""
    assert result.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    )


def test_s2_no_argument_exits_2_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli()
    assert result.returncode == 2
    assert result.stdout == b""
    assert len(result.stderr) > 0


def test_s3_non_integer_exits_3_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n4\n1.5\n"))
    assert result.returncode == 3
    assert result.stdout == b""
    assert len(result.stderr) > 0


# --- Acceptance: rounding, precision, integer set, arguments, errors, output ---

def test_rounding_mean_half_away_from_zero(tmp_path: Path) -> None:
    pos = profile_row(tmp_path, b"value\n1\n0\n0\n0\n0\n0\n0\n0\n")
    assert pos[8] == "0.13"
    assert pos[9] == "0.00"

    neg = profile_row(tmp_path, b"value\n-1\n0\n0\n0\n0\n0\n0\n0\n")
    assert neg[8] == "-0.13"
    assert neg[9] == "0.00"


def test_two_decimal_places_for_median_and_mean(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b"value\n1\n2\n")
    assert row[8] == "1.50"
    assert row[9] == "1.50"

    row = profile_row(tmp_path, b"value\n1\n2\n2\n")
    assert row[8] == "1.67"
    assert row[9] == "2.00"


def test_signed_integers_and_zero_accepted(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n-5\n0\n"))
    assert result.returncode == 0
    assert result.stderr == b""
    row = parse_output(result.stdout)[1]
    assert row[5] == "-5"
    assert row[6] == "0"


@pytest.mark.parametrize("value", ["+1", " 1", " 1", "١", "1-", "--1"])
def test_values_outside_integer_pattern_rejected(tmp_path: Path, value: str) -> None:
    result = run_cli(write_csv(tmp_path, ("value\n" + value + "\n").encode("utf-8")))
    assert result.returncode == 3
    assert result.stdout == b""


def test_two_arguments_exit_2(tmp_path: Path) -> None:
    a = write_csv(tmp_path, b"value\n1\n", "a.csv")
    b = write_csv(tmp_path, b"value\n1\n", "b.csv")
    result = run_cli(a, b)
    assert result.returncode == 2
    assert result.stdout == b""
    assert len(result.stderr) > 0


def test_missing_file_exits_1_not_2(tmp_path: Path) -> None:
    result = run_cli(tmp_path / "does-not-exist.csv")
    assert result.returncode == 1
    assert result.stdout == b""
    assert len(result.stderr) > 0


@pytest.mark.parametrize("content", [b"amount\n1\n", b"Value\n1\n", b"value\n", b"value\n1,2\n"])
def test_structure_errors_exit_3(tmp_path: Path, content: bytes) -> None:
    result = run_cli(write_csv(tmp_path, content))
    assert result.returncode == 3
    assert result.stdout == b""
    assert len(result.stderr) > 0


def test_distinct_counts_repeated_values_once(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b"value\n1\n1\n2\n")
    assert row[2] == "3"
    assert row[3] == "0"
    assert row[4] == "2"


def test_large_integer_is_exact(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b"value\n9007199254740993\n")
    assert row[5] == "9007199254740993"
    assert row[6] == "9007199254740993"
    assert row[7] == "9007199254740993"


def test_output_uses_lf_only_and_single_trailing_newline(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n1\n2\n3\n"))
    assert result.returncode == 0
    assert b"\r" not in result.stdout
    assert result.stdout.endswith(b"\n")
    assert not result.stdout.endswith(b"\n\n")


# --- Finer coverage: boundaries and error paths ------------------------------

def test_single_value_profile(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b"value\n7\n")
    assert row == ["value", "integer", "1", "0", "1", "7", "7", "7", "7.00", "7.00"]


def test_header_only_with_no_trailing_newline_is_no_records(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value"))
    assert result.returncode == 3
    assert result.stdout == b""


def test_empty_file_exits_3(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b""))
    assert result.returncode == 3
    assert result.stdout == b""


def test_blank_data_line_exits_3(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n1\n\n2\n"))
    assert result.returncode == 3
    assert result.stdout == b""


def test_quoted_integer_is_accepted(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b'value\n"5"\n')
    assert row[5] == "5"


def test_unterminated_quote_exits_3(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b'value\n"1\n'))
    assert result.returncode == 3
    assert result.stdout == b""


def test_invalid_utf8_exits_3(tmp_path: Path) -> None:
    result = run_cli(write_csv(tmp_path, b"value\n\xff\n"))
    assert result.returncode == 3
    assert result.stdout == b""


def test_directory_path_exits_1(tmp_path: Path) -> None:
    result = run_cli(tmp_path)
    assert result.returncode == 1
    assert result.stdout == b""


def test_no_arguments_has_usage_on_stderr_only(tmp_path: Path) -> None:
    result = run_cli()
    assert result.returncode == 2
    assert result.stdout == b""


def test_median_odd_count_uses_middle_value(tmp_path: Path) -> None:
    row = profile_row(tmp_path, b"value\n9\n1\n5\n")
    assert row[9] == "5.00"


def test_negative_mean_rounding_never_prints_negative_zero() -> None:
    assert csvstat.format_two_places(Fraction(-1, 1000)) == "0.00"
    assert csvstat.format_two_places(Fraction(0)) == "0.00"


# --- Unit tests for helpers ---------------------------------------------------

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (Fraction(1, 8), "0.13"),
        (Fraction(-1, 8), "-0.13"),
        (Fraction(5, 2), "2.50"),
        (Fraction(1, 3), "0.33"),
        (Fraction(2, 3), "0.67"),
        (Fraction(-2, 3), "-0.67"),
        (Fraction(3), "3.00"),
        (Fraction(-3, 2), "-1.50"),
        (Fraction(1, 200), "0.01"),
        (Fraction(-1, 200), "-0.01"),
    ],
)
def test_format_two_places(value: Fraction, expected: str) -> None:
    assert csvstat.format_two_places(value) == expected


def test_build_profile_even_count_median() -> None:
    profile = csvstat.build_profile([4, 1, 3, 2])
    assert profile.median == Fraction(5, 2)
    assert profile.rows == 4
    assert profile.minimum == 1
    assert profile.maximum == 4
    assert profile.total == 10


def test_build_profile_rejects_empty_list() -> None:
    with pytest.raises(csvstat.InvalidInput):
        csvstat.build_profile([])


def test_parse_values_returns_integers() -> None:
    assert csvstat.parse_values("value\n-1\n0\n12\n") == [-1, 0, 12]


def test_parse_values_rejects_wrong_header() -> None:
    with pytest.raises(csvstat.InvalidInput):
        csvstat.parse_values("value,extra\n1,2\n")


def test_render_matches_spec_header() -> None:
    output = csvstat.render(csvstat.build_profile([1, 2, 3]))
    assert output.splitlines()[0] == HEADER_LINE
    assert output == HEADER_LINE + "\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n"
