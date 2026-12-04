# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-04T03:10:19.656+00:00

PASS 5   FAIL 0   UNVERIFIED 0   PREPASSED 0   (5 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 525,426 (cached 458,496, output 6,640)   Cache hit rate: 88.4%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-04T03:11:02.156+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py:55-57 adds one positional `file` argument; probe: missing and extra argument cases both returned 2 with empty stdout
  001-csv-profile/FR-002  MET       csvstat.py:20 defines the integer pattern; csvstat.py:37-42 checks the exact header and each one-field integer row; probe: bad header, extra field, plus sign, and empty data each returned 3
  001-csv-profile/FR-003  MET       csvstat.py:17 defines the required header; csvstat.py:52-56 builds the statistics row; probe: `value\n-2\n-1\n` produced the expected two-line profile
  001-csv-profile/FR-004  MET       csvstat.py:25-31 rounds rational values to two places with ties away from zero; probe: output ended in LF and reported `-1.50` for the negative tie case
  001-csv-profile/FR-005  MET       csvstat.py:58-69 maps unreadable files to 1 and invalid input to 3; probe: missing and extra arguments returned 2; missing file returned 1; malformed UTF-8, header, empty data, extra field, and non-integer each returned 3

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py:55-57 adds one positional `file` argument; probe: missing and extra argument cases both returned 2 with empty stdout |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py:20 defines the integer pattern; csvstat.py:37-42 checks the exact header and each one-field integer row; probe: bad header, extra field, plus sign, and empty data each returned 3 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py:17 defines the required header; csvstat.py:52-56 builds the statistics row; probe: `value\n-2\n-1\n` produced the expected two-line profile |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py:25-31 rounds rational values to two places with ties away from zero; probe: output ended in LF and reported `-1.50` for the negative tie case |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | csvstat.py:58-69 maps unreadable files to 1 and invalid input to 3; probe: missing and extra arguments returned 2; missing file returned 1; malformed UTF-8, header, empty data, extra field, and non-integer each returned 3 |
