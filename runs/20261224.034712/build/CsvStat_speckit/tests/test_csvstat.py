"""Behavioral tests for csvstat.py.

Each test runs the CLI as a subprocess in an isolated temporary directory and
checks the exit status and the exact bytes written to standard output.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ENTRY = Path(__file__).resolve().parent.parent / "csvstat.py"
HEADER = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"


def run_cli(cwd: Path, *args: str | bytes) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(ENTRY), *args],
        cwd=cwd,
        capture_output=True,
    )


def write_csv(directory: Path, body: bytes, name: str = "data.csv") -> str:
    path = directory / name
    path.write_bytes(body)
    return name


def expected_row(*fields: str) -> bytes:
    return HEADER + (",".join(fields) + "\n").encode("utf-8")


# --- Acceptance scenarios (spec US1) ---------------------------------------

def test_valid_integers_produce_profile_and_exit_zero(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n1\n2\n3\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    assert result.stderr == b""


def test_no_argument_exits_2_with_empty_stdout(tmp_path: Path) -> None:
    result = run_cli(tmp_path)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_non_integer_value_exits_3_with_empty_stdout(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n4\n1.5\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


# --- Argument handling ------------------------------------------------------

def test_two_arguments_exit_2(tmp_path: Path) -> None:
    write_csv(tmp_path, b"value\n1\n", "a.csv")
    write_csv(tmp_path, b"value\n1\n", "b.csv")
    result = run_cli(tmp_path, "a.csv", "b.csv")
    assert result.returncode == 2
    assert result.stdout == b""


def test_missing_file_exits_1(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "missing.csv")
    assert result.returncode == 1
    assert result.stdout == b""


def test_directory_argument_exits_1(tmp_path: Path) -> None:
    (tmp_path / "subdir").mkdir()
    result = run_cli(tmp_path, "subdir")
    assert result.returncode == 1
    assert result.stdout == b""


# --- Value parsing ----------------------------------------------------------

def test_negative_integers_are_accepted(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n-2\n3\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,2,0,2,-2,3,1,0.50,0.50\n"


def test_negative_zero_is_an_integer(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n-0\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,1,0,1,0,0,0,0.00,0.00\n"


def test_leading_plus_sign_is_rejected(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n+1\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_non_breaking_space_is_rejected(tmp_path: Path) -> None:
    name = write_csv(tmp_path, "value\n1\u00a0\n".encode("utf-8"))
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_leading_zeros_are_accepted_as_base_ten(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n007\n010\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,2,0,2,7,10,17,8.50,8.50\n"


def test_very_large_integers_are_exact(tmp_path: Path) -> None:
    big = 10**30
    name = write_csv(tmp_path, f"value\n{big}\n{big}\n".encode())
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + (
        f"value,integer,2,0,1,{big},{big},{2 * big},{big}.00,{big}.00\n"
    ).encode()


def test_quoted_integer_field_is_accepted(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b'value\n"5"\n')
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,1,0,1,5,5,5,5.00,5.00\n"


def test_crlf_line_endings_are_accepted(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\r\n1\r\n2\r\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,2,0,2,1,2,3,1.50,1.50\n"


def test_missing_final_newline_is_accepted(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n4\n9")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,2,0,2,4,9,13,6.50,6.50\n"


def test_duplicate_values_count_once_in_distinct(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n5\n5\n5\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,3,0,1,5,5,15,5.00,5.00\n"


def test_single_record_profile(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n42\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,1,0,1,42,42,42,42.00,42.00\n"


def test_median_of_even_count_averages_middle_values(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n10\n1\n4\n3\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    # sorted: 1,3,4,10 -> median (3+4)/2 = 3.5
    assert result.stdout == HEADER + b"value,integer,4,0,4,1,10,18,4.50,3.50\n"


def test_median_of_odd_count_uses_middle_value(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n10\n1\n4\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,3,0,3,1,10,15,5.00,4.00\n"


# --- Rounding (half away from zero) ----------------------------------------

def test_mean_of_one_eighth_rounds_up_to_0_13(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n" + b"0\n" * 7 + b"1\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,8,0,2,0,1,1,0.13,0.00\n"


def test_mean_of_negative_one_eighth_rounds_away_from_zero(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n-1\n" + b"0\n" * 7)
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,8,0,2,-1,0,-1,-0.13,0.00\n"


def test_value_that_rounds_to_zero_has_no_negative_sign(tmp_path: Path) -> None:
    # sum -1 over 1000 records -> mean -0.001 -> rounds to 0.00, not -0.00
    name = write_csv(tmp_path, b"value\n-1\n" + b"0\n" * 999)
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,1000,0,2,-1,0,-1,0.00,0.00\n"


def test_negative_even_count_median_is_exact_negative_half(tmp_path: Path) -> None:
    # sorted -2,-1 -> median -1.5, mean -1.5
    name = write_csv(tmp_path, b"value\n-1\n-2\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == HEADER + b"value,integer,2,0,2,-2,-1,-3,-1.50,-1.50\n"


# --- Header and structure ---------------------------------------------------

@pytest.mark.parametrize(
    "body",
    [
        b"",
        b"value\n",
        b"Value\n1\n",
        b" value\n1\n",
        b"other\n1\n",
        b"value,other\n1,2\n",
        b"1\n2\n",
    ],
)
def test_header_or_missing_records_exit_3(tmp_path: Path, body: bytes) -> None:
    name = write_csv(tmp_path, body)
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


@pytest.mark.parametrize("body", [b"value\n1,2\n", b"value\n1,\n", b"value\n,1\n"])
def test_extra_or_empty_fields_exit_3(tmp_path: Path, body: bytes) -> None:
    name = write_csv(tmp_path, body)
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_blank_data_line_exits_3(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n1\n\n2\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_empty_string_field_exits_3(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b'value\n""\n')
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_invalid_utf8_exits_3(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n\xff\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_nul_byte_exits_3(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n1\x00\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


def test_unterminated_quote_exits_3(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b'value\n"1\n')
    result = run_cli(tmp_path, name)
    assert result.returncode == 3
    assert result.stdout == b""


# --- Output format ----------------------------------------------------------

def test_output_uses_lf_and_ends_with_single_newline(tmp_path: Path) -> None:
    name = write_csv(tmp_path, b"value\n1\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert b"\r" not in result.stdout
    assert result.stdout.endswith(b"\n")
    assert not result.stdout.endswith(b"\n\n")
    assert result.stdout.count(b"\n") == 2


def test_mixed_input_produces_expected_row(tmp_path: Path) -> None:
    # values 7,-3,7,0,12: sum 23, mean 4.6, sorted -3,0,7,7,12 -> median 7
    name = write_csv(tmp_path, b"value\n7\n-3\n7\n0\n12\n")
    result = run_cli(tmp_path, name)
    assert result.returncode == 0
    assert result.stdout == expected_row(
        "value", "integer", "5", "0", "4", "-3", "12", "23", "4.60", "7.00",
    )
