# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-csv-profile-us1.md | c7a60446-ccee-5251-93a4-f4bf2b1caf3d | Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): valid input gives the exact two-line output with LF endings, empty stderr, and exit 0. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | e2bf24a3-e7cb-5cd3-af14-aac4551a85e5 | Measures scenario 001-csv-profile-us1-s2 (FR-001, FR-005): running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 855024a0-cd17-5f6a-b91e-83785a7ec332 | Measures scenario 001-csv-profile-us1-s3 (FR-002, FR-005): a non-integer value such as `1.5` exits 3, writes nothing to stdout, and writes a diagnostic to stderr. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 70c3914f-e4e3-580b-b930-5cbc971b2e53 | Measures FR-001 and FR-005: two positional arguments, each naming an existing file, exit 2 with empty stdout, so the CLI does not accept more than one path. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 168613b9-0546-5293-9dab-fd340dc7a6d1 | Measures FR-005: a path that cannot be read as a file (here, one that does not exist in the working directory) exits 1 with empty stdout. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | f975470f-544c-5dee-91ef-da591fdb1269 | Measures FR-002 (`-?[0-9]+`) and FR-003: a negative integer is accepted and contributes to min, sum, and the mean and median fields. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | febc7202-1aba-5da6-965d-08677def11db | Measures FR-002 (closed pattern `-?[0-9]+`): a leading plus sign and a trailing non-breaking space are not integers, so each exits 3 with empty stdout. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | 614022f1-c6a4-57af-9a7f-60b9a5acd343 | Measures FR-004 (two decimals, rounded half away from zero) on mean values of exactly 0.125 and -0.125, which must become 0.13 and -0.13. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
| ✓ PASS | speckit/001-csv-profile-us1.md | a21c9f58-7f49-55df-bc40-8dc4ca3dfa6a | Measures FR-002 and FR-005: a file with no data records, a wrong header, or an extra field each exits 3 with empty stdout and a diagnostic on stderr. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-24T03:49:05+00:00 |
