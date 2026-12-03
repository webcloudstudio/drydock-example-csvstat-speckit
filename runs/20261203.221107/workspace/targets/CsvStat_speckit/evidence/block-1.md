# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 4795
- execution id: 20261203.221131.045Z-148822ef

## Stories built
- 001-csv-profile US1: Profile an integer column (001-csv-profile-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-csv-profile-us1.md (SP 2413)
- context: specs/001-csv-profile/spec.md (SP 610)
- context: specs/001-csv-profile/plan.md (SP 115)
- context: .specify/memory/constitution.md (SP 65)

## Build directory changes
- .gitignore
- csvstat.py
- pyproject.toml
- tests/test_csvstat.py
- uv.lock

## Pre-build acceptance observation
- RED: 2b927e06-753d-5603-83c1-dad3752d70bf (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures scenario 1 (FR-003, FR-004): a file with header `value` and rows 1, 2, 3 produces exactly the two specified output lines, empty stderr, and exit code 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      expected = b'column,type,rows,nulls,distinct,min,max,sum,mean,median\nvalue,integer,3,0,3,1,3,6,2.00,2.00\n'
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmpp9enfijl/data.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74a… (+73 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2b927e06-753d-5603-83c1-dad3752d70bf.py", line 23, in <module>
        run()
      File "2b927e06-753d-5603-83c1-dad3752d70bf.py", line 19, in run
        assert r.stdout == expected, f"stdout mismatch: {r.stdout!r}"
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError: stdout mismatch: b''
- GREEN (prepassed): e6f83801-c7a7-5c3e-8f6a-0d31078973b2 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-001 and FR-005: a missing argument must exit 2 with empty standard output.
  return code: 0
- GREEN (prepassed): cd2a3261-a28d-5263-8ae9-8395101b09ce (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-001 and FR-005: two positional arguments must exit 2 with empty standard output.
  return code: 0
- RED: d53bd6cb-2a58-5874-9e8b-31303792b117 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-005: a nonexistent file path must exit 1 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmp6kbq69d8/does-not-exist.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc… (+83 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d53bd6cb-2a58-5874-9e8b-31303792b117.py", line 12, in <module>
        assert r.returncode == 1, f"exit code {r.returncode}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit code 2
- RED: 79f5d973-3e85-5828-ad21-e0118430e5e7 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 and FR-005: a non-integer value (`1.5`) must exit 3 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmp900keelt/bad.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74af… (+72 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "79f5d973-3e85-5828-ad21-e0118430e5e7.py", line 14, in <module>
        assert r.returncode == 3, f"exit code {r.returncode}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit code 2
- RED: a067c40e-e2b7-5058-887b-111663b3b4e3 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-005: a header with no data records must exit 3 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmppet317kb/empty.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74… (+74 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a067c40e-e2b7-5058-887b-111663b3b4e3.py", line 14, in <module>
        assert r.returncode == 3, f"exit code {r.returncode}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit code 2
- RED: 79d71de4-1a61-52e2-a431-a869cbbbd2dd (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 closed-set definition: a listed member (negative integer `-5` matching `-?[0-9]+`) is accepted with exit 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmp50vegpx4/neg.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74af… (+72 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "79d71de4-1a61-52e2-a431-a869cbbbd2dd.py", line 14, in <module>
        assert r.returncode == 0, f"exit code {r.returncode}, stderr={r.stderr!r}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit code 2, stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/csvstat.py': [Errno 2] No such file or directory\n"
- RED: 75ab3dad-9263-5cd2-b408-13bfc2d26a5b (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 closed-set definition: a plausible value outside the pattern `-?[0-9]+` (a non-ASCII digit such as Arabic-Indic `٣`) must not be treated as an integer and must exit 3.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'csvstat.py', '/tmp/tmph2ozydfy/digit.csv'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74… (+74 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "75ab3dad-9263-5cd2-b408-13bfc2d26a5b.py", line 14, in <module>
        assert r.returncode == 3, f"exit code {r.returncode}"
               ^^^^^^^^^^^^^^^^^
    AssertionError: exit code 2

## Post-build programmatic acceptance
- PASS: 2b927e06-753d-5603-83c1-dad3752d70bf (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures scenario 1 (FR-003, FR-004): a file with header `value` and rows 1, 2, 3 produces exactly the two specified output lines, empty stderr, and exit code 0.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0
- UNVERIFIED: e6f83801-c7a7-5c3e-8f6a-0d31078973b2 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-001 and FR-005: a missing argument must exit 2 with empty standard output.
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree
- UNVERIFIED: cd2a3261-a28d-5263-8ae9-8395101b09ce (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-001 and FR-005: two positional arguments must exit 2 with empty standard output.
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree
- PASS: d53bd6cb-2a58-5874-9e8b-31303792b117 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-005: a nonexistent file path must exit 1 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 79f5d973-3e85-5828-ad21-e0118430e5e7 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 and FR-005: a non-integer value (`1.5`) must exit 3 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a067c40e-e2b7-5058-887b-111663b3b4e3 (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-005: a header with no data records must exit 3 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 79d71de4-1a61-52e2-a431-a869cbbbd2dd (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 closed-set definition: a listed member (negative integer `-5` matching `-?[0-9]+`) is accepted with exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 75ab3dad-9263-5cd2-b408-13bfc2d26a5b (speckit/001-csv-profile-us1.md)
  intent: Intent: Measures FR-002 closed-set definition: a plausible value outside the pattern `-?[0-9]+` (a non-ASCII digit such as Arabic-Indic `٣`) must not be treated as an integer and must exit 3.
  target interpreter: /home/barlo/projects/drydock/uat/CsvStat_speckit/runs/20261203.221107/build/.drydock-candidates/fb15df3e-ff2f-42f4-b877-0b14c91d4c32/e7d62b45-6dee-42bc-aedc-f74affd4ead8/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Build directory has only `pyproject.toml` and no application code yet, so I'm creating `csvstat.py` from scratch. I'll implement the full FR-001–FR-005 behavior, since the US1 acceptance checks exercise the exit-code paths too.The `splitlines()` call would break quoted fields that contain line-break characters, so I'll read the text through `io.StringIO` with `newline=""` so `csv` handles line endings itself.Next I'll set up the declared environment with `uv` and add pytest as a dev dependency, which also creates the lockfile the stack expects.Now the test suite. It runs the CLI as a subprocess and checks stdout bytes, stderr, and exit codes, plus unit tests for the rounding and median helpers.I left a placeholder test in there (`... or True`) that would always pass and proves nothing. Removing it, and tidying a muddled comment in the median test.Now running the declared test command, then the acceptance-equivalent scripts from the spec.Pytest walked up and picked up an ancestor `pyproject.toml` from the drydock repo, which injects an xdist option. Giving this project its own `[tool.pytest.ini_options]` section makes it the rootdir.All 49 tests pass. Next I'll run the spec's acceptance blocks verbatim, from the app directory, so the declared assertions are checked directly rather than only through my own equivalents.The regex only picked up one of the eight blocks, so that run isn't a full check yet. Switching the parser to split on the `###` headings.All 8 declared acceptance blocks pass. I'll add a `.gitignore` so the `.venv` and bytecode caches don't get checkpointed, then check the final tree.RESULT: SUCCESS

FILES CHANGED:
- csvstat.py
- tests/test_csvstat.py
- pyproject.toml
- uv.lock
- .gitignore

SUMMARY:
I implemented `csvstat.py` at the application root as a standard-library-only CLI (`python csvstat.py FILE`) covering FR-001 through FR-005. It reads UTF-8 CSV with the single `value` header, accepts `-?[0-9]+` integers, and emits the profile line with mean and median rounded to two decimals, half away from zero. Exit codes are 0 for success, 1 for unreadable input, 2 for wrong argument count, and 3 for invalid content. Diagnostics go to stderr only.

Checks run:
- `.venv/bin/python -m pytest -q` (declared test command): 49 passed. The suite runs the CLI as a subprocess and asserts on stdout bytes, stderr, and exit status, plus unit tests for rounding, median, and formatting.
- The 8 Programmatic Acceptance blocks from `001-csv-profile-us1.md` were extracted and run verbatim against the built app: all 8 pass.

Choices I made:
- `pyproject.toml` gained `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `pythonpath = ["."]`). Without it, pytest picked up an ancestor drydock `pyproject.toml` and failed on an unknown `--maxprocesses` option.
- pytest 9.2.0 was added as a dev dependency via `uv add --dev`, which also created `uv.lock`.
- I added `.gitignore` for `.venv/`, `__pycache__/`, and `.pytest_cache/` so the environment isn't checkpointed. This was not in the spec; drop it if unwanted.
- A UTF-8 decode failure is treated as invalid content (exit 3), not unreadable (exit 1).
- No startup environment check was added, since the app has no third-party imports.

BLOCKERS:
- `COMPASS.md` was listed as missing, so I had no explicit write-authorization list. I only touched files this step needed.
