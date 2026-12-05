# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | c2507c02-2d23-5ae2-9037-b561728e5e9c | <Intent: Measures scenario 1 and FR-003/FR-004: valid integer input produces the specified CSV output with LF endings, a final newline, empty standard error, and exit code 0.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T03:06:32+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | c674d411-357b-5f42-beae-a78b890fc060 | <Intent: Measures scenario 2 and FR-001/FR-005: omitting the required CSV path exits 2, writes no standard output, and emits a diagnostic to standard error.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T03:06:32+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 2bb4ac0a-0b85-5af8-a988-97cd6bd14486 | <Intent: Measures scenario 3 and FR-002/FR-005: a non-integer record makes the input invalid, exits 3, writes no standard output, and emits a diagnostic to standard error.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T03:06:32+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | a786d8ee-65f9-50dd-a7a0-5185a9e68082 | <Intent: Measures the FR-001 single-argument boundary by checking that an extra positional argument is rejected with usage exit 2 and empty standard output.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-05T03:06:32+00:00 |
