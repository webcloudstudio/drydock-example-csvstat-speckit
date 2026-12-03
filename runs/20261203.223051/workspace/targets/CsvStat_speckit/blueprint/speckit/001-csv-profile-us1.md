---
drydock_blueprint_id: 179bc1af-80fa-4a0b-80b1-d5f61cfcb15b
drydock_core_id: 179bc1af-80fa-4a0b-80b1-d5f61cfcb15b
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
Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): exact stdout bytes, empty stderr, and exit 0 for a three-row integer column.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
d = tempfile.mkdtemp()
p = os.path.join(d, "in.csv")
with open(p, "wb") as f:
    f.write(b"value\n1\n2\n3\n")
r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
assert r.stdout == b"column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n", repr(r.stdout)
assert r.stderr == b"", repr(r.stderr)
assert r.returncode == 0, r.returncode
```

### 001-csv-profile-us1-arg-count
Measures FR-001 and FR-005: zero arguments and two arguments each exit 2 with empty standard output.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
d = tempfile.mkdtemp()
p = os.path.join(d, "in.csv")
with open(p, "wb") as f:
    f.write(b"value\n1\n")
none = subprocess.run([sys.executable, "csvstat.py"], capture_output=True, timeout=30)
assert none.returncode == 2, none.returncode
assert none.stdout == b"", repr(none.stdout)
extra = subprocess.run([sys.executable, "csvstat.py", p, p], capture_output=True, timeout=30)
assert extra.returncode == 2, extra.returncode
assert extra.stdout == b"", repr(extra.stdout)
```

### 001-csv-profile-us1-unreadable-exit
Measures FR-005: a path that does not exist, which the spec treats as unreadable, exits 1 with empty standard output.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
missing = os.path.join(tempfile.mkdtemp(), "missing.csv")
r = subprocess.run([sys.executable, "csvstat.py", missing], capture_output=True, timeout=30)
assert r.returncode == 1, r.returncode
assert r.stdout == b"", repr(r.stdout)
```

### 001-csv-profile-us1-invalid-input-exit
Measures FR-002 and FR-005: each invalid input (unterminated quote, wrong header, no data records, extra fields, extra column, non-integer value) exits 3 with empty standard output.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
cases = [
    b'value\n"1\n',
    b"val\n1\n",
    b"value\n",
    b"value\n1,2\n",
    b"value,other\n1,2\n",
    b"value\n1\n1.5\n",
]
for i, data in enumerate(cases):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "in.csv")
    with open(p, "wb") as f:
        f.write(data)
    r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
    assert r.returncode == 3, (i, data, r.returncode)
    assert r.stdout == b"", (i, data, repr(r.stdout))
```

### 001-csv-profile-us1-integer-members
Measures FR-002: integers matching `-?[0-9]+` (negative, zero, and a value with a leading zero are listed members) are accepted and profiled.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
d = tempfile.mkdtemp()
p = os.path.join(d, "in.csv")
with open(p, "wb") as f:
    f.write(b"value\n-5\n0\n10\n")
r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
assert r.returncode == 0, r.returncode
assert r.stdout == b"column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,-5,10,5,1.67,0.00\n", repr(r.stdout)
```

### 001-csv-profile-us1-integer-non-members
Measures FR-002: values outside the set `-?[0-9]+` (leading plus, decimal point, exponent, leading space, non-ASCII digit, non-breaking space) are rejected with exit 3 and are not treated as integers.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
bad_values = ["+5", "1.0", " 1", "1e3", "\u0661", "\u00a01", "--1"]
for v in bad_values:
    d = tempfile.mkdtemp()
    p = os.path.join(d, "in.csv")
    with open(p, "wb") as f:
        f.write(("value\n1\n" + v + "\n").encode("utf-8"))
    r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
    assert r.returncode == 3, (v, r.returncode)
    assert r.stdout == b"", (v, repr(r.stdout))
```

### 001-csv-profile-us1-rounding
Measures FR-004: mean and median use exactly two decimals, rounded half away from zero (0.125 becomes 0.13 and -0.125 becomes -0.13, not banker's rounding), and a median of 1.5 prints as 1.50.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
header = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
cases = [
    (b"value\n1\n2\n", b"value,integer,2,0,2,1,2,3,1.50,1.50\n"),
    (b"value\n0\n0\n0\n0\n0\n0\n0\n1\n", b"value,integer,8,0,2,0,1,1,0.13,0.00\n"),
    (b"value\n-1\n0\n0\n0\n0\n0\n0\n0\n", b"value,integer,8,0,2,-1,0,-1,-0.13,0.00\n"),
]
for data, expected_row in cases:
    d = tempfile.mkdtemp()
    p = os.path.join(d, "in.csv")
    with open(p, "wb") as f:
        f.write(data)
    r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
    assert r.returncode == 0, (data, r.returncode)
    assert r.stdout == header + expected_row, (data, repr(r.stdout))
```

### 001-csv-profile-us1-distinct-integer-values
Measures FR-003: `distinct` counts distinct integer values rather than distinct text, so `1` and `01` count once, while `min`, `max`, `sum`, and the median use integer values.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
d = tempfile.mkdtemp()
p = os.path.join(d, "in.csv")
with open(p, "wb") as f:
    f.write(b"value\n1\n01\n2\n")
r = subprocess.run([sys.executable, "csvstat.py", p], capture_output=True, timeout=30)
assert r.returncode == 0, r.returncode
assert r.stdout == b"column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,2,1,2,4,1.33,1.00\n", repr(r.stdout)
```
