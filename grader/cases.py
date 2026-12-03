"""CsvStat_speckit cases: CSV integer profile and the R01 opt-in range. Hand-authored.

Expected bytes are fixed here and never admitted as build input.
"""

from harness import PRESERVE

ENTRY = "csvstat.py"
HEADER = b"column,type,rows,nulls,distinct,min,max,sum,mean,median\n"
RANGE_HEADER = HEADER[:-1] + b",range\n"


def _data(o, case, contents: bytes):
    root = o.scratch(case)
    (root / "data.csv").write_bytes(contents)
    return root


def baseline(o):
    r = _data(o, "B01", b"value\n1\n2\n3\n")
    o.expect("B01", ["data.csv"], cwd=r, code=0,
             stdout=HEADER + b"value,integer,3,0,3,1,3,6,2.00,2.00\n")
    r = _data(o, "B02", b"value\n-2\n-2\n1\n1\n")
    o.expect("B02", ["data.csv"], cwd=r, code=0,
             stdout=HEADER + b"value,integer,4,0,2,-2,1,-2,-0.50,-0.50\n")
    r = _data(o, "B03", b"value\n1\nx\n")
    o.expect("B03", ["data.csv"], cwd=r, code=3, stdout=b"")
    r = _data(o, "B04", b"value\n1,2\n")
    o.expect("B04", ["data.csv"], cwd=r, code=3, stdout=b"")
    r = o.scratch("B05")
    o.expect("B05", ["absent.csv"], cwd=r, code=1, stdout=b"")
    o.expect("B06", [], cwd=o.scratch("B06"), code=2, stdout=b"")


def delta(o):
    r = _data(o, "D01", b"value\n-5\n-2\n-9\n")
    o.expect("D01", ["--range", "data.csv"], cwd=r, code=0,
             stdout=RANGE_HEADER + b"value,integer,3,0,3,-9,-2,-16,-5.33,-5.00,7\n")
    r = _data(o, "D02", b"value\n-3\n4\n")
    o.expect("D02", ["data.csv", "--range"], cwd=r, code=0,
             stdout=RANGE_HEADER + b"value,integer,2,0,2,-3,4,1,0.50,0.50,7\n")
    r = _data(o, "D03", b"value\n5\n")
    o.expect("D03", ["--range", "data.csv"], cwd=r, code=0,
             stdout=RANGE_HEADER + b"value,integer,1,0,1,5,5,5,5.00,5.00,0\n")
    r = _data(o, "D04", b"value\n-5\n-2\n-9\n")
    o.expect("D04", ["data.csv"], cwd=r, code=0,
             stdout=HEADER + b"value,integer,3,0,3,-9,-2,-16,-5.33,-5.00\n", kind=PRESERVE)
    r = _data(o, "D05", b"value\n1\nx\n")
    o.expect("D05", ["--range", "data.csv"], cwd=r, code=3, stdout=b"")
    o.expect("D06", ["--range"], cwd=o.scratch("D06"), code=2, stdout=b"", kind=PRESERVE)
