# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-23
- resulting state: closed/verified
- story points (combined assembled cost): 5685
- execution id: 20261224.034755.189Z-31f58d17

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-csv-profile-us1.md (SP 3140)
- context: specs/001-csv-profile/spec.md (SP 773)
- context: specs/001-csv-profile/plan.md (SP 115)
- context: .specify/memory/constitution.md (SP 65)

## Build directory changes
- csvstat.py
- tests/test_csvstat.py

## Pre-build acceptance observation
- RED: c7a60446-ccee-5251-93a4-f4bf2b1caf3d (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): valid input gives the exact two-line output with LF endings, empty stderr, and exit 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c7a60446-ccee-5251-93a4-f4bf2b1caf3d.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: e2bf24a3-e7cb-5cd3-af14-aac4551a85e5 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s2 (FR-001, FR-005): running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e2bf24a3-e7cb-5cd3-af14-aac4551a85e5.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: 855024a0-cd17-5f6a-b91e-83785a7ec332 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s3 (FR-002, FR-005): a non-integer value such as `1.5` exits 3, writes nothing to stdout, and writes a diagnostic to stderr.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "855024a0-cd17-5f6a-b91e-83785a7ec332.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: 70c3914f-e4e3-580b-b930-5cbc971b2e53 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005: two positional arguments, each naming an existing file, exit 2 with empty stdout, so the CLI does not accept more than one path.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "70c3914f-e4e3-580b-b930-5cbc971b2e53.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: 168613b9-0546-5293-9dab-fd340dc7a6d1 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005: a path that cannot be read as a file (here, one that does not exist in the working directory) exits 1 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "168613b9-0546-5293-9dab-fd340dc7a6d1.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: f975470f-544c-5dee-91ef-da591fdb1269 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 (`-?[0-9]+`) and FR-003: a negative integer is accepted and contributes to min, sum, and the mean and median fields.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f975470f-544c-5dee-91ef-da591fdb1269.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: febc7202-1aba-5da6-965d-08677def11db (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 (closed pattern `-?[0-9]+`): a leading plus sign and a trailing non-breaking space are not integers, so each exits 3 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "febc7202-1aba-5da6-965d-08677def11db.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: 614022f1-c6a4-57af-9a7f-60b9a5acd343 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004 (two decimals, rounded half away from zero) on mean values of exactly 0.125 and -0.125, which must become 0.13 and -0.13.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "614022f1-c6a4-57af-9a7f-60b9a5acd343.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py
- RED: a21c9f58-7f49-55df-bc40-8dc4ca3dfa6a (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005: a file with no data records, a wrong header, or an extra field each exits 3 with empty stdout and a diagnostic on stderr.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a21c9f58-7f49-55df-bc40-8dc4ca3dfa6a.py", line 3, in <module>
        assert os.path.isfile(entry), entry
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261224.034712/build/.drydock-candidates/b1171de0-1360-46f9-882c-1efee319f689/965aae73-27c9-4b0d-b0d1-253292e4ca58/application/csvstat.py

## Post-build programmatic acceptance
- PASS: c7a60446-ccee-5251-93a4-f4bf2b1caf3d (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): valid input gives the exact two-line output with LF endings, empty stderr, and exit 0.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: e2bf24a3-e7cb-5cd3-af14-aac4551a85e5 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s2 (FR-001, FR-005): running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 855024a0-cd17-5f6a-b91e-83785a7ec332 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s3 (FR-002, FR-005): a non-integer value such as `1.5` exits 3, writes nothing to stdout, and writes a diagnostic to stderr.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 70c3914f-e4e3-580b-b930-5cbc971b2e53 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005: two positional arguments, each naming an existing file, exit 2 with empty stdout, so the CLI does not accept more than one path.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 168613b9-0546-5293-9dab-fd340dc7a6d1 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005: a path that cannot be read as a file (here, one that does not exist in the working directory) exits 1 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: f975470f-544c-5dee-91ef-da591fdb1269 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 (`-?[0-9]+`) and FR-003: a negative integer is accepted and contributes to min, sum, and the mean and median fields.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: febc7202-1aba-5da6-965d-08677def11db (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 (closed pattern `-?[0-9]+`): a leading plus sign and a trailing non-breaking space are not integers, so each exits 3 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 614022f1-c6a4-57af-9a7f-60b9a5acd343 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004 (two decimals, rounded half away from zero) on mean values of exactly 0.125 and -0.125, which must become 0.13 and -0.13.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: a21c9f58-7f49-55df-bc40-8dc4ca3dfa6a (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005: a file with no data records, a wrong header, or an extra field each exits 3 with empty stdout and a diagnostic on stderr.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0

## Build summary
The application directory has only `pyproject.toml` and a clean git tree, so there is no `csvstat.py` yet and no `sources/` directory. `COMPASS.md` is also missing, so I'll follow the step spec's file list (`csvstat.py` at the application root) and stay within the stdlib-only constraint. Writing the implementation now.Now the project test suite. Each test runs the CLI as a subprocess and checks the exit status and the exact stdout bytes, not substrings of diagnostics.A few test comments and the final test's float formatting are sloppy. Tidying them before running anything.Running the project test suite with the pytest available on this machine (the project venv has not been created, since `pyproject.toml` declares no dev dependencies).All 40 pass. Next I'll run the declared acceptance assertions from the speckit blueprint verbatim. I'm extracting them to a scratch directory outside the application so nothing in the app tree changes.All 9 declared checks pass. Checking the tree for stray artifacts from the test run.RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/test_csvstat.py

SUMMARY:
Implemented User Story 1 (integer column profile) as a stdlib-only Python 3.11+ CLI at the application root.

- `csvstat.py`: `python csvstat.py FILE` reads UTF-8 CSV with a single `value` header and integer records matching `-?[0-9]+`. On success it prints the 10-column header and one profile row with LF endings. Mean and median use exact `Fraction` arithmetic, rounded half away from zero to two decimals, with no negative zero. Exit codes: 2 for a wrong argument count, 1 for an unreadable file, 3 for invalid input. Diagnostics go to stderr and stdout stays empty on every error.
- `tests/test_csvstat.py`: 40 pytest tests. Each runs the CLI as a subprocess and checks the exit status and exact stdout bytes. They cover the three acceptance scenarios, argument counts, missing and directory paths, negative/zero/leading-zero/huge/quoted/CRLF input, rounding, median odd and even, header variants, blank lines, invalid UTF-8, NUL bytes, and unterminated quotes.

Verification run:
- `pytest -q` (the drydock venv's pytest, run from the application directory): 40 passed.
- The 9 declared Programmatic Acceptance checks from `001-csv-profile-us1.md` were extracted verbatim and run against the built app. All 9 pass. The extraction runner lives in `/tmp/csvstat_ac`, outside the application.

Choices and gaps to review:
- **`COMPASS.md` is missing**, so I have no persisted write-authorization file. I only wrote the two files the step names: `csvstat.py` and a test file under `tests/`.
- **No project venv or `uv.lock` was created.** `pyproject.toml` declares no pytest dependency, and the language foundation (`check_environment.py`, `uv.lock`) is not present in this application. The stdlib-only CLI does not need the startup check. Tests ran under the drydock venv's pytest, not a project `.venv`.
- A UTF-8 BOM at the start of the file is rejected (exit 3), because the spec says UTF-8 and the header must be exactly `value`. Changing this would mean using `utf-8-sig`.
- Undecodable UTF-8 is classified as invalid input (exit 3), not as unreadable (exit 1).
- Blank data lines are rejected (exit 3), since they contain zero fields rather than one integer.

<blueprint-decisions>
[{"spec":"001-csv-profile-us1.md","severity":"Low","subject":"Input encoding and malformed bytes","decision":"A UTF-8 BOM is rejected because the header must be exactly 'value'. Undecodable UTF-8 exits 3 as invalid input, not 1 as unreadable. Blank data lines exit 3. Using utf-8-sig to accept BOMs is a one-line change if preferred."}]
</blueprint-decisions>
