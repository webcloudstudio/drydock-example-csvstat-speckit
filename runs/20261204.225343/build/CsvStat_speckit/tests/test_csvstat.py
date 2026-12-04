import subprocess
import sys
from pathlib import Path


ENTRY = Path(__file__).resolve().parents[1] / "csvstat.py"


def run_cli(tmp_path: Path, content: str | None, *args: str) -> subprocess.CompletedProcess:
    if content is not None:
        (tmp_path / "values.csv").write_text(content, encoding="utf-8", newline="")
    return subprocess.run(
        [sys.executable, str(ENTRY), *args],
        cwd=tmp_path,
        capture_output=True,
    )


def test_profiles_integer_column_exactly(tmp_path: Path) -> None:
    (tmp_path / "values.csv").write_text("value\n1\n2\n3\n", encoding="utf-8")
    result = run_cli(tmp_path, None, "values.csv")
    assert result.returncode == 0
    assert result.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    )
    assert result.stderr == b""


def test_missing_argument_is_usage_error(tmp_path: Path) -> None:
    result = run_cli(tmp_path, None)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_extra_argument_is_usage_error(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "value\n1\n", "values.csv", "extra.csv")
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""


def test_non_integer_is_rejected(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "value\n4\n1.5\n", "values.csv")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_wrong_header_is_rejected(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "amount\n1\n", "values.csv")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_missing_file_is_read_error(tmp_path: Path) -> None:
    result = run_cli(tmp_path, None, "missing.csv")
    assert result.returncode == 1
    assert result.stdout == b""
    assert result.stderr != b""


def test_empty_data_is_rejected(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "value\n", "values.csv")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_extra_csv_field_is_rejected(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "value\n1,2\n", "values.csv")
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""


def test_mean_and_median_round_half_away_from_zero(tmp_path: Path) -> None:
    (tmp_path / "values.csv").write_text("value\n-1\n0\n", encoding="utf-8")
    result = run_cli(tmp_path, None, "values.csv")
    assert result.returncode == 0
    assert result.stdout.endswith(b"value,integer,2,0,2,-1,0,-1,-0.50,-0.50\n")
    assert result.stderr == b""


def test_integer_grammar_rejects_plus_sign(tmp_path: Path) -> None:
    result = run_cli(tmp_path, "value\n+1\n", "values.csv")
    assert result.returncode == 3
    assert result.stdout == b""
