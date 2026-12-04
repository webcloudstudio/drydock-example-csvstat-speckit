---
drydock_blueprint_id: c2b71a73-f071-4097-a7b4-7b8d4b7448f3
drydock_core_id: c2b71a73-f071-4097-a7b4-7b8d4b7448f3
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
<Intent: Measures scenario `001-csv-profile-us1-s1` and requirements FR-003 and FR-004 by checking the exact output bytes, empty standard error, and successful exit for a valid integer CSV.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "values.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n2\n3\n")
    result = subprocess.run(
        [sys.executable, entry, "values.csv"],
        cwd=tmp,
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
<Intent: Measures scenario `001-csv-profile-us1-s2` and requirements FR-001 and FR-005 by checking the no-argument usage error response.>

```python
import os
import subprocess
import sys

entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry)

result = subprocess.run(
    [sys.executable, entry],
    capture_output=True,
)

assert result.returncode == 2
assert result.stdout == b""
assert result.stderr != b""
```

### 001-csv-profile-us1-s3
<Intent: Measures scenario `001-csv-profile-us1-s3` and requirements FR-002 and FR-005 by checking that a non-integer value is rejected with a diagnostic and no output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "values.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n4\n1.5\n")
    result = subprocess.run(
        [sys.executable, entry, "values.csv"],
        cwd=tmp,
        capture_output=True,
    )

assert result.returncode == 3
assert result.stdout == b""
assert result.stderr != b""
```

### 001-csv-profile-us1-argument-boundary
<Intent: Measures FR-001 and FR-005 by checking that an extra positional argument is rejected as a usage error with no standard output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "values.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n")
    result = subprocess.run(
        [sys.executable, entry, "values.csv", "extra.csv"],
        cwd=tmp,
        capture_output=True,
    )

assert result.returncode == 2
assert result.stdout == b""
assert result.stderr != b""
```

### 001-csv-profile-us1-invalid-header-boundary
<Intent: Measures FR-002 and FR-005 by checking that a CSV with a header other than the required `value` is rejected with exit code 3, empty standard output, and a diagnostic on standard error.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "values.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("amount\n1\n")
    result = subprocess.run(
        [sys.executable, entry, "values.csv"],
        cwd=tmp,
        capture_output=True,
    )

assert result.returncode == 3
assert result.stdout == b""
assert result.stderr != b""
```
