# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | 2b927e06-753d-5603-83c1-dad3752d70bf | Intent: Measures scenario 1 (FR-003, FR-004): a file with header `value` and rows 1, 2, 3 produces exactly the two specified output lines, empty stderr, and exit code 0. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
| ~ PREPASSED | speckit/001-csv-profile-us1.md | e6f83801-c7a7-5c3e-8f6a-0d31078973b2 | Intent: Measures FR-001 and FR-005: a missing argument must exit 2 with empty standard output. | yes | PREBUILD_PASSES empty-tree |  |  | green at this block's baseline too, before its code existed — confirm the criterion exercises the story's work | 2026-12-03T22:13:06+00:00 |
| ~ PREPASSED | speckit/001-csv-profile-us1.md | cd2a3261-a28d-5263-8ae9-8395101b09ce | Intent: Measures FR-001 and FR-005: two positional arguments must exit 2 with empty standard output. | yes | PREBUILD_PASSES empty-tree |  |  | green at this block's baseline too, before its code existed — confirm the criterion exercises the story's work | 2026-12-03T22:13:06+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | d53bd6cb-2a58-5874-9e8b-31303792b117 | Intent: Measures FR-005: a nonexistent file path must exit 1 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 79f5d973-3e85-5828-ad21-e0118430e5e7 | Intent: Measures FR-002 and FR-005: a non-integer value (`1.5`) must exit 3 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | a067c40e-e2b7-5058-887b-111663b3b4e3 | Intent: Measures FR-005: a header with no data records must exit 3 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 79d71de4-1a61-52e2-a431-a869cbbbd2dd | Intent: Measures FR-002 closed-set definition: a listed member (negative integer `-5` matching `-?[0-9]+`) is accepted with exit 0. | yes | VALID product-missing | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 75ab3dad-9263-5cd2-b408-13bfc2d26a5b | Intent: Measures FR-002 closed-set definition: a plausible value outside the pattern `-?[0-9]+` (a non-ASCII digit such as Arabic-Indic `٣`) must not be treated as an integer and must exit 3. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:13:06+00:00 |
