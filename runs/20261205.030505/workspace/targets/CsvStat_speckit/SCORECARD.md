# Scorecard: CsvStat_speckit

## Specification

> **NOT YET RUN**
> drydock score spec CsvStat_speckit

## Acceptance

> **PASSED**
> drydock score ac CsvStat_speckit · 2026-12-05T03:06:33.613+00:00

PASS 4   FAIL 0   UNVERIFIED 0   PREPASSED 0   (4 AC total)

## Build

> **RECORDED**
> drydock score build CsvStat_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 178,472 (cached 152,960, output 2,539)   Cache hit rate: 86.9%

## Release

> **RELEASED**
> drydock score release CsvStat_speckit · 2026-12-05T03:07:00.275+00:00

- Verdict: PASSED

CsvStat_speckit: PASSED — 5 of 5

  001-csv-profile/FR-001  MET       csvstat.py: main defines one positional `file` argument; probe: missing and extra arguments both exited 2 with empty stdout
  001-csv-profile/FR-002  MET       csvstat.py: profile checks header equals `["value"]` and validates each record; probe: bad header, extra fields, `1.5`, `+1`, `--1`, and Unicode digit each exited 3
  001-csv-profile/FR-003  MET       csvstat.py: profile assembles the required header and statistics row; probe: input `-1, 0` produced rows=2, distinct=2, min=-1, max=0, sum=-1
  001-csv-profile/FR-004  MET       csvstat.py: _format_ratio rounds ties away from zero and profile appends LF; probe: mean and median were `-0.50`; output ended in LF
  001-csv-profile/FR-005  MET       csvstat.py: main maps argument errors, OSError, and InvalidCsv to the required exit codes; probe: missing/extra argument exited 2, missing file exited 1, invalid inputs exited 3; all had empty stdout and nonempty stderr

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-csv-profile/FR-001 | behavioral | The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file. | MET | csvstat.py: main defines one positional `file` argument; probe: missing and extra arguments both exited 2 with empty stdout |
| 001-csv-profile/FR-002 | behavioral | The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`. | MET | csvstat.py: profile checks header equals `["value"]` and validates each record; probe: bad header, extra fields, `1.5`, `+1`, `--1`, and Unicode digit each exited 3 |
| 001-csv-profile/FR-003 | behavioral | On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median. | MET | csvstat.py: profile assembles the required header and statistics row; probe: input `-1, 0` produced rows=2, distinct=2, min=-1, max=0, sum=-1 |
| 001-csv-profile/FR-004 | behavioral | Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF. | MET | csvstat.py: _format_ratio rounds ties away from zero and profile appends LF; probe: mean and median were `-0.50`; output ended in LF |
| 001-csv-profile/FR-005 | behavioral | A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error. | MET | csvstat.py: main maps argument errors, OSError, and InvalidCsv to the required exit codes; probe: missing/extra argument exited 2, missing file exited 1, invalid inputs exited 3; all had empty stdout and nonempty stderr |
