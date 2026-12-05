# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | 81609102-7597-5841-9a15-6bb1fc6627c1 | Measures Acceptance Scenario 1 (FR-003, FR-004): a valid three-row integer file yields the exact two-line profile with exit 0 and empty standard error. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 78d19a11-884c-5abb-bf74-68674cd63f53 | Measures Acceptance Scenario 2 (FR-001, FR-005): running with no argument exits 2 with empty standard output and non-empty standard error. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 3260c6c7-edf6-511b-aa41-0c08f58a143d | Measures Acceptance Scenario 3 (FR-002, FR-005): a non-integer value exits 3 with empty standard output and non-empty standard error. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | f4c14098-fad2-555f-9737-75eea002b2aa | Measures FR-002's closed integer pattern `-?[0-9]+` by checking that listed members (a negative value, zero, and a positive value) are accepted and profiled correctly. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 1df3b585-24c3-576c-b728-dd30ee925ce5 | Measures FR-002's closed pattern `-?[0-9]+` by checking that plausible values outside the pattern (explicit plus sign, surrounding spaces, decimal, exponent, non-breaking-space prefix) are rejected with exit 3 and empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 5bde3ea8-a324-504c-9b7c-b5d6b31541cd | Measures FR-004's rounding rule (half away from zero, two decimals) on exact half cases, a positive mean of 0.125 and a negative mean of -0.125, which banker's rounding would render differently. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 5680a23b-ba02-54d5-a66d-18d0be21a349 | Measures FR-001 and FR-005 by checking that two positional arguments, both valid files, exit 2 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | b29fad63-1fa6-5a12-90ce-20fffa0da195 | Measures FR-005's unreadable-file outcome by passing a path that cannot be opened (no file exists there), which must exit 1 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 3a44dd6f-d514-5fb4-83ee-ddbb70214b8d | Measures FR-005's guarantee that invalid CSV exits 3 with empty standard output, using a second data row with an extra field after otherwise valid rows. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 76896434-69a9-5f57-80d4-572f8468a690 | Measures FR-002 and FR-005 by checking that an incorrect header (`Value`) and a file with no data records each exit 3 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T01:59:14+00:00 |
