---
drydock_blueprint_id: f75b317f-8c66-4c42-b52e-9456884e84a4
drydock_core_id: f75b317f-8c66-4c42-b52e-9456884e84a4
---
<!-- Spec Kit work source: f3287938fb008a40263f86529bd998c9dbb700c2f8cbefbfed5c8f5d8c2d5642 -->
# ACCEPTANCE: 001-csv-profile US1: Profile an integer column

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-csv-profile-us1` |
| Kind | story |
| Feature | `001-csv-profile` |

## Sources

- `specs/001-csv-profile/spec.md` sha256 `8bd51e3b6bf6582e`
- `specs/001-csv-profile/plan.md` sha256 `c9c9e775550b95f3`
- `.specify/memory/constitution.md` sha256 `464c506b3e02a4a0`

## Source Scenarios

- `001-csv-profile-us1-s1` — **Given** a CSV file with header `value` and rows `1`, `2`, and `3`, **When** the user runs `python csvstat.py FILE`, **Then** standard output is exactly the following two lines with a final newline, standard error is empty, and the exit code is 0, as FR-003 and FR-004 require:
- `001-csv-profile-us1-s2` — **Given** no argument, **When** the user runs `python csvstat.py`, **Then** the exit code is 2, standard output is empty, and standard error is not empty, as FR-001 and FR-005 require.
- `001-csv-profile-us1-s3` — **Given** a CSV file with header `value` and rows `4` and `1.5`, **When** the user runs `python csvstat.py FILE`, **Then** the exit code is 3, standard output is empty, and standard error is not empty, as FR-002 and FR-005 require.

## Programmatic Acceptance

### 001-csv-profile-us1-s1
<Intent: Measures scenario `001-csv-profile-us1-s1` and FR-003/FR-004 by checking the exact output, empty standard error, and successful exit for the specified integer CSV.>

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "input.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n2\n3\n")
    result = subprocess.run(
        [sys.executable, "csvstat.py", path],
        capture_output=True,
    )
    assert result.returncode == 0
    assert result.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    )
    assert result.stderr == b""
```

### 001-csv-profile-us1-s2
<Intent: Measures scenario `001-csv-profile-us1-s2` and FR-001/FR-005 by checking that omitting the required file argument produces exit 2, empty standard output, and a diagnostic.>

```python
import os
import subprocess
import sys

assert os.path.isfile("csvstat.py")
result = subprocess.run(
    [sys.executable, "csvstat.py"],
    capture_output=True,
)
assert result.returncode == 2
assert result.stdout == b""
assert result.stderr != b""
```

### 001-csv-profile-us1-s3
<Intent: Measures scenario `001-csv-profile-us1-s3` and FR-002/FR-005 by checking that a non-integer record produces exit 3, empty standard output, and a diagnostic.>

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "input.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n4\n1.5\n")
    result = subprocess.run(
        [sys.executable, "csvstat.py", path],
        capture_output=True,
    )
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""
```

### 001-csv-profile-us1-fr001-extra-argument
<Intent: Measures FR-001/FR-005 by checking that an extra positional argument is rejected with exit 2, empty standard output, and a diagnostic.>

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "input.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n")
    result = subprocess.run(
        [sys.executable, "csvstat.py", path, "extra"],
        capture_output=True,
    )
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""
```

### 001-csv-profile-us1-fr002-integer-boundaries
<Intent: Measures FR-002/FR-005 by checking that the specified integer syntax accepts a negative integer and rejects a leading-plus value outside `-?[0-9]+`.>

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")
with tempfile.TemporaryDirectory() as tmp:
    accepted = os.path.join(tmp, "accepted.csv")
    with open(accepted, "w", encoding="utf-8", newline="") as f:
        f.write("value\n-2\n")
    result = subprocess.run(
        [sys.executable, "csvstat.py", accepted],
        capture_output=True,
    )
    assert result.returncode == 0
    assert result.stdout.endswith(b"value,integer,1,0,1,-2,-2,-2,-2.00,-2.00\n")
    assert result.stderr == b""

    rejected = os.path.join(tmp, "rejected.csv")
    with open(rejected, "w", encoding="utf-8", newline="") as f:
        f.write("value\n+2\n")
    result = subprocess.run(
        [sys.executable, "csvstat.py", rejected],
        capture_output=True,
    )
    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""
```
