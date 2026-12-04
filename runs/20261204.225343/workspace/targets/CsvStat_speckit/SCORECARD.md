# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-04T22:55:41.499+00:00

PASS 5   FAIL 0   UNVERIFIED 0   PREPASSED 0   (5 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 161,911 (cached 130,432, output 3,216)   Cache hit rate: 82.2%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-04T22:56:09.360+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py:52-55 checks that the argument count is exactly one; probe: zero and two arguments returned 2 with empty stdout; one path ran successfully
  001-csv-profile/FR-002  MET       csvstat.py:25-39 validates the header, each single-field record, integer grammar, and nonempty data; probe: wrong and extra-column headers, empty data, extra fields, `+1`, and a non-ASCII digit returned 3
  001-csv-profile/FR-003  MET       csvstat.py:12 defines the required output header; csvstat.py:42-50 builds the profile row in the required field order; probe: values -1 and 0 produced the expected counts, extrema, sum, mean, and median
  001-csv-profile/FR-004  MET       csvstat.py:15-21 formats rational values to two decimals and rounds ties away from zero; csvstat.py:50 emits LF line endings and a final LF; probe: output for -1 and 0 contained -0.50 for both mean and median and ended in LF
  001-csv-profile/FR-005  MET       csvstat.py:52-68 handles argument errors as 2, OSError as 1, and InvalidInput as 3; probe: no/extra arguments returned 2, a directory path returned 1, and invalid CSV cases returned 3; each had empty stdout and nonempty stderr

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py:52-55 checks that the argument count is exactly one; probe: zero and two arguments returned 2 with empty stdout; one path ran successfully |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py:25-39 validates the header, each single-field record, integer grammar, and nonempty data; probe: wrong and extra-column headers, empty data, extra fields, `+1`, and a non-ASCII digit returned 3 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py:12 defines the required output header; csvstat.py:42-50 builds the profile row in the required field order; probe: values -1 and 0 produced the expected counts, extrema, sum, mean, and median |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py:15-21 formats rational values to two decimals and rounds ties away from zero; csvstat.py:50 emits LF line endings and a final LF; probe: output for -1 and 0 contained -0.50 for both mean and median and ended in LF |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | csvstat.py:52-68 handles argument errors as 2, OSError as 1, and InvalidInput as 3; probe: no/extra arguments returned 2, a directory path returned 1, and invalid CSV cases returned 3; each had empty stdout and nonempty stderr |
