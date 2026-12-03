# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | 355f032e-5999-53a1-98fd-b4131e472f10 | Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): exact stdout bytes, empty stderr, and exit 0 for a three-row integer column. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | c7e98b00-69d6-5439-a2d3-0b34665ea002 | Measures FR-001 and FR-005: zero arguments and two arguments each exit 2 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | efc9e138-dcde-5478-823d-b7643a194fca | Measures FR-005: a path that does not exist, which the spec treats as unreadable, exits 1 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 17836cc4-2dbc-50e2-a19e-509b81bb5b21 | Measures FR-002 and FR-005: each invalid input (unterminated quote, wrong header, no data records, extra fields, extra column, non-integer value) exits 3 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | aa014875-7c7b-542f-9012-a5f52958d3fc | Measures FR-002: integers matching `-?[0-9]+` (negative, zero, and a value with a leading zero are listed members) are accepted and profiled. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 92ff1aa8-8939-5543-b028-06c715511b23 | Measures FR-002: values outside the set `-?[0-9]+` (leading plus, decimal point, exponent, leading space, non-ASCII digit, non-breaking space) are rejected with exit 3 and are not treated as integers. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 2156d8ae-966e-5a6f-9a76-b897af10fc94 | Measures FR-004: mean and median use exactly two decimals, rounded half away from zero (0.125 becomes 0.13 and -0.125 becomes -0.13, not banker's rounding), and a median of 1.5 prints as 1.50. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | a881dac9-87fd-5c7a-847e-b79f168e0d51 | Measures FR-003: `distinct` counts distinct integer values rather than distinct text, so `1` and `01` count once, while `min`, `max`, `sum`, and the median use integer values. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:32:42+00:00 |
