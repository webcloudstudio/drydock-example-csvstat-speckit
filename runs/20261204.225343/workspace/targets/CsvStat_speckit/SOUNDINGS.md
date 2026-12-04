# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | 3af41a4d-a3e8-5989-86de-98b8896713dd | <Intent: Measures scenario `001-csv-profile-us1-s1` and requirements FR-003 and FR-004 by checking the exact output bytes, empty standard error, and successful exit for a valid integer CSV.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T22:55:40+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | b33dd772-508d-5908-9f2b-3dc24eb68e09 | <Intent: Measures scenario `001-csv-profile-us1-s2` and requirements FR-001 and FR-005 by checking the no-argument usage error response.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T22:55:40+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 932b8f0b-bb80-596e-9088-39d9f545bd17 | <Intent: Measures scenario `001-csv-profile-us1-s3` and requirements FR-002 and FR-005 by checking that a non-integer value is rejected with a diagnostic and no output.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T22:55:40+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 0ec3cd19-a2d6-5dd0-8f38-7ba63ef157a0 | <Intent: Measures FR-001 and FR-005 by checking that an extra positional argument is rejected as a usage error with no standard output.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T22:55:40+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | b3d2487a-2e6d-51cd-8269-abcd45e5eb56 | <Intent: Measures FR-002 and FR-005 by checking that a CSV with a header other than the required `value` is rejected with exit code 3, empty standard output, and a diagnostic on standard error.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T22:55:40+00:00 |
