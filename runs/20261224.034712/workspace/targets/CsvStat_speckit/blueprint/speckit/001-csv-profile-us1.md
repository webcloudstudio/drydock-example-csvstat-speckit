---
drydock_blueprint_id: dfa9dd28-131a-4fd8-b35d-66a76769cf30
drydock_core_id: dfa9dd28-131a-4fd8-b35d-66a76769cf30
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
Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): valid input gives the exact two-line output with LF endings, empty stderr, and exit 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n1\n2\n3\n")
    r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
    assert r.returncode == 0, r.returncode
    assert r.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,3,0,3,1,3,6,2.00,2.00\n"
    ), r.stdout
    assert r.stderr == b"", r.stderr
```

### 001-csv-profile-us1-s2
Measures scenario 001-csv-profile-us1-s2 (FR-001, FR-005): running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    r = subprocess.run([sys.executable, entry], cwd=root, capture_output=True)
    assert r.returncode == 2, r.returncode
    assert r.stdout == b"", r.stdout
    assert r.stderr != b"", "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-s3
Measures scenario 001-csv-profile-us1-s3 (FR-002, FR-005): a non-integer value such as `1.5` exits 3, writes nothing to stdout, and writes a diagnostic to stderr.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n4\n1.5\n")
    r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
    assert r.returncode == 3, r.returncode
    assert r.stdout == b"", r.stdout
    assert r.stderr != b"", "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-extra-arg
Measures FR-001 and FR-005: two positional arguments, each naming an existing file, exit 2 with empty stdout, so the CLI does not accept more than one path.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    for name in ("a.csv", "b.csv"):
        with open(os.path.join(root, name), "w", encoding="utf-8", newline="") as f:
            f.write("value\n1\n")
    r = subprocess.run([sys.executable, entry, "a.csv", "b.csv"], cwd=root, capture_output=True)
    assert r.returncode == 2, r.returncode
    assert r.stdout == b"", r.stdout
```

### 001-csv-profile-us1-unreadable-file
Measures FR-005: a path that cannot be read as a file (here, one that does not exist in the working directory) exits 1 with empty stdout.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    r = subprocess.run([sys.executable, entry, "missing.csv"], cwd=root, capture_output=True)
    assert r.returncode == 1, r.returncode
    assert r.stdout == b"", r.stdout
```

### 001-csv-profile-us1-negative-integers
Measures FR-002 (`-?[0-9]+`) and FR-003: a negative integer is accepted and contributes to min, sum, and the mean and median fields.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
with tempfile.TemporaryDirectory() as root:
    with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("value\n-2\n3\n")
    r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
    assert r.returncode == 0, r.returncode
    assert r.stdout == (
        b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
        b"value,integer,2,0,2,-2,3,1,0.50,0.50\n"
    ), r.stdout
    assert r.stderr == b"", r.stderr
```

### 001-csv-profile-us1-integer-pattern-rejects-non-members
Measures FR-002 (closed pattern `-?[0-9]+`): a leading plus sign and a trailing non-breaking space are not integers, so each exits 3 with empty stdout.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
for body in ("+1\n", "1\u00a0\n"):
    with tempfile.TemporaryDirectory() as root:
        with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("value\n" + body)
        r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
        assert r.returncode == 3, (body, r.returncode)
        assert r.stdout == b"", (body, r.stdout)
```

### 001-csv-profile-us1-rounding-half-away-from-zero
Measures FR-004 (two decimals, rounded half away from zero) on mean values of exactly 0.125 and -0.125, which must become 0.13 and -0.13.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
HEADER = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
cases = [
    ("value\n" + "0\n" * 7 + "1\n", HEADER + b"value,integer,8,0,2,0,1,1,0.13,0.00\n"),
    ("value\n-1\n" + "0\n" * 7, HEADER + b"value,integer,8,0,2,-1,0,-1,-0.13,0.00\n"),
]
for body, expected in cases:
    with tempfile.TemporaryDirectory() as root:
        with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(body)
        r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
        assert r.returncode == 0, (body, r.returncode)
        assert r.stdout == expected, (body, r.stdout)
        assert r.stderr == b"", (body, r.stderr)
```

### 001-csv-profile-us1-invalid-input-exits-3
Measures FR-002 and FR-005: a file with no data records, a wrong header, or an extra field each exits 3 with empty stdout and a diagnostic on stderr.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("csvstat.py")
assert os.path.isfile(entry), entry
for body in ("value\n", "other\n1\n", "value\n1,2\n"):
    with tempfile.TemporaryDirectory() as root:
        with open(os.path.join(root, "data.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(body)
        r = subprocess.run([sys.executable, entry, "data.csv"], cwd=root, capture_output=True)
        assert r.returncode == 3, (body, r.returncode)
        assert r.stdout == b"", (body, r.stdout)
        assert r.stderr != b"", (body, "expected a diagnostic on stderr")
```
