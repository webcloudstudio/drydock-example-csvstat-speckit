"""Tests for csvstat (User Story 1: profile an integer column).

CLI tests act on the program through a subprocess, then read back the exit
status, the parsed standard output, and the empty/non-empty standard error.
Unit tests call the public helpers directly and compare returned values.
"""

import csv
import io
import os
import subprocess
import sys

import pytest

import csvstat

ENTRY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "csvstat.py")
HEADER_ROW = ["column", "type", "rows", "nulls", "distinct", "min", "max", "sum", "mean", "median"]


def run_cli(*args, cwd):
    return subprocess.run(
        [sys.executable, ENTRY, *args],
        capture_output=True,
        cwd=str(cwd),
    )


def write_csv(directory, name, text):
    path = directory / name
    path.write_bytes(text.encode("utf-8"))
    return str(path)


def parse_rows(stdout_bytes):
    return list(csv.reader(io.StringIO(stdout_bytes.decode("utf-8"), newline="")))


# --- Acceptance scenarios (CLI end-to-end) ---------------------------------

def test_valid_three_integers_produce_profile_with_exit_zero(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n1\n2\n3\n")
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 0
    assert parse_rows(result.stdout) == [HEADER_ROW, ["value", "integer", "3", "0", "3", "1", "3", "6", "2.00", "2.00"]]
    assert result.stdout.endswith(b"\n")
    assert b"\r" not in result.stdout
    assert result.stderr == b""


def test_no_argument_exits_two_with_empty_stdout_and_diagnostic(tmp_path):
    result = run_cli(cwd=tmp_path)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_non_integer_value_exits_three_with_empty_stdout_and_diagnostic(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n4\n1.5\n")
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


# --- Argument and file handling --------------------------------------------

def test_two_arguments_exit_two(tmp_path):
    a = write_csv(tmp_path, "a.csv", "value\n1\n")
    b = write_csv(tmp_path, "b.csv", "value\n1\n")
    result = run_cli(a, b, cwd=tmp_path)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_missing_file_exits_one_with_empty_stdout(tmp_path):
    result = run_cli(str(tmp_path / "missing.csv"), cwd=tmp_path)
    assert result.returncode == 1
    assert result.stdout == b""
    assert result.stderr != b""


def test_directory_path_exits_one(tmp_path):
    result = run_cli(str(tmp_path), cwd=tmp_path)
    assert result.returncode == 1
    assert result.stdout == b""


# --- Integer membership (FR-002) -------------------------------------------

def test_negative_zero_and_positive_members_are_profiled(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n-5\n0\n42\n")
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 0
    assert parse_rows(result.stdout)[1] == ["value", "integer", "3", "0", "3", "-5", "42", "37", "12.33", "0.00"]


@pytest.mark.parametrize(
    "name, body",
    [
        ("plus", "value\n+3\n"),
        ("leading_space", "value\n 3\n"),
        ("trailing_space", "value\n3 \n"),
        ("decimal", "value\n1.0\n"),
        ("exponent", "value\n1e3\n"),
        ("nbsp", "value\n 3\n"),
    ],
)
def test_non_members_of_integer_pattern_are_rejected(tmp_path, name, body):
    path = write_csv(tmp_path, name + ".csv", body)
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_leading_zeros_are_integers_in_the_pattern(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n007\n")
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 0
    assert parse_rows(result.stdout)[1][:8] == ["value", "integer", "1", "0", "1", "7", "7", "7"]


# --- Structure and error paths ---------------------------------------------

@pytest.mark.parametrize(
    "name, body",
    [
        ("extra_field", "value\n1\n2,3\n"),
        ("wrong_header", "Value\n1\n"),
        ("no_data_records", "value\n"),
        ("empty_file", ""),
        ("blank_record", "value\n1\n\n2\n"),
        ("unterminated_quote", 'value\n"1\n'),
        ("invalid_utf8", None),
    ],
)
def test_invalid_input_exits_three_with_empty_stdout(tmp_path, name, body):
    path = tmp_path / (name + ".csv")
    if body is None:
        path.write_bytes(b"value\n\xff\xfe1\n")
    else:
        path.write_bytes(body.encode("utf-8"))
    result = run_cli(str(path), cwd=tmp_path)
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_quoted_header_is_accepted(tmp_path):
    path = write_csv(tmp_path, "data.csv", '"value"\n5\n')
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 0
    assert parse_rows(result.stdout)[1][:8] == ["value", "integer", "1", "0", "1", "5", "5", "5"]


def test_very_large_integers_are_profiled_exactly(tmp_path):
    digits = "1" + "0" * 5000  # 10**5000, written as text to avoid int->str digit limits
    path = write_csv(tmp_path, "data.csv", f"value\n{digits}\n")
    result = run_cli(path, cwd=tmp_path)
    assert result.returncode == 0
    row = parse_rows(result.stdout)[1]
    assert row[5] == digits and row[6] == digits and row[7] == digits


# --- Unit tests: rounding (FR-004) -----------------------------------------

def test_positive_half_mean_rounds_away_from_zero(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n" + "0\n" * 7 + "1\n")
    result = run_cli(path, cwd=tmp_path)
    assert parse_rows(result.stdout)[1] == ["value", "integer", "8", "0", "2", "0", "1", "1", "0.13", "0.00"]


def test_negative_half_mean_rounds_away_from_zero(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n-1\n" + "0\n" * 7)
    result = run_cli(path, cwd=tmp_path)
    assert parse_rows(result.stdout)[1] == ["value", "integer", "8", "0", "2", "-1", "0", "-1", "-0.13", "0.00"]


@pytest.mark.parametrize(
    "numerator, denominator, expected",
    [
        (5, 2, 3),
        (-5, 2, -3),
        (4, 2, 2),
        (1, 3, 0),
        (2, 3, 1),
        (-1, 3, 0),
        (0, 7, 0),
    ],
)
def test_round_div_half_away_from_zero(numerator, denominator, expected):
    assert csvstat._round_div_half_away(numerator, denominator) == expected


@pytest.mark.parametrize(
    "hundredths, expected",
    [(0, "0.00"), (5, "0.05"), (-5, "-0.05"), (200, "2.00"), (-1233, "-12.33"), (1234, "12.34")],
)
def test_format_hundredths(hundredths, expected):
    assert csvstat._format_hundredths(hundredths) == expected


def test_negative_mean_that_rounds_to_zero_has_no_sign(tmp_path):
    # Mean of -1 over 1000 rows is -0.001, which rounds to 0.00 (never "-0.00").
    path = write_csv(tmp_path, "data.csv", "value\n-1\n" + "0\n" * 999)
    result = run_cli(path, cwd=tmp_path)
    assert parse_rows(result.stdout)[1][8] == "0.00"


# --- Unit tests: median ----------------------------------------------------

@pytest.mark.parametrize(
    "values, expected_median",
    [
        ([1], "1.00"),
        ([3, 1, 2], "2.00"),
        ([1, 2], "1.50"),
        ([1, 2, 3, 4], "2.50"),
        ([-5, 0, 42], "0.00"),
        ([0, 0, 0, 0, 0, 0, 0, 1], "0.00"),
        ([-3, -2], "-2.50"),
    ],
)
def test_median(values, expected_median):
    assert csvstat.profile_values(values)[9] == expected_median


# --- Unit tests: other profile fields --------------------------------------

def test_distinct_counts_unique_integers_not_rows():
    fields = csvstat.profile_values([7, 7, 7, 8])
    assert fields[2] == "4"
    assert fields[4] == "2"


def test_nulls_is_always_zero():
    assert csvstat.profile_values([1, 2])[3] == "0"


def test_single_value_profile():
    assert csvstat.profile_values([9]) == ["value", "integer", "1", "0", "1", "9", "9", "9", "9.00", "9.00"]


def test_profile_of_empty_list_is_rejected():
    with pytest.raises(ValueError):
        csvstat.profile_values([])


# --- Unit tests: reading input ---------------------------------------------

def test_read_values_returns_integers_in_file_order(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n3\n-1\n2\n")
    assert csvstat.read_values(path) == [3, -1, 2]


def test_read_values_missing_file_raises_unreadable(tmp_path):
    with pytest.raises(csvstat.UnreadableInputError):
        csvstat.read_values(str(tmp_path / "nope.csv"))


def test_read_values_bad_record_raises_invalid(tmp_path):
    path = write_csv(tmp_path, "data.csv", "value\n1.5\n")
    with pytest.raises(csvstat.InvalidInputError):
        csvstat.read_values(path)


def test_main_with_wrong_argument_count_returns_usage_code(tmp_path, capsys):
    assert csvstat.main([]) == csvstat.EXIT_USAGE
    assert csvstat.main(["a", "b"]) == csvstat.EXIT_USAGE
    assert capsys.readouterr().out == ""
