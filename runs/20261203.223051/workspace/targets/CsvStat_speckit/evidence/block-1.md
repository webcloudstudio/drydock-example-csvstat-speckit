# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 5038
- execution id: 20261203.223139.621Z-cc04cdc4

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-csv-profile-us1.md (SP 2656)
- context: specs/001-csv-profile/spec.md (SP 610)
- context: specs/001-csv-profile/plan.md (SP 115)
- context: .specify/memory/constitution.md (SP 65)

## Build directory changes
- csvstat.py
- pyproject.toml
- tests/test_csvstat.py
- uv.lock

## Pre-build acceptance observation
- RED: 355f032e-5999-53a1-98fd-b4131e472f10 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): exact stdout bytes, empty stderr, and exit 0 for a three-row integer column.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "355f032e-5999-53a1-98fd-b4131e472f10.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: c7e98b00-69d6-5439-a2d3-0b34665ea002 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005: zero arguments and two arguments each exit 2 with empty standard output.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c7e98b00-69d6-5439-a2d3-0b34665ea002.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: efc9e138-dcde-5478-823d-b7643a194fca (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005: a path that does not exist, which the spec treats as unreadable, exits 1 with empty standard output.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "efc9e138-dcde-5478-823d-b7643a194fca.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 17836cc4-2dbc-50e2-a19e-509b81bb5b21 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005: each invalid input (unterminated quote, wrong header, no data records, extra fields, extra column, non-integer value) exits 3 with empty standard output.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "17836cc4-2dbc-50e2-a19e-509b81bb5b21.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: aa014875-7c7b-542f-9012-a5f52958d3fc (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002: integers matching `-?[0-9]+` (negative, zero, and a value with a leading zero are listed members) are accepted and profiled.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "aa014875-7c7b-542f-9012-a5f52958d3fc.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 92ff1aa8-8939-5543-b028-06c715511b23 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002: values outside the set `-?[0-9]+` (leading plus, decimal point, exponent, leading space, non-ASCII digit, non-breaking space) are rejected with exit 3 and are not treated as integers.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "92ff1aa8-8939-5543-b028-06c715511b23.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: 2156d8ae-966e-5a6f-9a76-b897af10fc94 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004: mean and median use exactly two decimals, rounded half away from zero (0.125 becomes 0.13 and -0.125 becomes -0.13, not banker's rounding), and a median of 1.5 prints as 1.50.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2156d8ae-966e-5a6f-9a76-b897af10fc94.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing
- RED: a881dac9-87fd-5c7a-847e-b79f168e0d51 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003: `distinct` counts distinct integer values rather than distinct text, so `1` and `01` count once, while `min`, `max`, `sum`, and the median use integer values.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a881dac9-87fd-5c7a-847e-b79f168e0d51.py", line 2, in <module>
        assert os.path.isfile("csvstat.py"), "csvstat.py is missing"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: csvstat.py is missing

## Post-build programmatic acceptance
- PASS: 355f032e-5999-53a1-98fd-b4131e472f10 (speckit/001-csv-profile-us1.md)
  intent: Measures scenario 001-csv-profile-us1-s1 (FR-003, FR-004): exact stdout bytes, empty stderr, and exit 0 for a three-row integer column.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c7e98b00-69d6-5439-a2d3-0b34665ea002 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-001 and FR-005: zero arguments and two arguments each exit 2 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: efc9e138-dcde-5478-823d-b7643a194fca (speckit/001-csv-profile-us1.md)
  intent: Measures FR-005: a path that does not exist, which the spec treats as unreadable, exits 1 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 17836cc4-2dbc-50e2-a19e-509b81bb5b21 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002 and FR-005: each invalid input (unterminated quote, wrong header, no data records, extra fields, extra column, non-integer value) exits 3 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: aa014875-7c7b-542f-9012-a5f52958d3fc (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002: integers matching `-?[0-9]+` (negative, zero, and a value with a leading zero are listed members) are accepted and profiled.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 92ff1aa8-8939-5543-b028-06c715511b23 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-002: values outside the set `-?[0-9]+` (leading plus, decimal point, exponent, leading space, non-ASCII digit, non-breaking space) are rejected with exit 3 and are not treated as integers.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2156d8ae-966e-5a6f-9a76-b897af10fc94 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-004: mean and median use exactly two decimals, rounded half away from zero (0.125 becomes 0.13 and -0.125 becomes -0.13, not banker's rounding), and a median of 1.5 prints as 1.50.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a881dac9-87fd-5c7a-847e-b79f168e0d51 (speckit/001-csv-profile-us1.md)
  intent: Measures FR-003: `distinct` counts distinct integer values rather than distinct text, so `1` and `01` count once, while `min`, `max`, `sum`, and the median use integer values.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.223051/build/.drydock-candidates/b09f2aaa-5e3e-4909-9e68-abfd4e48c255/92c005c4-2cd1-47d8-b18b-7f833fa54455/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The application directory has only `pyproject.toml`, and `COMPASS.md` is missing, so I can't check its write authorization. The step itself names `csvstat.py` at the application root, so I'll write that file and keep the changes inside this directory. Let me check whether pytest is available before writing tests.Now the implementation, using only the standard library.Next, the test environment. The stack requires `uv` for dependency changes, so I'll add pytest as a dev dependency through `uv`.Now the test suite. I'll run the CLI as a subprocess and compare exit codes and the exact bytes read back, plus a few unit checks on the rounding helper.The unit tests import `csvstat` directly, so I need to tell pytest where the application root is. Then I'll run the suite.All 46 pass. Next I'll run the declared acceptance checks from the spec against the built CLI, using the same assertions, and confirm the project's `pytest -q` command works.Block 1 is built: `csvstat.py` profiles a single integer column. All 46 project tests pass, and the four story acceptance checks pass when run against the built CLI.

- **Acceptance checks:** the spec's assertions for scenario s1, the argument count, unreadable file, invalid input, integer members and non-members, rounding, and distinct counts all pass. I ran them from a script in `/tmp` against the built CLI.
- **Project tests:** `uv run pytest -q` gives 46 passed. The suite runs the CLI as a subprocess and checks exit codes and exact stdout bytes. It also has unit checks for the rounding and median helpers.

**Choices I made:**
- Non-UTF-8 input exits 3 (invalid input), not 1. The spec doesn't say which, and I read "unreadable" as I/O failure only.
- Blank lines in the data exit 3, since they don't have exactly one field.
- Negative values that round to zero print `0.00`, never `-0.00`.
- I added pytest as a dev dependency through `uv`, created `.venv` and `uv.lock`, and added a `[tool.pytest.ini_options]` section to `pyproject.toml`.
- I did not copy `check_environment.py`. The application has no third-party runtime imports, so the startup check has nothing to guard.

**Missing context:** `COMPASS.md` wasn't in the build directory, so I couldn't read its write authorization or protected paths. I kept all writes inside this application directory, to the files the step names (`csvstat.py`, `tests/`, and the pytest config and lock file from `uv`). You may want to check that this is allowed.

I did not run `git add` or commit anything.

RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/test_csvstat.py
- pyproject.toml
- uv.lock

SUMMARY:
Implemented US1 "Profile an integer column" as a standard-library-only CLI (`python csvstat.py FILE`). It validates the single `value` header and integer records, and prints the two-line profile with exact two-decimal mean and median (half away from zero). Exit codes follow FR-005: 2 for argument count, 1 for unreadable, 3 for invalid input. Checks run: `uv run pytest -q` gives 46 passed, and the story's acceptance assertions pass when run by hand against the CLI. Not run: the Drydock acceptance runner itself.

BLOCKERS:
- COMPASS.md was missing, so write authorization and protected paths could not be verified.

<blueprint-decisions>
[{"spec":"001-csv-profile-us1.md","severity":"Low","subject":"Non-UTF-8 input file","decision":"The spec does not say whether undecodable bytes are an unreadable file (exit 1) or invalid input (exit 3). I treated them as invalid input and exit 3, since the file opens and the failure is in its content. Is that acceptable, or should this map to exit 1?"}]
</blueprint-decisions>
