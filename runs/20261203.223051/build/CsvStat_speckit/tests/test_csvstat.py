"""Tests for csvstat.py. The CLI is exercised as a subprocess; outcomes are
exit codes and exact stdout bytes read back from the process."""

from __future__ import annotations

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

import csvstat

APP_ROOT = Path(__file__).resolve().parent.parent
CLI = APP_ROOT / "csvstat.py"
HEADER = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"


def run_cli(*args: str | Path) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(CLI), *(str(a) for a in args)],
        capture_output=True,
        timeout=30,
        cwd=APP_ROOT,
    )


def write_csv(directory: Path, data: bytes, name: str = "in.csv") -> Path:
    path = directory / name
    path.write_bytes(data)
    return path


def profile_file(directory: Path, data: bytes) -> subprocess.CompletedProcess[bytes]:
    return run_cli(write_csv(directory, data))


# --- User Story 1 scenario -------------------------------------------------

def test_three_integers_produce_exact_profile(tmp_path: Path) -> None:
    r = profile_file(tmp_path, b"value\n1\n2\n3\n")
    assert r.stdout == HEADER + b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    assert r.stderr == b""
    assert r.returncode == 0


# --- Argument handling (FR-001, FR-005) ------------------------------------

def test_no_arguments_exits_2_with_empty_stdout() -> None:
    r = run_cli()
    assert r.returncode == 2
    assert r.stdout == b""


def test_two_arguments_exit_2_with_empty_stdout(tmp_path: Path) -> None:
    p = write_csv(tmp_path, b"value\n1\n")
    r = run_cli(p, p)
    assert r.returncode == 2
    assert r.stdout == b""


# --- Unreadable input (FR-005) --------------------------------------------

def test_missing_file_exits_1_with_empty_stdout(tmp_path: Path) -> None:
    r = run_cli(tmp_path / "missing.csv")
    assert r.returncode == 1
    assert r.stdout == b""


def test_directory_path_exits_1_with_empty_stdout(tmp_path: Path) -> None:
    r = run_cli(tmp_path)
    assert r.returncode == 1
    assert r.stdout == b""


# --- Invalid input (FR-002, FR-005) ---------------------------------------

@pytest.mark.parametrize(
    "data",
    [
        b'value\n"1\n',  # unterminated quote
        b"val\n1\n",  # wrong header
        b"value\n",  # no data records
        b"",  # no header at all
        b"value\n1,2\n",  # extra fields
        b"value,other\n1,2\n",  # extra column in header
        b"value\n1\n1.5\n",  # non-integer
        b"value\n1\n\n",  # blank record
        b"value\n\xff\n",  # not UTF-8
    ],
    ids=[
        "unterminated-quote",
        "wrong-header",
        "no-records",
        "empty-file",
        "extra-fields",
        "extra-column",
        "decimal-value",
        "blank-record",
        "not-utf8",
    ],
)
def test_invalid_input_exits_3_with_empty_stdout(tmp_path: Path, data: bytes) -> None:
    r = profile_file(tmp_path, data)
    assert r.returncode == 3
    assert r.stdout == b""


# --- Integer membership (FR-002) -------------------------------------------

def test_negative_zero_and_leading_zero_integers_are_profiled(tmp_path: Path) -> None:
    r = profile_file(tmp_path, b"value\n-5\n0\n10\n")
    assert r.returncode == 0
    assert r.stdout == HEADER + b"value,integer,3,0,3,-5,10,5,1.67,0.00\n"


@pytest.mark.parametrize(
    "bad",
    ["+5", "1.0", " 1", "1e3", "١", " 1", "--1", "1-", "0x1f", "-"],
)
def test_non_members_of_integer_pattern_exit_3(tmp_path: Path, bad: str) -> None:
    r = profile_file(tmp_path, ("value\n1\n" + bad + "\n").encode("utf-8"))
    assert r.returncode == 3
    assert r.stdout == b""


# --- Boundaries ------------------------------------------------------------

def test_single_record(tmp_path: Path) -> None:
    r = profile_file(tmp_path, b"value\n7\n")
    assert r.returncode == 0
    assert r.stdout == HEADER + b"value,integer,1,0,1,7,7,7,7.00,7.00\n"


def test_output_ends_with_single_lf_and_has_no_cr(tmp_path: Path) -> None:
    r = profile_file(tmp_path, b"value\r\n1\r\n2\r\n")
    assert r.returncode == 0
    assert r.stdout.endswith(b"\n")
    assert not r.stdout.endswith(b"\n\n")
    assert b"\r" not in r.stdout


def test_large_integers_print_without_loss(tmp_path: Path) -> None:
    big = 10**30
    r = profile_file(tmp_path, f"value\n{big}\n{big}\n".encode())
    assert r.returncode == 0
    assert r.stdout == HEADER + f"value,integer,2,0,1,{big},{big},{2 * big},{big}.00,{big}.00\n".encode()


# --- Distinct and median semantics (FR-003) --------------------------------

def test_distinct_counts_integer_values_not_text(tmp_path: Path) -> None:
    r = profile_file(tmp_path, b"value\n1\n01\n2\n")
    assert r.returncode == 0
    assert r.stdout == HEADER + b"value,integer,3,0,2,1,2,4,1.33,1.00\n"


# --- Rounding (FR-004) via CLI ---------------------------------------------

@pytest.mark.parametrize(
    ("data", "row"),
    [
        (b"value\n1\n2\n", b"value,integer,2,0,2,1,2,3,1.50,1.50"),
        (b"value\n0\n0\n0\n0\n0\n0\n0\n1\n", b"value,integer,8,0,2,0,1,1,0.13,0.00"),
        (b"value\n-1\n0\n0\n0\n0\n0\n0\n0\n", b"value,integer,8,0,2,-1,0,-1,-0.13,0.00"),
    ],
    ids=["half-up-positive", "eighth-rounds-away", "eighth-negative-rounds-away"],
)
def test_mean_and_median_rounding_via_cli(tmp_path: Path, data: bytes, row: bytes) -> None:
    r = profile_file(tmp_path, data)
    assert r.returncode == 0
    assert r.stdout == HEADER + row + b"\n"


# --- Unit checks on the formatting helpers ---------------------------------

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (Fraction(0), "0.00"),
        (Fraction(1, 2), "0.50"),
        (Fraction(1, 8), "0.13"),
        (Fraction(-1, 8), "-0.13"),
        (Fraction(5, 2), "2.50"),
        (Fraction(-1, 1000), "0.00"),  # no negative zero
        (Fraction(3, 1), "3.00"),
        (Fraction(-7, 4), "-1.75"),
        (Fraction(1, 3), "0.33"),
        (Fraction(2, 3), "0.67"),
    ],
)
def test_round_half_away_from_zero(value: Fraction, expected: str) -> None:
    assert csvstat.round_half_away_from_zero(value) == expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([5], Fraction(5)),
        ([3, 1, 2], Fraction(2)),
        ([1, 2], Fraction(3, 2)),
        ([4, 1, 3, 2], Fraction(5, 2)),
    ],
)
def test_median_of_sorted_values(values: list[int], expected: Fraction) -> None:
    assert csvstat.median_of(sorted(values)) == expected
