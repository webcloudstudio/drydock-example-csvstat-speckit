# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 6290
- execution id: 20261205.015747.139Z-cd94a35d

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-csv-profile-us1.md (SP 3745)
- context: specs/001-csv-profile/spec.md (SP 773)
- context: specs/001-csv-profile/plan.md (SP 115)
- context: .specify/memory/constitution.md (SP 65)

## Build directory changes
- csvstat.py
- tests/conftest.py
- tests/test_csvstat.py

## Pre-build acceptance observation
- RED: 81609102-7597-5841-9a15-6bb1fc6627c1 (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 1 (FR-003, FR-004): a valid three-row integer file yields the exact two-line profile with exit 0 and empty standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "81609102-7597-5841-9a15-6bb1fc6627c1.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 78d19a11-884c-5abb-bf74-68674cd63f53 (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 2 (FR-001, FR-005): running with no argument exits 2 with empty standard output and non-empty standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "78d19a11-884c-5abb-bf74-68674cd63f53.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 3260c6c7-edf6-511b-aa41-0c08f58a143d (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 3 (FR-002, FR-005): a non-integer value exits 3 with empty standard output and non-empty standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3260c6c7-edf6-511b-aa41-0c08f58a143d.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: f4c14098-fad2-555f-9737-75eea002b2aa (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002's closed integer pattern `-?[0-9]+` by checking that listed members (a negative value, zero, and a positive value) are accepted and profiled correctly.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f4c14098-fad2-555f-9737-75eea002b2aa.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 1df3b585-24c3-576c-b728-dd30ee925ce5 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002's closed pattern `-?[0-9]+` by checking that plausible values outside the pattern (explicit plus sign, surrounding spaces, decimal, exponent, non-breaking-space prefix) are rejected with exit 3 and empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1df3b585-24c3-576c-b728-dd30ee925ce5.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 5bde3ea8-a324-504c-9b7c-b5d6b31541cd (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's rounding rule (half away from zero, two decimals) on exact half cases, a positive mean of 0.125 and a negative mean of -0.125, which banker's rounding would render differently.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5bde3ea8-a324-504c-9b7c-b5d6b31541cd.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 5680a23b-ba02-54d5-a66d-18d0be21a349 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005 by checking that two positional arguments, both valid files, exit 2 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5680a23b-ba02-54d5-a66d-18d0be21a349.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: b29fad63-1fa6-5a12-90ce-20fffa0da195 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's unreadable-file outcome by passing a path that cannot be opened (no file exists there), which must exit 1 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b29fad63-1fa6-5a12-90ce-20fffa0da195.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 3a44dd6f-d514-5fb4-83ee-ddbb70214b8d (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's guarantee that invalid CSV exits 3 with empty standard output, using a second data row with an extra field after otherwise valid rows.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3a44dd6f-d514-5fb4-83ee-ddbb70214b8d.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 76896434-69a9-5f57-80d4-572f8468a690 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005 by checking that an incorrect header (`Value`) and a file with no data records each exit 3 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261205.015648/build/.drydock-candidates/606724d6-3a5f-47f1-99f8-d20520da299f/c06e3aa9-00bf-456a-90b4-2a19d0ae149c/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "76896434-69a9-5f57-80d4-572f8468a690.py", line 3, in <module>
        assert os.path.isfile(entry), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing

## Post-build programmatic acceptance
- PASS: 81609102-7597-5841-9a15-6bb1fc6627c1 (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 1 (FR-003, FR-004): a valid three-row integer file yields the exact two-line profile with exit 0 and empty standard error.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 78d19a11-884c-5abb-bf74-68674cd63f53 (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 2 (FR-001, FR-005): running with no argument exits 2 with empty standard output and non-empty standard error.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 3260c6c7-edf6-511b-aa41-0c08f58a143d (speckit/001-csv-profile-us1.md)
  intent: Measures Acceptance Scenario 3 (FR-002, FR-005): a non-integer value exits 3 with empty standard output and non-empty standard error.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: f4c14098-fad2-555f-9737-75eea002b2aa (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002's closed integer pattern `-?[0-9]+` by checking that listed members (a negative value, zero, and a positive value) are accepted and profiled correctly.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 1df3b585-24c3-576c-b728-dd30ee925ce5 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002's closed pattern `-?[0-9]+` by checking that plausible values outside the pattern (explicit plus sign, surrounding spaces, decimal, exponent, non-breaking-space prefix) are rejected with exit 3 and empty standard output.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 5bde3ea8-a324-504c-9b7c-b5d6b31541cd (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004's rounding rule (half away from zero, two decimals) on exact half cases, a positive mean of 0.125 and a negative mean of -0.125, which banker's rounding would render differently.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 5680a23b-ba02-54d5-a66d-18d0be21a349 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005 by checking that two positional arguments, both valid files, exit 2 with empty standard output.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: b29fad63-1fa6-5a12-90ce-20fffa0da195 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's unreadable-file outcome by passing a path that cannot be opened (no file exists there), which must exit 1 with empty standard output.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 3a44dd6f-d514-5fb4-83ee-ddbb70214b8d (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005's guarantee that invalid CSV exits 3 with empty standard output, using a second data row with an extra field after otherwise valid rows.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 76896434-69a9-5f57-80d4-572f8468a690 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005 by checking that an incorrect header (`Value`) and a file with no data records each exit 3 with empty standard output.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0

## Build summary
The application directory has only `pyproject.toml` and no `csvstat.py`, and COMPASS.md is missing, so I'll follow the spec's file location and keep to stdlib-only code. Writing the CLI now.Now the test suite. It drives the CLI via subprocess and reads back exit status, parsed stdout, and stderr, plus unit tests for the rounding and parsing helpers.Running the test suite with the declared command, plus the four spec acceptance scripts' exact checks via the CLI.pytest isn't installed for this interpreter. I'll try running it in an ephemeral uv environment, which leaves `pyproject.toml` untouched. In parallel I'll run the spec's acceptance checks directly, since they need only the stdlib.One failure, and it's in my test, not the program: the test's f-string formatting hits the same int-to-str digit cap. I'll build the big literal as a string instead.Implemented US1 (`csvstat.py` plus tests), and the full suite passes: 54 tests under pytest 9 run via `uv run --no-project --with pytest`.

Things you should know:

- **Missing COMPASS.md:** the build context flagged it as missing, so I had no write-authorization guardrail. I wrote only the files this story needs: `csvstat.py` at the application root and `tests/` (`conftest.py` and `test_csvstat.py`). I did not touch `pyproject.toml`.
- **pytest is not declared:** `pyproject.toml` has no dependencies, so bare `pytest -q` fails in this environment because pytest isn't installed. The fix is `uv add --dev pytest` with a committed `uv.lock`, which I didn't run since it changes the Foundation's manifest. Also, the stack expects a `uv.lock` that doesn't exist yet.
- **Choices I made where the spec was silent:**
  - Invalid UTF-8 exits 3 (invalid CSV), not 1 (unreadable). Only OS-level read failures exit 1.
  - A blank line inside the data exits 3.
  - Integers of any length are profiled exactly; the script lifts Python's 4300-digit str/int cap.

I did not commit anything.

```text
RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/conftest.py
- tests/test_csvstat.py

SUMMARY:
Implemented 001-csv-profile US1 as a stdlib-only CLI. `csvstat.py FILE` validates the single `value` column, accepts integers matching `-?[0-9]+`, and writes the two-line profile (header plus data row, LF endings) with exit 0. Missing or extra arguments exit 2, unreadable files exit 1, and invalid input exits 3. All errors go to stderr. Mean and median round half away from zero to two decimals, using integer arithmetic. Tests drive the CLI via subprocess and read back exit status, parsed stdout, and stderr, plus unit tests for rounding, median, distinct counts, and parsing.

Checks run:
- `uv run --no-project --with pytest python -m pytest -q -p no:cacheprovider` → 54 passed.
- Direct spot-check of the scenario 1, 2, and 3 outputs with the stdlib interpreter → matched the spec.
- The six declared closed-pattern nonmembers, the half-away rounding cases, and the extra-argument, unreadable-file, extra-field, and header/no-record criteria are covered by the suite and pass.

Not run: the Drydock-executed acceptance harness itself (`acceptance/runner.py`), and `pytest -q` directly, because pytest is not installed in the default interpreter.

BLOCKERS:
- pytest is not a declared dependency; `pytest -q` alone will not run until it is added via `uv add --dev pytest` with a generated `uv.lock`.
- COMPASS.md is missing, so the write-authorization scope was inferred from the spec.

<blueprint-decisions>
[{"spec":"001-csv-profile-us1.md","severity":"Low","subject":"Invalid UTF-8 input exit code","decision":"FR-005 lists exit 1 for unreadable files and exit 3 for invalid CSV. A file that is not valid UTF-8 is treated as invalid CSV and exits 3 with a diagnostic. Exit 1 is reserved for OS-level read failures. Is that acceptable, or should undecodable bytes exit 1?"}]
</blueprint-decisions>
```
