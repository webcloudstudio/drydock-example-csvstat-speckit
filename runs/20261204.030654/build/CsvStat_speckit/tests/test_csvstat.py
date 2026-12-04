import os
import shutil
import subprocess


SCRIPT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "csvstat.py")
PYTHON = shutil.which("python3") or "python3"


def run_cli(tmp_path, contents=None, *args):
    command = [PYTHON, SCRIPT]
    if contents is not None:
        path = tmp_path / "input.csv"
        path.write_text(contents, encoding="utf-8", newline="")
        command.append(str(path))
    command.extend(args)
    return subprocess.run(command, capture_output=True)


def test_profiles_integer_column_exactly(tmp_path):
    result = run_cli(tmp_path, "value\n1\n2\n3\n")
    assert result.returncode == 0
    assert result.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    )
    assert result.stderr == b""


def test_missing_argument_is_usage_error(tmp_path):
    result = run_cli(tmp_path)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_extra_argument_is_usage_error(tmp_path):
    result = run_cli(tmp_path, "value\n1\n", "extra")
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_non_integer_record_is_invalid(tmp_path):
    result = run_cli(tmp_path, "value\n4\n1.5\n")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_integer_grammar_accepts_negative_and_rejects_plus(tmp_path):
    accepted = run_cli(tmp_path, "value\n-2\n")
    assert accepted.returncode == 0
    assert accepted.stdout.endswith(b"value,integer,1,0,1,-2,-2,-2,-2.00,-2.00\n")
    assert accepted.stderr == b""
    rejected = run_cli(tmp_path, "value\n+2\n")
    assert rejected.returncode == 3
    assert rejected.stdout == b""
    assert rejected.stderr != b""


def test_even_count_median_and_half_away_rounding(tmp_path):
    result = run_cli(tmp_path, "value\n-2\n-1\n")
    assert result.returncode == 0
    assert result.stdout.endswith(b"value,integer,2,0,2,-2,-1,-3,-1.50,-1.50\n")


def test_bad_header_empty_file_and_blank_record_are_invalid(tmp_path):
    for contents in ("other\n1\n", "", "value\n"):
        result = run_cli(tmp_path, contents)
        assert result.returncode == 3
        assert result.stdout == b""
        assert result.stderr != b""


def test_unreadable_path_returns_io_error(tmp_path):
    result = subprocess.run(
        [PYTHON, SCRIPT, str(tmp_path / "missing.csv")],
        capture_output=True,
    )
    assert result.returncode == 1
    assert result.stdout == b""
    assert result.stderr != b""
