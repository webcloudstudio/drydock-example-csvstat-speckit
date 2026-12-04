---
drydock_blueprint_id: 05e6de29-2859-403c-97d7-774ca8c0697b
drydock_core_id: 05e6de29-2859-403c-97d7-774ca8c0697b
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
Measures FR-003 and FR-004 through scenario 1: the valid three-row file produces the exact two-line output, empty stderr, and exit 0.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

def write(d, name, text):
    p = os.path.join(d, name)
    with open(p, "wb") as f:
        f.write(text.encode("utf-8"))
    return p

def run(args):
    return subprocess.run([sys.executable, "csvstat.py", *args], capture_output=True)

with tempfile.TemporaryDirectory() as d:
    path = write(d, "in.csv", "value\n1\n2\n3\n")
    r = run([path])
assert r.returncode == 0, r.returncode
assert r.stderr == b"", r.stderr
assert r.stdout == (b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
                    b"value,integer,3,0,3,1,3,6,2.00,2.00\n"), r.stdout
```

### 001-csv-profile-us1-s2
Measures FR-001 and FR-005 through scenario 2: running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.

```python
import os, subprocess, sys
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

r = subprocess.run([sys.executable, "csvstat.py"], capture_output=True)
assert r.returncode == 2, r.returncode
assert r.stdout == b"", r.stdout
assert len(r.stderr) > 0, "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-s3
Measures FR-002 and FR-005 through scenario 3: a non-integer value such as `1.5` exits 3 with empty stdout and a diagnostic on stderr.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n4\n1.5\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 3, r.returncode
assert r.stdout == b"", r.stdout
assert len(r.stderr) > 0, "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-rounding-half-away
Measures FR-004's rounding rule (half away from zero, not banker's rounding) on mean values of exactly ±0.125, with the median staying at `0.00`.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

def fields(text):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "in.csv")
        with open(path, "wb") as f:
            f.write(text.encode("utf-8"))
        r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
    assert r.returncode == 0, r.returncode
    lines = r.stdout.decode("utf-8").split("\n")
    assert lines[-1] == "", "output must end in LF"
    return lines[1].split(",")

pos = fields("value\n1\n0\n0\n0\n0\n0\n0\n0\n")
assert pos[8] == "0.13", pos
assert pos[9] == "0.00", pos

neg = fields("value\n-1\n0\n0\n0\n0\n0\n0\n0\n")
assert neg[8] == "-0.13", neg
assert neg[9] == "0.00", neg
```

### 001-csv-profile-us1-two-decimal-places
Measures FR-004's exactly-two-decimals rule for an even-count median and a non-terminating mean, both of which must be formatted as `X.XX`.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n1\n2\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
row = r.stdout.decode("utf-8").split("\n")[1].split(",")
assert row[8] == "1.50", row
assert row[9] == "1.50", row

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n1\n2\n2\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
row = r.stdout.decode("utf-8").split("\n")[1].split(",")
assert row[8] == "1.67", row
assert row[9] == "2.00", row
```

### 001-csv-profile-us1-integer-set-accepts-signed
Measures the accepted side of FR-002's integer set `-?[0-9]+` by showing that a negative integer and zero are accepted and that the minimum reflects the negative value.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n-5\n0\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
assert r.stderr == b"", r.stderr
row = r.stdout.decode("utf-8").split("\n")[1].split(",")
assert row[5] == "-5", row
assert row[6] == "0", row
```

### 001-csv-profile-us1-integer-set-rejects-outside
Measures the excluded side of FR-002's closed integer pattern: plausible values outside `-?[0-9]+` (a leading plus, surrounding space, a non-breaking space, an Arabic-Indic digit, and trailing or doubled signs) must each exit 3 with empty stdout.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

bad = ["+1", " 1", "\u00a01", "\u0661", "1-", "--1"]
for value in bad:
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "in.csv")
        with open(path, "wb") as f:
            f.write(("value\n" + value + "\n").encode("utf-8"))
        r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
    assert r.returncode == 3, (value, r.returncode)
    assert r.stdout == b"", (value, r.stdout)
```

### 001-csv-profile-us1-arg-count
Measures FR-001 and FR-005's argument-count rule: two positional arguments, where only one path is allowed, exit 2 with empty stdout.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    a = os.path.join(d, "a.csv")
    b = os.path.join(d, "b.csv")
    for p in (a, b):
        with open(p, "wb") as f:
            f.write(b"value\n1\n")
    r = subprocess.run([sys.executable, "csvstat.py", a, b], capture_output=True)
assert r.returncode == 2, r.returncode
assert r.stdout == b"", r.stdout
assert len(r.stderr) > 0, "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-unreadable-file
Measures FR-005's unreadable-file rule: a path that does not exist exits 1 with empty stdout and a diagnostic on stderr, not the usage-error code 2.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    missing = os.path.join(d, "does-not-exist.csv")
    r = subprocess.run([sys.executable, "csvstat.py", missing], capture_output=True)
assert r.returncode == 1, r.returncode
assert r.stdout == b"", r.stdout
assert len(r.stderr) > 0, "expected a diagnostic on stderr"
```

### 001-csv-profile-us1-structure-errors
Measures FR-005's exit-3 cases that scenario 1 and 3 do not cover: a misspelled or wrongly cased header (`amount`, `Value`), a header with no data records, and a data row with extra fields. Each must exit 3 with empty stdout.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

cases = ["amount\n1\n", "Value\n1\n", "value\n", "value\n1,2\n"]
for text in cases:
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "in.csv")
        with open(path, "wb") as f:
            f.write(text.encode("utf-8"))
        r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
    assert r.returncode == 3, (text, r.returncode)
    assert r.stdout == b"", (text, r.stdout)
```

### 001-csv-profile-us1-distinct-count
Measures FR-003's distinct field by checking that repeated integer values are counted once, so `1,1,2` gives rows 3 and distinct 2.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n1\n1\n2\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
row = r.stdout.decode("utf-8").split("\n")[1].split(",")
assert row[2] == "3", row
assert row[3] == "0", row
assert row[4] == "2", row
```

### 001-csv-profile-us1-large-integer
Measures FR-004's requirement that numerical fields are exact base-10 integers, using a value above 2^53 that a float-based implementation would round.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n9007199254740993\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
row = r.stdout.decode("utf-8").split("\n")[1].split(",")
assert row[5] == "9007199254740993", row
assert row[6] == "9007199254740993", row
assert row[7] == "9007199254740993", row
```

### 001-csv-profile-us1-lf-output
Measures FR-004's line-ending rule: valid output contains no carriage return and ends with a single LF.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"

with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "in.csv")
    with open(path, "wb") as f:
        f.write(b"value\n1\n2\n3\n")
    r = subprocess.run([sys.executable, "csvstat.py", path], capture_output=True)
assert r.returncode == 0, r.returncode
assert b"\r" not in r.stdout, r.stdout
assert r.stdout.endswith(b"\n"), r.stdout
assert not r.stdout.endswith(b"\n\n"), r.stdout
```
