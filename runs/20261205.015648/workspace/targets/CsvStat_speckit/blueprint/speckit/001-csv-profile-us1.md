---
drydock_blueprint_id: da52606b-bf2d-41a2-a6f8-995afffc263c
drydock_core_id: da52606b-bf2d-41a2-a6f8-995afffc263c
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
Measures Acceptance Scenario 1 (FR-003, FR-004): a valid three-row integer file yields the exact two-line profile with exit 0 and empty standard error.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "data.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n2\n3\n")
    p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
    assert p.returncode == 0, p.returncode
    assert p.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    ), p.stdout
    assert p.stderr == b"", p.stderr
```

### 001-csv-profile-us1-s2
Measures Acceptance Scenario 2 (FR-001, FR-005): running with no argument exits 2 with empty standard output and non-empty standard error.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    p = subprocess.run([sys.executable, entry], capture_output=True, cwd=tmp)
    assert p.returncode == 2, p.returncode
    assert p.stdout == b"", p.stdout
    assert p.stderr != b"", "standard error must hold a diagnostic"
```

### 001-csv-profile-us1-s3
Measures Acceptance Scenario 3 (FR-002, FR-005): a non-integer value exits 3 with empty standard output and non-empty standard error.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "data.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n4\n1.5\n")
    p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
    assert p.returncode == 3, p.returncode
    assert p.stdout == b"", p.stdout
    assert p.stderr != b"", "standard error must hold a diagnostic"
```

### 001-csv-profile-us1-closed-integer-members
Measures FR-002's closed integer pattern `-?[0-9]+` by checking that listed members (a negative value, zero, and a positive value) are accepted and profiled correctly.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "data.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n-5\n0\n42\n")
    p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
    assert p.returncode == 0, p.returncode
    assert p.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,-5,42,37,12.33,0.00\n"
    ), p.stdout
```

### 001-csv-profile-us1-closed-integer-nonmembers
Measures FR-002's closed pattern `-?[0-9]+` by checking that plausible values outside the pattern (explicit plus sign, surrounding spaces, decimal, exponent, non-breaking-space prefix) are rejected with exit 3 and empty standard output.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
cases = {
    "plus": "value\n+3\n",
    "leading_space": "value\n 3\n",
    "trailing_space": "value\n3 \n",
    "decimal": "value\n1.0\n",
    "exponent": "value\n1e3\n",
    "nbsp": "value\n\u00a03\n",
}
with tempfile.TemporaryDirectory() as tmp:
    for name, text in cases.items():
        path = os.path.join(tmp, name + ".csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
        assert p.returncode == 3, (name, p.returncode)
        assert p.stdout == b"", (name, p.stdout)
        assert p.stderr != b"", (name, "standard error must hold a diagnostic")
```

### 001-csv-profile-us1-half-away-rounding
Measures FR-004's rounding rule (half away from zero, two decimals) on exact half cases, a positive mean of 0.125 and a negative mean of -0.125, which banker's rounding would render differently.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
header_fields = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
cases = {
    "positive": ("value\n" + "0\n" * 7 + "1\n",
                 header_fields + b"value,integer,8,0,2,0,1,1,0.13,0.00\n"),
    "negative": ("value\n-1\n" + "0\n" * 7,
                 header_fields + b"value,integer,8,0,2,-1,0,-1,-0.13,0.00\n"),
}
with tempfile.TemporaryDirectory() as tmp:
    for name, (text, expected) in cases.items():
        path = os.path.join(tmp, name + ".csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
        assert p.returncode == 0, (name, p.returncode)
        assert p.stdout == expected, (name, p.stdout)
```

### 001-csv-profile-us1-extra-argument
Measures FR-001 and FR-005 by checking that two positional arguments, both valid files, exit 2 with empty standard output.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    a = os.path.join(tmp, "a.csv")
    b = os.path.join(tmp, "b.csv")
    for path in (a, b):
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("value\n1\n")
    p = subprocess.run([sys.executable, entry, a, b], capture_output=True, cwd=tmp)
    assert p.returncode == 2, p.returncode
    assert p.stdout == b"", p.stdout
    assert p.stderr != b"", "standard error must hold a diagnostic"
```

### 001-csv-profile-us1-unreadable-file
Measures FR-005's unreadable-file outcome by passing a path that cannot be opened (no file exists there), which must exit 1 with empty standard output.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "missing.csv")
    p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
    assert p.returncode == 1, p.returncode
    assert p.stdout == b"", p.stdout
```

### 001-csv-profile-us1-extra-fields-diagnostic
Measures FR-005's guarantee that invalid CSV exits 3 with empty standard output, using a second data row with an extra field after otherwise valid rows.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "data.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n2,3\n")
    p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
    assert p.returncode == 3, p.returncode
    assert p.stdout == b"", p.stdout
    assert p.stderr != b"", "standard error must hold a diagnostic"
```

### 001-csv-profile-us1-header-and-records
Measures FR-002 and FR-005 by checking that an incorrect header (`Value`) and a file with no data records each exit 3 with empty standard output.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), "csvstat.py is missing"
cases = {
    "wrong_header_case": "Value\n1\n",
    "no_data_records": "value\n",
}
with tempfile.TemporaryDirectory() as tmp:
    for name, text in cases.items():
        path = os.path.join(tmp, name + ".csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        p = subprocess.run([sys.executable, entry, path], capture_output=True, cwd=tmp)
        assert p.returncode == 3, (name, p.returncode)
        assert p.stdout == b"", (name, p.stdout)
        assert p.stderr != b"", (name, "standard error must hold a diagnostic")
```
