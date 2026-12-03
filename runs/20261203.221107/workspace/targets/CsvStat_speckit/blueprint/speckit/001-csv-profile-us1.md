---
drydock_blueprint_id: c2ef18aa-8238-41d5-a773-de8751ef8a1a
drydock_core_id: c2ef18aa-8238-41d5-a773-de8751ef8a1a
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
Intent: Measures scenario 1 (FR-003, FR-004): a file with header `value` and rows 1, 2, 3 produces exactly the two specified output lines, empty stderr, and exit code 0.

```python
import subprocess
import sys
import tempfile
import os

def run():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "data.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("value\n1\n2\n3\n")
        r = subprocess.run(
            [sys.executable, "csvstat.py", path],
            capture_output=True, cwd=os.getcwd(),
        )
    expected = (
        "column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        "value,integer,3,0,3,1,3,6,2.00,2.00\n"
    ).encode("utf-8")
    assert r.stdout == expected, f"stdout mismatch: {r.stdout!r}"
    assert r.stderr == b"", f"stderr not empty: {r.stderr!r}"
    assert r.returncode == 0, f"exit code {r.returncode}"

run()
```

### 001-csv-profile-us1-boundary-empty-arg
Intent: Measures FR-001 and FR-005: a missing argument must exit 2 with empty standard output.

```python
import subprocess
import sys
import os

r = subprocess.run(
    [sys.executable, "csvstat.py"],
    capture_output=True, cwd=os.getcwd(),
)
assert r.returncode == 2, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-extra-arg
Intent: Measures FR-001 and FR-005: two positional arguments must exit 2 with empty standard output.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    a = os.path.join(d, "a.csv")
    b = os.path.join(d, "b.csv")
    for p in (a, b):
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("value\n1\n")
    r = subprocess.run(
        [sys.executable, "csvstat.py", a, b],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 2, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-unreadable
Intent: Measures FR-005: a nonexistent file path must exit 1 with empty standard output.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    missing = os.path.join(d, "does-not-exist.csv")
    r = subprocess.run(
        [sys.executable, "csvstat.py", missing],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 1, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-non-integer
Intent: Measures FR-002 and FR-005: a non-integer value (`1.5`) must exit 3 with empty standard output.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "bad.csv")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n1.5\n")
    r = subprocess.run(
        [sys.executable, "csvstat.py", p],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 3, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-no-records
Intent: Measures FR-005: a header with no data records must exit 3 with empty standard output.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "empty.csv")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("value\n")
    r = subprocess.run(
        [sys.executable, "csvstat.py", p],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 3, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-integer-pattern-accepts-sign
Intent: Measures FR-002 closed-set definition: a listed member (negative integer `-5` matching `-?[0-9]+`) is accepted with exit 0.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "neg.csv")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("value\n-5\n")
    r = subprocess.run(
        [sys.executable, "csvstat.py", p],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 0, f"exit code {r.returncode}, stderr={r.stderr!r}"
assert r.stdout.startswith(b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"), f"header wrong: {r.stdout!r}"
```

### 001-csv-profile-us1-boundary-non-ascii-digit-rejected
Intent: Measures FR-002 closed-set definition: a plausible value outside the pattern `-?[0-9]+` (a non-ASCII digit such as Arabic-Indic `٣`) must not be treated as an integer and must exit 3.

```python
import subprocess
import sys
import tempfile
import os

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "digit.csv")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("value\n\u0663\n")
    r = subprocess.run(
        [sys.executable, "csvstat.py", p],
        capture_output=True, cwd=os.getcwd(),
    )
assert r.returncode == 3, f"exit code {r.returncode}"
assert r.stdout == b"", f"stdout not empty: {r.stdout!r}"
```
