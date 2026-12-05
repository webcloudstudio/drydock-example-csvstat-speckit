# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-05T01:59:16.877+00:00

PASS 10   FAIL 0   UNVERIFIED 0   PREPASSED 0   (10 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 343,972 (cached 327,703, output 16,245)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-05T01:59:51.711+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py main(): `if len(args) != 1` fails with EXIT_USAGE; probe: single valid path ok.csv returned rc 0 with a profile; probe: missing_arg (no args) returned rc 2, empty stdout; probe: extra_arg (two files) returned rc 2, empty stdout
  001-csv-profile/FR-002  MET       csvstat.py read_values(): `rows[0] != EXPECTED_HEADER` rejects other headers; csvstat.py read_values(): `if not values` rejects header-only input; csvstat.py read_values(): `INTEGER_PATTERN.fullmatch(field)` with pattern -?[0-9]+; probe: bad_header ('val' and 'value,other') rc 3; no_records rc 3; probe: '1.5', '+1', ' 1' rc 3 with 'not an integer' on stderr; probe: '-0', '007', and 60-digit integers accepted and profiled correctly
  001-csv-profile/FR-003  MET       csvstat.py OUTPUT_HEADER and profile_values() emit value,integer,count,0,distinct,min,max,sum,mean,median; probe: [1,2,3,4] -> value,integer,4,0,4,1,4,10,2.50,2.50; probe: [1,2,2] -> value,integer,3,0,2,1,2,5,1.67,2.00 (distinct=2, median=2.00); probe: [-1,-2] -> value,integer,2,0,2,-2,-1,-3,-1.50,-1.50; probe: 60-digit value plus 1 -> sum and mean computed exactly with no overflow
  001-csv-profile/FR-004  MET       csvstat.py _round_div_half_away() rounds magnitude up when 2*remainder >= denominator, then reapplies sign; probe: eight values with one -1 and seven 0s -> mean -0.13 (tie rounded away from zero); probe: eight values with one 1 and seven 0s -> mean 0.13; probe: [0,1] -> mean 0.50, median 0.50; all-same -5 -> -5.00; probe: stdout contained no CR and always ended with LF across all valid cases
  001-csv-profile/FR-005  MET       probe: missing and extra argument -> rc 2, stdout empty, message on stderr; probe: nonexistent path and directory path -> rc 1 (OSError mapped to UnreadableInputError), stdout empty; probe: bad header, no records, extra field, non-integer, blank line, unterminated quote -> rc 3, stdout empty; csvstat.py _fail() writes to sys.stderr; render_profile is only reached on success

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py main(): `if len(args) != 1` fails with EXIT_USAGE; probe: single valid path ok.csv returned rc 0 with a profile; probe: missing_arg (no args) returned rc 2, empty stdout; probe: extra_arg (two files) returned rc 2, empty stdout |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py read_values(): `rows[0] != EXPECTED_HEADER` rejects other headers; csvstat.py read_values(): `if not values` rejects header-only input; csvstat.py read_values(): `INTEGER_PATTERN.fullmatch(field)` with pattern -?[0-9]+; probe: bad_header ('val' and 'value,other') rc 3; no_records rc 3; probe: '1.5', '+1', ' 1' rc 3 with 'not an integer' on stderr; probe: '-0', '007', and 60-digit integers accepted and profiled correctly |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py OUTPUT_HEADER and profile_values() emit value,integer,count,0,distinct,min,max,sum,mean,median; probe: [1,2,3,4] -> value,integer,4,0,4,1,4,10,2.50,2.50; probe: [1,2,2] -> value,integer,3,0,2,1,2,5,1.67,2.00 (distinct=2, median=2.00); probe: [-1,-2] -> value,integer,2,0,2,-2,-1,-3,-1.50,-1.50; probe: 60-digit value plus 1 -> sum and mean computed exactly with no overflow |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py _round_div_half_away() rounds magnitude up when 2*remainder >= denominator, then reapplies sign; probe: eight values with one -1 and seven 0s -> mean -0.13 (tie rounded away from zero); probe: eight values with one 1 and seven 0s -> mean 0.13; probe: [0,1] -> mean 0.50, median 0.50; all-same -5 -> -5.00; probe: stdout contained no CR and always ended with LF across all valid cases |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | probe: missing and extra argument -> rc 2, stdout empty, message on stderr; probe: nonexistent path and directory path -> rc 1 (OSError mapped to UnreadableInputError), stdout empty; probe: bad header, no records, extra field, non-integer, blank line, unterminated quote -> rc 3, stdout empty; csvstat.py _fail() writes to sys.stderr; render_profile is only reached on success |

**Ranked improvements:**
1. Put the spec at specs/001-csv-profile/spec.md in the tree. It is absent here, so these criteria can be checked only against the facts, not against the source spec.
2. Decide whether a UTF-8 BOM before `value` should be accepted. It is currently rejected as an incorrect header (exit 3). Add a stated rule and a test either way.
3. State the exit code for invalid UTF-8 content. It currently exits 3 as invalid CSV, while an unreadable file exits 1. The spec does not settle which applies.
4. Add a command-level test covering each exit code and the empty-stdout rule. The existing pytest suite was not inspected for this, and a single runnable check would let these trials be graded by a command instead of a probe.
