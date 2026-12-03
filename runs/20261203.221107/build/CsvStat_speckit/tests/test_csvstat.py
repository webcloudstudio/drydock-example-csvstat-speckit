"""Tests for the csvstat integer profile command.

CLI tests run ``csvstat.py`` as a child process and read back its exit status,
standard output and standard error. Helper tests call the importable functions.
"""

from __future__ import annotations

import io
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

import csvstat

APP_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = APP_ROOT / "csvstat.py"
HEADER = "column,type,rows,nulls,distinct,min,max,sum,mean,median\n"


def run_cli(*args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        cwd=APP_ROOT,
    )


def write_csv(tmp_path: Path, content: str, name: str = "data.csv") -> Path:
    path = tmp_path / name
    path.write_bytes(content.encode("utf-8"))
    return path


def profile_row(tmp_path: Path, content: str) -> str:
    """Run the CLI on ``content`` and return the data row of a successful profile."""
    result = run_cli(str(write_csv(tmp_path, content)))
    assert result.returncode == 0, result.stderr
    lines = result.stdout.decode("utf-8").split("\n")
    assert lines[0] + "\n" == HEADER
    return lines[1]


# --- User Story 1: profile an integer column -----------------------------------


def test_profile_of_one_two_three_matches_specified_output(tmp_path: Path) -> None:
    result = run_cli(str(write_csv(tmp_path, "value\n1\n2\n3\n")))

    assert result.stdout == (HEADER + "value,integer,3,0,3,1,3,6,2.00,2.00\n").encode("utf-8")
    assert result.stderr == b""
    assert result.returncode == 0


def test_output_ends_with_single_lf_and_has_no_carriage_return(tmp_path: Path) -> None:
    result = run_cli(str(write_csv(tmp_path, "value\r\n4\r\n")))

    assert result.returncode == 0
    assert result.stdout.endswith(b"\n")
    assert not result.stdout.endswith(b"\n\n")
    assert b"\r" not in result.stdout


def test_crlf_line_endings_in_input_are_accepted(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\r\n1\r\n2\r\n") == "value,integer,2,0,2,1,2,3,1.50,1.50"


def test_negative_integers_are_accepted(tmp_path: Path) -> None:
    result = run_cli(str(write_csv(tmp_path, "value\n-5\n")))

    assert result.returncode == 0
    assert result.stdout == (HEADER + "value,integer,1,0,1,-5,-5,-5,-5.00,-5.00\n").encode("utf-8")


def test_single_record_profile(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n7\n") == "value,integer,1,0,1,7,7,7,7.00,7.00"


def test_duplicate_values_count_distinct_once(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n2\n2\n2\n5\n") == "value,integer,4,0,2,2,5,11,2.75,2.00"


def test_values_are_sorted_for_min_max_and_median(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n10\n-3\n4\n") == "value,integer,3,0,3,-3,10,11,3.67,4.00"


def test_even_count_median_is_mean_of_middle_pair(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n1\n2\n3\n4\n") == "value,integer,4,0,4,1,4,10,2.50,2.50"


def test_large_integers_are_printed_in_full_base_ten(tmp_path: Path) -> None:
    big = 10**30
    assert profile_row(tmp_path, f"value\n{big}\n{big}\n") == (
        f"value,integer,2,0,1,{big},{big},{2 * big},{big}.00,{big}.00"
    )


def test_leading_zeros_are_parsed_as_base_ten(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n007\n") == "value,integer,1,0,1,7,7,7,7.00,7.00"


def test_negative_zero_is_zero(tmp_path: Path) -> None:
    assert profile_row(tmp_path, "value\n-0\n0\n") == "value,integer,2,0,1,0,0,0,0.00,0.00"


# --- FR-004 rounding -----------------------------------------------------------


@pytest.mark.parametrize(
    ("numerator", "denominator", "expected"),
    [
        (1, 3, 33),   # 0.333... -> 0.33
        (2, 3, 67),   # 0.666... -> 0.67
        (1, 8, 13),   # 0.125 exact tie -> 0.13 (away from zero)
        (5, 2, 250),  # 2.5 -> 2.50 exact
        (-1, 8, -13), # -0.125 tie -> -0.13 (away from zero)
        (-1, 200, -1),# -0.005 tie -> -0.01
        (1, 200, 1),  # 0.005 tie -> 0.01
        (-1, 1000, 0),# -0.001 -> 0.00
    ],
)
def test_round_half_away_from_zero_hundredths(numerator: int, denominator: int, expected: int) -> None:
    assert csvstat.round_half_away_from_zero_hundredths(Fraction(numerator, denominator)) == expected


def test_mean_tie_rounds_away_from_zero_end_to_end(tmp_path: Path) -> None:
    # Sum 1, rows 8 -> mean 0.125 -> 0.13
    assert profile_row(tmp_path, "value\n1\n0\n0\n0\n0\n0\n0\n0\n") == (
        "value,integer,8,0,2,0,1,1,0.13,0.00"
    )


def test_negative_mean_tie_rounds_away_from_zero_end_to_end(tmp_path: Path) -> None:
    # Sum -1, rows 8 -> mean -0.125 -> -0.13
    assert profile_row(tmp_path, "value\n-1\n0\n0\n0\n0\n0\n0\n0\n") == (
        "value,integer,8,0,2,-1,0,-1,-0.13,0.00"
    )


def test_even_count_median_uses_middle_pair_not_upper_value(tmp_path: Path) -> None:
    # Sorted [0, 0, 0, 1]: middle pair is (0, 0) -> median 0.00; mean 1/4 -> 0.25
    assert profile_row(tmp_path, "value\n0\n0\n0\n1\n") == "value,integer,4,0,2,0,1,1,0.25,0.00"


def test_format_hundredths_pads_and_signs() -> None:
    assert csvstat.format_hundredths(0) == "0.00"
    assert csvstat.format_hundredths(5) == "0.05"
    assert csvstat.format_hundredths(250) == "2.50"
    assert csvstat.format_hundredths(-5) == "-0.05"
    assert csvstat.format_hundredths(-1250) == "-12.50"


def test_median_of_odd_and_even_counts() -> None:
    assert csvstat.median_of([1]) == Fraction(1)
    assert csvstat.median_of([1, 2, 3]) == Fraction(2)
    assert csvstat.median_of([1, 2]) == Fraction(3, 2)
    assert csvstat.median_of([1, 2, 3, 4]) == Fraction(5, 2)


# --- FR-001 / FR-005 argument handling -----------------------------------------


def test_missing_argument_exits_2_with_empty_stdout() -> None:
    result = run_cli()

    assert result.returncode == 2
    assert result.stdout == b""


def test_extra_arguments_exit_2_with_empty_stdout(tmp_path: Path) -> None:
    first = write_csv(tmp_path, "value\n1\n", "a.csv")
    second = write_csv(tmp_path, "value\n1\n", "b.csv")

    result = run_cli(str(first), str(second))

    assert result.returncode == 2
    assert result.stdout == b""


def test_diagnostics_go_to_stderr_not_stdout() -> None:
    result = run_cli()

    assert result.stdout == b""
    assert result.stderr != b""


# --- FR-005 unreadable input ---------------------------------------------------


def test_nonexistent_file_exits_1_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli(str(tmp_path / "does-not-exist.csv"))

    assert result.returncode == 1
    assert result.stdout == b""


def test_directory_path_exits_1_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli(str(tmp_path))

    assert result.returncode == 1
    assert result.stdout == b""


# --- FR-005 invalid content exits 3 --------------------------------------------


@pytest.mark.parametrize(
    "content",
    [
        "value\n1\n1.5\n",          # non-integer
        "value\n",                  # no data records
        "",                         # empty file, no header
        "value\n1,2\n",             # extra field
        "value\n\n",                # blank record (zero fields for a single column)
        "column\n1\n",              # incorrect header
        "value,other\n1,2\n",       # header with extra column
        "Value\n1\n",               # header is case sensitive
        "value\n \n",               # whitespace only is not an integer
        "value\n1 \n",              # trailing whitespace is not an integer
        "value\n+1\n",              # explicit plus sign is not in -?[0-9]+
        "value\n٣\n",          # Arabic-Indic digit three
        "value\n1e3\n",             # scientific notation
        'value\n"1\n',              # unterminated quote -> csv.Error or record
    ],
)
def test_invalid_content_exits_3_with_empty_stdout(tmp_path: Path, content: str) -> None:
    result = run_cli(str(write_csv(tmp_path, content)))

    assert result.returncode == 3
    assert result.stdout == b""


def test_non_utf8_file_exits_3_with_empty_stdout(tmp_path: Path) -> None:
    path = tmp_path / "latin1.csv"
    path.write_bytes("value\n\xe9\n".encode("latin-1"))

    result = run_cli(str(path))

    assert result.returncode == 3
    assert result.stdout == b""


def test_diagnostic_for_invalid_content_is_written_to_stderr(tmp_path: Path) -> None:
    result = run_cli(str(write_csv(tmp_path, "value\n1.5\n")))

    assert result.stdout == b""
    assert result.stderr != b""


# --- Importable helpers as public behavior ------------------------------------


def test_parse_values_returns_integers_in_order() -> None:
    assert csvstat.parse_values(["value\n", "3\n", "-1\n"]) == [3, -1]


def test_parse_values_rejects_header_only() -> None:
    with pytest.raises(csvstat.InvalidInput):
        csvstat.parse_values(["value\n"])


def test_run_writes_profile_to_given_stream(tmp_path: Path) -> None:
    out = io.StringIO()
    err = io.StringIO()

    code = csvstat.run([str(write_csv(tmp_path, "value\n1\n2\n3\n"))], out, err)

    assert code == 0
    assert out.getvalue() == HEADER + "value,integer,3,0,3,1,3,6,2.00,2.00\n"
    assert err.getvalue() == ""


def test_run_with_wrong_argument_count_writes_nothing_to_stdout() -> None:
    out = io.StringIO()
    err = io.StringIO()

    code = csvstat.run([], out, err)

    assert code == 2
    assert out.getvalue() == ""
