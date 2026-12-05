import subprocess
import sys


def run_cli(tmp_path, content=None, *args):
    if content is not None:
        path = tmp_path / "input.csv"
        path.write_bytes(content)
        args = (str(path), *args)
    return subprocess.run([sys.executable, "csvstat.py", *args], capture_output=True)


def test_profiles_three_integers_exactly(tmp_path):
    result = run_cli(tmp_path, b"value\n1\n2\n3\n")
    assert (result.returncode, result.stdout, result.stderr) == (
        0,
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n",
        b"",
    )


def test_missing_argument_uses_usage_exit(tmp_path):
    result = subprocess.run([sys.executable, "csvstat.py"], capture_output=True)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr


def test_rejects_non_integer_and_writes_no_profile(tmp_path):
    result = run_cli(tmp_path, b"value\n4\n1.5\n")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr


def test_rejects_extra_argument(tmp_path):
    result = subprocess.run(
        [sys.executable, "csvstat.py", "first.csv", "second.csv"], capture_output=True
    )
    assert result.returncode == 2
    assert result.stdout == b""


def test_rejects_bad_headers_empty_records_and_extra_fields(tmp_path):
    for content in (b"other\n1\n", b"value\n", b"value\n1,2\n"):
        result = run_cli(tmp_path, content)
        assert result.returncode == 3
        assert result.stdout == b""
        assert result.stderr


def test_half_values_round_away_from_zero(tmp_path):
    result = run_cli(tmp_path, b"value\n-1\n0\n")
    assert result.returncode == 0
    assert result.stdout.endswith(b"value,integer,2,0,2,-1,0,-1,-0.50,-0.50\n")
    assert result.stderr == b""


def test_unreadable_path_exits_one(tmp_path):
    result = subprocess.run(
        [sys.executable, "csvstat.py", str(tmp_path / "missing.csv")], capture_output=True
    )
    assert result.returncode == 1
    assert result.stdout == b""
    assert result.stderr
