# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-03T22:32:44.574+00:00

PASS 8   FAIL 0   UNVERIFIED 0   PREPASSED 0   (8 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 187,153 (cached 174,721, output 12,416)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-03T22:44:38.338+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py main(): len(args) != 1 -> EXIT_USAGE; probe: one arg rc=0 with profile output; probe: zero args rc=2 stdout=b''; probe: two args rc=2 stdout=b''
  001-csv-profile/FR-002  MET       csvstat.py:parse_integers header check: header != [HEADER_NAME]; csvstat.py: INTEGER_PATTERN = -?[0-9]+ with fullmatch; probe: 'Value' header rc=3; probe: header-only file rc=3 'no data records'; probe: '+1' rc=3 not an integer; probe: '1.5' rc=3 not an integer
  001-csv-profile/FR-003  MET       csvstat.py OUTPUT_HEADER equals the spec header; csvstat.py profile() builds the fields in spec order with nulls fixed at "0"; probe: 1,2,3 -> value,integer,3,0,3,1,3,6,2.00,2.00; probe: -5,-5,10,-2 -> value,integer,4,0,3,-5,10,-2,-0.50,-3.50 (distinct, sum, mean and median verified by hand)
  001-csv-profile/FR-004  MET       csvstat.py round_half_away_from_zero: floor(|v|*100 + 1/2) with sign applied afterwards; probe: 1,2 -> mean/median 1.50; probe: -1,-2 -> -1.50; probe: 0,0,-1 -> mean -0.33, median 0.00 (no negative zero); probe: 1,2,2 -> mean 1.67; probe: output has no \r and ends with \n
  001-csv-profile/FR-005  MET       csvstat.py EXIT_USAGE=2, EXIT_UNREADABLE=1, EXIT_INVALID=3 and diagnostics via print(..., file=sys.stderr); probe: missing file rc=1 stdout=b'' with stderr message; probe: directory path rc=1 stdout=b''; probe: bad header, no records, zero bytes, extra field, non-integer, non-UTF-8, bad quote, blank line rc=3 stdout=b'' with stderr messages

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py main(): len(args) != 1 -> EXIT_USAGE; probe: one arg rc=0 with profile output; probe: zero args rc=2 stdout=b''; probe: two args rc=2 stdout=b'' |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py:parse_integers header check: header != [HEADER_NAME]; csvstat.py: INTEGER_PATTERN = -?[0-9]+ with fullmatch; probe: 'Value' header rc=3; probe: header-only file rc=3 'no data records'; probe: '+1' rc=3 not an integer; probe: '1.5' rc=3 not an integer |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py OUTPUT_HEADER equals the spec header; csvstat.py profile() builds the fields in spec order with nulls fixed at "0"; probe: 1,2,3 -> value,integer,3,0,3,1,3,6,2.00,2.00; probe: -5,-5,10,-2 -> value,integer,4,0,3,-5,10,-2,-0.50,-3.50 (distinct, sum, mean and median verified by hand) |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py round_half_away_from_zero: floor(/v/*100 + 1/2) with sign applied afterwards; probe: 1,2 -> mean/median 1.50; probe: -1,-2 -> -1.50; probe: 0,0,-1 -> mean -0.33, median 0.00 (no negative zero); probe: 1,2,2 -> mean 1.67; probe: output has no \r and ends with \n |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | csvstat.py EXIT_USAGE=2, EXIT_UNREADABLE=1, EXIT_INVALID=3 and diagnostics via print(..., file=sys.stderr); probe: missing file rc=1 stdout=b'' with stderr message; probe: directory path rc=1 stdout=b''; probe: bad header, no records, zero bytes, extra field, non-integer, non-UTF-8, bad quote, blank line rc=3 stdout=b'' with stderr messages |

**Ranked improvements:**
1. The spec at specs/001-csv-profile/spec.md is not in the tree, so the criteria cannot be traced to a file in the repository; commit the spec alongside the code.
2. README.md does not document how to run the CLI or its exit codes; add a usage section that matches the module docstring.
3. No test covers the half-away-from-zero boundary (for example, a mean of 0.125 should print 0.13 and -0.125 should print -0.13); add one so FR-004's rounding rule is pinned by the suite.
