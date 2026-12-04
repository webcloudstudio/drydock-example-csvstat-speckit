# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 2910
- execution id: 20261204.225430.796Z-4791eed9

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-csv-profile-us1.md (SP 1250)
- context: specs/001-csv-profile/spec.md (SP 504)
- context: specs/001-csv-profile/plan.md (SP 75)
- context: .specify/memory/constitution.md (SP 42)

## Build directory changes
- csvstat.py
- tests/test_csvstat.py

## Pre-build acceptance observation
- RED: 3af41a4d-a3e8-5989-86de-98b8896713dd (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s1` and requirements FR-003 and FR-004 by checking the exact output bytes, empty standard error, and successful exit for a valid integer CSV.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.225343/build/.drydock-candidates/44263af4-c86d-4920-b72f-e12bfdb90ff1/aed01538-25dd-4aa1-b829-e75ab7d1dd24/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3af41a4d-a3e8-5989-86de-98b8896713dd.py", line 7, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b33dd772-508d-5908-9f2b-3dc24eb68e09 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s2` and requirements FR-001 and FR-005 by checking the no-argument usage error response.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.225343/build/.drydock-candidates/44263af4-c86d-4920-b72f-e12bfdb90ff1/aed01538-25dd-4aa1-b829-e75ab7d1dd24/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b33dd772-508d-5908-9f2b-3dc24eb68e09.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 932b8f0b-bb80-596e-9088-39d9f545bd17 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s3` and requirements FR-002 and FR-005 by checking that a non-integer value is rejected with a diagnostic and no output.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.225343/build/.drydock-candidates/44263af4-c86d-4920-b72f-e12bfdb90ff1/aed01538-25dd-4aa1-b829-e75ab7d1dd24/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "932b8f0b-bb80-596e-9088-39d9f545bd17.py", line 7, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0ec3cd19-a2d6-5dd0-8f38-7ba63ef157a0 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures FR-001 and FR-005 by checking that an extra positional argument is rejected as a usage error with no standard output.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.225343/build/.drydock-candidates/44263af4-c86d-4920-b72f-e12bfdb90ff1/aed01538-25dd-4aa1-b829-e75ab7d1dd24/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0ec3cd19-a2d6-5dd0-8f38-7ba63ef157a0.py", line 7, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b3d2487a-2e6d-51cd-8269-abcd45e5eb56 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures FR-002 and FR-005 by checking that a CSV with a header other than the required `value` is rejected with exit code 3, empty standard output, and a diagnostic on standard error.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261204.225343/build/.drydock-candidates/44263af4-c86d-4920-b72f-e12bfdb90ff1/aed01538-25dd-4aa1-b829-e75ab7d1dd24/application/csvstat.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b3d2487a-2e6d-51cd-8269-abcd45e5eb56.py", line 7, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 3af41a4d-a3e8-5989-86de-98b8896713dd (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s1` and requirements FR-003 and FR-004 by checking the exact output bytes, empty standard error, and successful exit for a valid integer CSV.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: b33dd772-508d-5908-9f2b-3dc24eb68e09 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s2` and requirements FR-001 and FR-005 by checking the no-argument usage error response.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 932b8f0b-bb80-596e-9088-39d9f545bd17 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures scenario `001-csv-profile-us1-s3` and requirements FR-002 and FR-005 by checking that a non-integer value is rejected with a diagnostic and no output.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 0ec3cd19-a2d6-5dd0-8f38-7ba63ef157a0 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures FR-001 and FR-005 by checking that an extra positional argument is rejected as a usage error with no standard output.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: b3d2487a-2e6d-51cd-8269-abcd45e5eb56 (speckit/001-csv-profile-us1.md)
  intent: <Intent: Measures FR-002 and FR-005 by checking that a CSV with a header other than the required `value` is rejected with exit code 3, empty standard output, and a diagnostic on standard error.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/test_csvstat.py

SUMMARY:
Implemented the integer CSV profiler with the specified output, exit codes, and rounding. `pytest -o addopts= -q` passed: 10 tests. Plain `pytest -q` could not run because the parent pytest config sets an unsupported `--maxprocesses=8` option.

BLOCKERS:
- `COMPASS.md` and `MANIFEST.md` were absent from the application directory.
