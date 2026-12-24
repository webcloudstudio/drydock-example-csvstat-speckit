# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-24T03:49:06.888+00:00

PASS 9   FAIL 0   UNVERIFIED 0   PREPASSED 0   (9 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 291,146 (cached 275,027, output 16,099)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-24T03:49:42.615+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py:122-124 rejects any argv length other than 1 with EXIT_USAGE and no stdout; probe: fr1_no_args rc=2 stdout='' ; fr1_two_args rc=2 stdout='' ; fr1_three_args rc=2 stdout=''; probe: fr1_one_arg rc=0 with a full profile on stdout
  001-csv-profile/FR-002  MET       csvstat.py:27-29 defines COLUMN_NAME 'value' and INTEGER_PATTERN r'-?[0-9]+'; csvstat.py:53-54 requires rows[0] == ['value']; csvstat.py:57-58 requires at least one record; csvstat.py:67-69 uses INTEGER_PATTERN.fullmatch before int(field); probe: fr2_other_header rc=3 ; fr2_two_cols_header rc=3 ; fr2_no_records rc=3 ; fr2_float (1.0) rc=3 ; fr2_plus (+1) rc=3 ; fr2_exp (1e3) rc=3 ; fr2_space ( 1) rc=3; probe: fr2_negzero (-0) rc=0 ; fr2_many (-5,10,0) rc=0 with rows=3
  001-csv-profile/FR-003  MET       csvstat.py:27 HEADER_LINE equals the spec header; csvstat.py:86-98 builds the fields in the specified order and returns header + row + LF; probe: fr3_exact stdout == 'column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n' for input 1,2,3 (rc=0, stderr empty); probe: fr2_many row 'value,integer,3,0,3,-5,10,5,1.67,0.00' has correct count, distinct, min, max, sum, mean, and median by hand
  001-csv-profile/FR-004  MET       csvstat.py:36-43 format_fixed_two uses floor(|v|*100 + 1/2) and applies the sign afterward, giving half-away-from-zero rounding; csvstat.py:131 writes bytes via sys.stdout.buffer, and profile() at csvstat.py:98 joins with '\n' only; probe: fr4_half_up_pos mean 0.01 ; fr4_half_up_neg mean -0.01 ; fr4_eighth mean 0.13 ; fr4_median_half median 2.50; probe: fr4_crlf_input stdout contains no CR and ends with a single LF
  001-csv-profile/FR-005  MET       csvstat.py:122-124 usage error returns EXIT_USAGE=2 ; csvstat.py:108-110 OSError returns EXIT_UNREADABLE=1 with message to stderr; csvstat.py:50-51 csv.Error and csvstat.py:53-69 header, record, field, and integer checks all raise InvalidInputError, mapped to EXIT_INVALID=3 at csvstat.py:114-115; csvstat.py:127-128 writes diagnostics to stderr; stdout is only written on success at csvstat.py:129-132; probe: fr5_missing_file rc=1 stdout='' stderr 48 bytes ; fr5_directory rc=1 stdout='' ; fr5_unterminated_quote rc=3 ; fr5_nul rc=3 ; fr5_empty_file rc=3 ; fr5_extra_field rc=3 ; fr5_nonint rc=3 ; fr5_blank_line rc=3 ; all with stdout=''

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py:122-124 rejects any argv length other than 1 with EXIT_USAGE and no stdout; probe: fr1_no_args rc=2 stdout='' ; fr1_two_args rc=2 stdout='' ; fr1_three_args rc=2 stdout=''; probe: fr1_one_arg rc=0 with a full profile on stdout |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py:27-29 defines COLUMN_NAME 'value' and INTEGER_PATTERN r'-?[0-9]+'; csvstat.py:53-54 requires rows[0] == ['value']; csvstat.py:57-58 requires at least one record; csvstat.py:67-69 uses INTEGER_PATTERN.fullmatch before int(field); probe: fr2_other_header rc=3 ; fr2_two_cols_header rc=3 ; fr2_no_records rc=3 ; fr2_float (1.0) rc=3 ; fr2_plus (+1) rc=3 ; fr2_exp (1e3) rc=3 ; fr2_space ( 1) rc=3; probe: fr2_negzero (-0) rc=0 ; fr2_many (-5,10,0) rc=0 with rows=3 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py:27 HEADER_LINE equals the spec header; csvstat.py:86-98 builds the fields in the specified order and returns header + row + LF; probe: fr3_exact stdout == 'column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n' for input 1,2,3 (rc=0, stderr empty); probe: fr2_many row 'value,integer,3,0,3,-5,10,5,1.67,0.00' has correct count, distinct, min, max, sum, mean, and median by hand |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py:36-43 format_fixed_two uses floor(/v/*100 + 1/2) and applies the sign afterward, giving half-away-from-zero rounding; csvstat.py:131 writes bytes via sys.stdout.buffer, and profile() at csvstat.py:98 joins with '\n' only; probe: fr4_half_up_pos mean 0.01 ; fr4_half_up_neg mean -0.01 ; fr4_eighth mean 0.13 ; fr4_median_half median 2.50; probe: fr4_crlf_input stdout contains no CR and ends with a single LF |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | csvstat.py:122-124 usage error returns EXIT_USAGE=2 ; csvstat.py:108-110 OSError returns EXIT_UNREADABLE=1 with message to stderr; csvstat.py:50-51 csv.Error and csvstat.py:53-69 header, record, field, and integer checks all raise InvalidInputError, mapped to EXIT_INVALID=3 at csvstat.py:114-115; csvstat.py:127-128 writes diagnostics to stderr; stdout is only written on success at csvstat.py:129-132; probe: fr5_missing_file rc=1 stdout='' stderr 48 bytes ; fr5_directory rc=1 stdout='' ; fr5_unterminated_quote rc=3 ; fr5_nul rc=3 ; fr5_empty_file rc=3 ; fr5_extra_field rc=3 ; fr5_nonint rc=3 ; fr5_blank_line rc=3 ; all with stdout='' |

**Ranked improvements:**
1. FR-005 is ambiguous about a file that exists but is not valid UTF-8: the code exits 3 (csvstat.py:106-107) while the spec's 'unreadable file exits 1' could be read to cover it. State explicitly that bytes which fail UTF-8 decoding exit 3, so the rule has one reading.
2. The spec file specs/001-csv-profile/spec.md is not tracked in the build tree, so these Sea Trials cannot be traced to a committed source. Commit the spec alongside the code so the criteria have a checkable origin.
3. All five Sea Trials are verification 'evidence' with no command. Add a single command-backed conformance check (for example, running tests/test_csvstat.py or the grader) mapped to each FR so a regression is a red gate rather than a fresh probe. I did not run pytest; the only governed gate pinned in the facts is baseline.py (6/6 PASS).
4. Several FR-005 cases (unreadable file with permission denied, NUL byte, unterminated quote) are only covered as exit-code checks. Add an explicit permission-denied case for exit 1, which I could not test when running as root.
