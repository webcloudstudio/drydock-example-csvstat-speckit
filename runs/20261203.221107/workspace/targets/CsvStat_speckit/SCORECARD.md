# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-03T22:13:07.631+00:00

PASS 6   FAIL 0   UNVERIFIED 0   PREPASSED 2   (8 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 457,271 (cached 439,362, output 17,877)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-03T22:13:33.402+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py:run() rejects len(argv) != 1 with EXIT_USAGE; probe: argc 0, 2 and 3 each returned exit 2 with empty stdout; probe: a single valid path returned exit 0 with the profile
  001-csv-profile/FR-002  MET       csvstat.py:parse_values() checks header == ['value'], INTEGER_PATTERN = r"-?[0-9]+" with fullmatch, and requires at least one value; probe: 'value\n1\n2\n3\n' exit 0; 'column' header, 'value,other' header, '+1', '1.5' and header-only each exit 3
  001-csv-profile/FR-003  MET       csvstat.py:OUTPUT_HEADER = 'column,type,rows,nulls,distinct,min,max,sum,mean,median'; profile() builds value,integer,rows,0,distinct,min,max,sum,mean,median; probe: 1,2,3 produced 'value,integer,3,0,3,1,3,6,2.00,2.00' under the exact header; probe: duplicate-heavy input with 8 rows produced distinct=2 and nulls=0
  001-csv-profile/FR-004  MET       csvstat.py:round_half_away_from_zero_hundredths() computes floor(|x*100| + 1/2) and reapplies the sign; probe: mean 0.125 printed 0.13 and -0.125 printed -0.13 (tie away from zero); probe: even-count median of [0,0,0,1] printed 0.00 and CRLF input produced output with no b'\r' and a trailing b'\n'; probe: 40-digit integer printed in full base-10 digits
  001-csv-profile/FR-005  MET       probe: missing/extra argument exit 2, stdout empty, message on stderr; probe: nonexistent file and a directory path both exit 1 with empty stdout; probe: empty file, header-only, extra field, '1.5', '+1', embedded-newline field, unterminated quote, NUL byte, and wrong header all exit 3 with empty stdout; probe: non-UTF-8 bytes exit 3 with empty stdout and a stderr message

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py:run() rejects len(argv) != 1 with EXIT_USAGE; probe: argc 0, 2 and 3 each returned exit 2 with empty stdout; probe: a single valid path returned exit 0 with the profile |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py:parse_values() checks header == ['value'], INTEGER_PATTERN = r"-?[0-9]+" with fullmatch, and requires at least one value; probe: 'value\n1\n2\n3\n' exit 0; 'column' header, 'value,other' header, '+1', '1.5' and header-only each exit 3 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py:OUTPUT_HEADER = 'column,type,rows,nulls,distinct,min,max,sum,mean,median'; profile() builds value,integer,rows,0,distinct,min,max,sum,mean,median; probe: 1,2,3 produced 'value,integer,3,0,3,1,3,6,2.00,2.00' under the exact header; probe: duplicate-heavy input with 8 rows produced distinct=2 and nulls=0 |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py:round_half_away_from_zero_hundredths() computes floor(/x*100/ + 1/2) and reapplies the sign; probe: mean 0.125 printed 0.13 and -0.125 printed -0.13 (tie away from zero); probe: even-count median of [0,0,0,1] printed 0.00 and CRLF input produced output with no b'\r' and a trailing b'\n'; probe: 40-digit integer printed in full base-10 digits |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | probe: missing/extra argument exit 2, stdout empty, message on stderr; probe: nonexistent file and a directory path both exit 1 with empty stdout; probe: empty file, header-only, extra field, '1.5', '+1', embedded-newline field, unterminated quote, NUL byte, and wrong header all exit 3 with empty stdout; probe: non-UTF-8 bytes exit 3 with empty stdout and a stderr message |

**Ranked improvements:**
1. The trials cite specs/001-csv-profile/spec.md, which is not in the tree. Commit the spec so the criteria can be traced to their source text.
2. A UTF-8 BOM before `value` is rejected with exit 3 as an incorrect header. Decide whether the BOM should be accepted or rejected, and add a test that pins the decision; no current test covers it.
3. Non-UTF-8 input exits 3 and not 1. FR-005 says unreadable exits 1, so the spec should state that a decode failure counts as invalid content. The current test asserts this but the criterion text does not.
