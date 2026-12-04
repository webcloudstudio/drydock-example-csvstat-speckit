# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | 37fc7b83-8dc0-5004-827e-1a3d33c0ab34 | <Intent: Measures scenario `001-csv-profile-us1-s1` and FR-003/FR-004 by checking the exact output, empty standard error, and successful exit for the specified integer CSV.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T03:10:18+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 47eb5a63-ef3a-5b8d-8eed-ec9f3909b9a2 | <Intent: Measures scenario `001-csv-profile-us1-s2` and FR-001/FR-005 by checking that omitting the required file argument produces exit 2, empty standard output, and a diagnostic.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T03:10:18+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | b593a05a-abdd-5614-83d3-513f2463499a | <Intent: Measures scenario `001-csv-profile-us1-s3` and FR-002/FR-005 by checking that a non-integer record produces exit 3, empty standard output, and a diagnostic.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T03:10:18+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | a118d1cf-d6ea-538f-8f73-411bf9e9a113 | <Intent: Measures FR-001/FR-005 by checking that an extra positional argument is rejected with exit 2, empty standard output, and a diagnostic.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T03:10:18+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 9f893505-f5fe-509c-b52f-000e84e1b780 | <Intent: Measures FR-002/FR-005 by checking that the specified integer syntax accepts a negative integer and rejects a leading-plus value outside `-?[0-9]+`.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T03:10:18+00:00 |
