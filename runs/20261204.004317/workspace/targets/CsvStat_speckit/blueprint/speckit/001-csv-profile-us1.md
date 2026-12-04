---
drydock_blueprint_id: 45139109-0fc8-4521-bd2c-45aa3758b5f4
drydock_core_id: 45139109-0fc8-4521-bd2c-45aa3758b5f4
---
<!-- Spec Kit work source: c4a5fbeb0c9a266e7edf2dc553b878a4a9f194da57a0e52bcf9dbb6f0b2ae3fe -->
# ACCEPTANCE: 001-csv-profile US1: Profile an integer column

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-csv-profile-us1` |
| Kind | story |
| Feature | `001-csv-profile` |

## Sources

- `specs/001-csv-profile/spec.md` sha256 `094adda8d249a321`
- `specs/001-csv-profile/plan.md` sha256 `c9c9e775550b95f3`
- `.specify/memory/constitution.md` sha256 `464c506b3e02a4a0`

## Source Scenarios

- `001-csv-profile-us1-s1` — **Given** a CSV file with header `value` and rows `1`, `2`, and `3`, **When** the user runs `python csvstat.py FILE`, **Then** standard output is exactly the following two lines with a final newline, standard error is empty, and the exit code is 0, as FR-003 and FR-004 require:

## Programmatic Acceptance

### 001-csv-profile-us1-s1
Intent: Measures scenario `001-csv-profile-us1-s1` and requirements `FR-003` and `FR-004`: the specified CSV produces the exact output, empty standard error, and exit code 0.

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

### 001-csv-profile-us1-integer-boundaries
Intent: Measures `FR-002` and `FR-004`: negative and zero integers and half-away-from-zero rounding are handled at the numeric boundary.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "input.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n-2\n-1\n0\n")

    result = subprocess.run(
        [sys.executable, "csvstat.py", path],
        capture_output=True,
    )

assert result.returncode == 0
assert result.stdout == (
    b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
    b"value,integer,3,0,3,-2,0,-3,-1.00,-1.00\n"
)
assert result.stderr == b""
```

### 001-csv-profile-us1-invalid-value
Intent: Measures `FR-002` and `FR-005`: a value outside the specified integer syntax is rejected with exit code 3, empty standard output, and a diagnostic on standard error.

```python
import os
import subprocess
import sys
import tempfile

assert os.path.isfile("csvstat.py")

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "input.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n+1\n")

    result = subprocess.run(
        [sys.executable, "csvstat.py", path],
        capture_output=True,
    )

assert result.returncode == 3
assert result.stdout == b""
assert result.stderr != b""
