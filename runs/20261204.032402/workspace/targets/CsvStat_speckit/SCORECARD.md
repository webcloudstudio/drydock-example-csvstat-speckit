# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-04T03:26:22.560+00:00

PASS 13   FAIL 0   UNVERIFIED 0   PREPASSED 0   (13 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 341,596 (cached 327,880, output 13,692)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-04T03:26:50.096+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py main(): len(args) != 1 returns EXIT_USAGE (2) after writing usage to stderr only; probe: one arg -> exit 0 with profile on stdout; probe: zero args -> exit 2, stdout b'', stderr 'usage: csvstat.py FILE'; probe: two args -> exit 2, stdout b''; probe: three args -> exit 2, stdout b''
  001-csv-profile/FR-002  MET       csvstat.py parse_values(): header != ['value'] check; INTEGER_PATTERN = r'-?[0-9]+' with fullmatch; probe: 'Value', 'amount', 'value,extra' headers -> exit 3; probe: header-only input -> exit 3 'no data records'; probe: 1.5, +1, 1e3 -> exit 3 'not an integer'; probe: -7 and 0 accepted -> exit 0, min -7, max 0
  001-csv-profile/FR-003  MET       probe: input 1,2,3 -> 'column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n'; probe: input 1,2,2 -> row 'value,integer,3,0,2,1,2,5,1.67,2.00' (distinct counts repeats once); probe: single value 7 -> 'value,integer,1,0,1,7,7,7,7.00,7.00'; csvstat.py render(): OUTPUT_HEADER and row field order match the criterion
  001-csv-profile/FR-004  MET       probe: mean 1/8 -> '0.13'; mean -1/8 -> '-0.13' (half away from zero); probe: mean of 1000 values summing to -1 -> '0.00' (no '-0.00'); probe: median 1.5 -> '1.50'; mean 1.67 for 1,2,2; probe: 9007199254740993 -> min/max/sum printed exactly as integers; csvstat.py render(): csv.writer(lineterminator='\n'); probe output had no b'\r' and ended in b'\n'
  001-csv-profile/FR-005  MET       probe: missing file and directory path -> exit 1, stdout b'', stderr 'csvstat: cannot read ...'; probe: chmod 000 file (running as uid 1000) -> exit 1, stdout b''; probe: 'Value' header, empty data, '1,2' extra field, '1.5' non-integer, blank line -> exit 3, stdout b'', stderr populated; probe: invalid UTF-8 byte 0xff -> exit 3, stdout b''; probe: unterminated quote and NUL byte -> exit 3, stdout b'' (caught by the integer check, so exit code is correct); probe: wrong arg counts -> exit 2, stdout b''

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py main(): len(args) != 1 returns EXIT_USAGE (2) after writing usage to stderr only; probe: one arg -> exit 0 with profile on stdout; probe: zero args -> exit 2, stdout b'', stderr 'usage: csvstat.py FILE'; probe: two args -> exit 2, stdout b''; probe: three args -> exit 2, stdout b'' |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py parse_values(): header != ['value'] check; INTEGER_PATTERN = r'-?[0-9]+' with fullmatch; probe: 'Value', 'amount', 'value,extra' headers -> exit 3; probe: header-only input -> exit 3 'no data records'; probe: 1.5, +1, 1e3 -> exit 3 'not an integer'; probe: -7 and 0 accepted -> exit 0, min -7, max 0 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | probe: input 1,2,3 -> 'column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n'; probe: input 1,2,2 -> row 'value,integer,3,0,2,1,2,5,1.67,2.00' (distinct counts repeats once); probe: single value 7 -> 'value,integer,1,0,1,7,7,7,7.00,7.00'; csvstat.py render(): OUTPUT_HEADER and row field order match the criterion |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | probe: mean 1/8 -> '0.13'; mean -1/8 -> '-0.13' (half away from zero); probe: mean of 1000 values summing to -1 -> '0.00' (no '-0.00'); probe: median 1.5 -> '1.50'; mean 1.67 for 1,2,2; probe: 9007199254740993 -> min/max/sum printed exactly as integers; csvstat.py render(): csv.writer(lineterminator='\n'); probe output had no b'\r' and ended in b'\n' |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | probe: missing file and directory path -> exit 1, stdout b'', stderr 'csvstat: cannot read ...'; probe: chmod 000 file (running as uid 1000) -> exit 1, stdout b''; probe: 'Value' header, empty data, '1,2' extra field, '1.5' non-integer, blank line -> exit 3, stdout b'', stderr populated; probe: invalid UTF-8 byte 0xff -> exit 3, stdout b''; probe: unterminated quote and NUL byte -> exit 3, stdout b'' (caught by the integer check, so exit code is correct); probe: wrong arg counts -> exit 2, stdout b'' |

**Ranked improvements:**
1. The spec file cited by every criterion (specs/001-csv-profile/spec.md) is not in the build tree, so the criteria cannot be traced to the repo; ship the spec or link it from the README.
2. A malformed quoted field (e.g. `value` then `"1` with no closing quote) reports 'not an integer: '1\n'' rather than a CSV syntax error; the message is misleading though the exit code 3 is correct.
3. Add a CLI test suite that asserts these exit codes and streams end-to-end; the existing pytest file already covers most of them, which would make these criteria checkable by command instead of by probe.
