# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 6882
- execution id: 20261204.032504.535Z-fae10f4e

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-csv-profile-us1.md (SP 4337)
- context: specs/001-csv-profile/spec.md (SP 773)
- context: specs/001-csv-profile/plan.md (SP 115)
- context: .specify/memory/constitution.md (SP 65)

## Build directory changes
- .gitignore
- csvstat.py
- pyproject.toml
- tests/test_csvstat.py
- uv.lock

## Pre-build acceptance observation
- RED: 2e51f34b-810a-59cb-8d6f-3beb79b99265 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003 and FR-004 through scenario 1: the valid three-row file produces the exact two-line output, empty stderr, and exit 0.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2e51f34b-810a-59cb-8d6f-3beb79b99265.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 2d9747de-2252-517c-8cc6-3a31dc9d8fc5 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005 through scenario 2: running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2d9747de-2252-517c-8cc6-3a31dc9d8fc5.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: e4c94c2d-1632-5d02-9487-04e97e22eed9 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005 through scenario 3: a non-integer value such as `1.5` exits 3 with empty stdout and a diagnostic on stderr.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "e4c94c2d-1632-5d02-9487-04e97e22eed9.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 1d3544ea-1b64-5b37-a9f9-2cd34bd137c7 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's rounding rule (half away from zero, not banker's rounding) on mean values of exactly ±0.125, with the median staying at `0.00`.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "1d3544ea-1b64-5b37-a9f9-2cd34bd137c7.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 2bfc5bca-9b03-5c77-b00a-81200f104342 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's exactly-two-decimals rule for an even-count median and a non-terminating mean, both of which must be formatted as `X.XX`.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2bfc5bca-9b03-5c77-b00a-81200f104342.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: e82b7ac0-723e-56f4-a220-f95a221a1ee2 (speckit/001-csv-profile-us1.md)
  intent: Measures the accepted side of FR-002's integer set `-?[0-9]+` by showing that a negative integer and zero are accepted and that the minimum reflects the negative value.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "e82b7ac0-723e-56f4-a220-f95a221a1ee2.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: a98949a3-ca27-554c-bdf3-add111205853 (speckit/001-csv-profile-us1.md)
  intent: Measures the excluded side of FR-002's closed integer pattern: plausible values outside `-?[0-9]+` (a leading plus, surrounding space, a non-breaking space, an Arabic-Indic digit, and trailing or doubled signs) must each exit 3 with empty stdout.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a98949a3-ca27-554c-bdf3-add111205853.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: d6deb709-3fc5-5464-b576-193469607dfe (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005's argument-count rule: two positional arguments, where only one path is allowed, exit 2 with empty stdout.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "d6deb709-3fc5-5464-b576-193469607dfe.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 77cf2a92-4c44-5594-8b12-41ee27a085fe (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's unreadable-file rule: a path that does not exist exits 1 with empty stdout and a diagnostic on stderr, not the usage-error code 2.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "77cf2a92-4c44-5594-8b12-41ee27a085fe.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: a289899e-a873-5c65-a813-2ea639e7f91a (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's exit-3 cases that scenario 1 and 3 do not cover: a misspelled or wrongly cased header (`amount`, `Value`), a header with no data records, and a data row with extra fields. Each must exit 3 with empty stdout.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a289899e-a873-5c65-a813-2ea639e7f91a.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 7323d1dc-b0d6-5d08-811c-bb213ac36e89 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003's distinct field by checking that repeated integer values are counted once, so `1,1,2` gives rows 3 and distinct 2.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "7323d1dc-b0d6-5d08-811c-bb213ac36e89.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 1905a9d9-5fde-5028-85cf-42d61e92fe1c (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's requirement that numerical fields are exact base-10 integers, using a value above 2^53 that a float-based implementation would round.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "1905a9d9-5fde-5028-85cf-42d61e92fe1c.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 2151be92-9326-52b4-a20f-f23970dbe314 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's line-ending rule: valid output contains no carriage return and ends with a single LF.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2151be92-9326-52b4-a20f-f23970dbe314.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing

## Post-build programmatic acceptance
- PASS: 2e51f34b-810a-59cb-8d6f-3beb79b99265 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003 and FR-004 through scenario 1: the valid three-row file produces the exact two-line output, empty stderr, and exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2d9747de-2252-517c-8cc6-3a31dc9d8fc5 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005 through scenario 2: running with no argument exits 2, writes nothing to stdout, and writes a diagnostic to stderr.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e4c94c2d-1632-5d02-9487-04e97e22eed9 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005 through scenario 3: a non-integer value such as `1.5` exits 3 with empty stdout and a diagnostic on stderr.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1d3544ea-1b64-5b37-a9f9-2cd34bd137c7 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's rounding rule (half away from zero, not banker's rounding) on mean values of exactly ±0.125, with the median staying at `0.00`.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2bfc5bca-9b03-5c77-b00a-81200f104342 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's exactly-two-decimals rule for an even-count median and a non-terminating mean, both of which must be formatted as `X.XX`.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: e82b7ac0-723e-56f4-a220-f95a221a1ee2 (speckit/001-csv-profile-us1.md)
  intent: Measures the accepted side of FR-002's integer set `-?[0-9]+` by showing that a negative integer and zero are accepted and that the minimum reflects the negative value.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a98949a3-ca27-554c-bdf3-add111205853 (speckit/001-csv-profile-us1.md)
  intent: Measures the excluded side of FR-002's closed integer pattern: plausible values outside `-?[0-9]+` (a leading plus, surrounding space, a non-breaking space, an Arabic-Indic digit, and trailing or doubled signs) must each exit 3 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d6deb709-3fc5-5464-b576-193469607dfe (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005's argument-count rule: two positional arguments, where only one path is allowed, exit 2 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 77cf2a92-4c44-5594-8b12-41ee27a085fe (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's unreadable-file rule: a path that does not exist exits 1 with empty stdout and a diagnostic on stderr, not the usage-error code 2.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a289899e-a873-5c65-a813-2ea639e7f91a (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's exit-3 cases that scenario 1 and 3 do not cover: a misspelled or wrongly cased header (`amount`, `Value`), a header with no data records, and a data row with extra fields. Each must exit 3 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7323d1dc-b0d6-5d08-811c-bb213ac36e89 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003's distinct field by checking that repeated integer values are counted once, so `1,1,2` gives rows 3 and distinct 2.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1905a9d9-5fde-5028-85cf-42d61e92fe1c (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's requirement that numerical fields are exact base-10 integers, using a value above 2^53 that a float-based implementation would round.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2151be92-9326-52b4-a20f-f23970dbe314 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's line-ending rule: valid output contains no carriage return and ends with a single LF.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.032402/build/.drydock-candidates/9772d58a-26aa-49a9-b5a0-1abae6fd4207/b1f0cdc8-cf7c-4afd-aa6f-979bdf742e38/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The application directory has only `pyproject.toml` and `.git`. No `csvstat.py`, no `sources/`, and no `COMPASS.md`. I'll check the toolchain next.The toolchain is present. The app is stdlib-only, so pytest is the only dependency to add, as a dev dependency through `uv`. I'll set up the environment first.The environment is set up, with pytest pinned in `uv.lock`. The exit 1 came from `cat .gitignore`, since there isn't one. Next I'll write the CLI.Now the test suite. It covers each declared acceptance assertion, plus boundary and error-path tests, and reads output back through the `csv` parser.Now I'll run the declared test command against the project environment.pytest picked up a parent `pyproject.toml` at `/home/barlo/projects/drydock/` that sets `--maxprocesses`, which this project doesn't have. I'll give this project its own pytest config so it becomes the rootdir.The failures share one cause: `Diagnostic` isn't an `Exception` subclass, so the `except` clause in `main` raises a `TypeError`. I'll fix that in the app.All 47 tests pass. I'll add a `.gitignore` so `.venv` and caches stay out of Git, then confirm the working tree state.RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/test_csvstat.py
- pyproject.toml
- uv.lock
- .gitignore

SUMMARY:
- **`csvstat.py`** implements User Story 1 with the standard library only. It takes exactly one path argument, parses the CSV, and checks the `value` header and the `-?[0-9]+` integer pattern. It computes rows, nulls (always 0), distinct, min, max, sum, mean, and median using exact integer and `Fraction` arithmetic. Mean and median are rounded half away from zero to two decimals, and `-0.00` is never printed. Output is LF-terminated. Exit codes are 0 for success, 1 for an unreadable file, 2 for bad argument count, and 3 for invalid input. Diagnostics go to stderr.
- **`tests/test_csvstat.py`** has 47 tests. They cover every declared acceptance scenario and assertion (S1–S3, rounding, two-decimal formatting, signed integers, rejected lookalike values, argument count, unreadable file, structure errors, distinct count, large integer, LF output). They also cover boundaries and error paths. Each test runs the CLI and reads stdout, stderr, and the exit status back.
- **`pyproject.toml`** gets a `[tool.pytest.ini_options]` section with `testpaths = ["tests"]`. Without it, pytest picked up a parent `pyproject.toml` at `/home/barlo/projects/drydock/` that adds `--maxprocesses`. The dev dependency `pytest>=9.2.0` was added via `uv add --dev`, which also created `uv.lock`.
- **`.gitignore`** excludes `.venv/`, `__pycache__/`, and `.pytest_cache/`.

Checks run:
- `.venv/bin/python -m pytest -q` → 47 passed (before the `.gitignore` was added).
- `.venv/bin/pytest -q` → 47 passed (after it was added).
- I did not run the Drydock acceptance runner itself. Its verdict is separate.

Choices I made, since the spec doesn't settle them:
- Invalid UTF-8 exits 3, since the file is readable but not valid CSV content. A blank line in the data also exits 3, because it has no integer field.
- COMPASS.md was listed as missing, so I had no write-authorization guardrail beyond the step's own file list. I only touched the app root and `tests/`.
- No `sources/` directory was present, so there were no staged assets to run.
- I did not copy `check_environment.py`. The app has no third-party runtime imports, so the startup check doesn't apply. pytest is only a dev tool.

<blueprint-decisions>
[{"spec":"001-csv-profile-us1.md","severity":"Low","subject":"Exit code for invalid UTF-8 input","decision":"FR-005 assigns exit 1 to unreadable files and exit 3 to invalid CSV. I treated a file that is readable but not valid UTF-8 as invalid CSV and exit 3. Exit 1 would also be defensible. Is 3 acceptable, or should it change on replan?"}]
</blueprint-decisions>
