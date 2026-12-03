# CSVSTAT_SPECKIT

- Short description: CSV Integer Profile
- Status: PROJECT COMPLETE

4 of 4 receipt claims proven. Open `index.html` for the linked proof kit; verify it with `sha256sum -c SHA256SUMS`.

## Receipt

| Claim | Verdict | Recorded outcome | Proof |
|---|---|---|---|
| Lifecycle completed | PASS | 16 lifecycle commands executed; the run ended at 16-score-release. | [result.json](result.json) |
| External conformance suite passed | PASS | python3 /home/barlo/projects/drydock/uat/CsvStat_speckit/grader/baseline.py . exited 0. | [evidence/commands/13-test.stdout.log](evidence/commands/13-test.stdout.log) |
| Release score passed | PASS | drydock score release exited 0. | [evidence/commands/16-score-release.stdout.log](evidence/commands/16-score-release.stdout.log) |
| Integrity verification passed | PASS | 240 files digested; verify with sha256sum -c SHA256SUMS. | [SHA256SUMS](SHA256SUMS) |

## Run facts

- Drydock: `0.9.0` (commit `aea7b8847555f992c1696180f0b8b83e7e9fb0ca`)
- Provider and model: `claude` / `claude-haiku-5-5`
- Platform: `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.35` on Python `3.12.13`
- Run: `20261203.223051`
- Elapsed: 827.0s
- LLM calls: 3
- Tokens: cached 252,741; uncached 34; output 280,799
- LLM elapsed: 801.0s
- Build passes: 1; repairs: 6 attempts allowed
- Conformance: passed
- Advisory scores: acceptance=exit 0, build-report=exit 0, release=exit 0

## RUN SUMMARY

- Input specification: not recorded for this run.
- Delivered Code: [`build/CsvStat_speckit/`](build/CsvStat_speckit)
- Test Results: [`evidence/commands/13-test.stdout.log`](evidence/commands/13-test.stdout.log)

## Commands

| # | Command | Exit | Elapsed | Output |
|---|---|---|---|---|
| 01-init | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock init CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/01-init.stdout.log) · [stderr](evidence/commands/01-init.stderr.log) |
| 02-speckit | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock speckit CsvStat_speckit speckit` | 0 | 31.2s | [stdout](evidence/commands/02-speckit.stdout.log) · [stderr](evidence/commands/02-speckit.stderr.log) · [llm](evidence/commands/02-speckit.llm.log) |
| 03-after-speckit-build-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock build status CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/03-after-speckit-build-status.stdout.log) · [stderr](evidence/commands/03-after-speckit-build-status.stderr.log) |
| 04-after-speckit-target-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/04-after-speckit-target-status.stdout.log) · [stderr](evidence/commands/04-after-speckit-target-status.stderr.log) |
| 05-after-speckit-workspace-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/05-after-speckit-workspace-status.stdout.log) · [stderr](evidence/commands/05-after-speckit-workspace-status.stderr.log) |
| 06-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status CsvStat_speckit --ready` | 0 | 0.1s | [stdout](evidence/commands/06-initial-ready.stdout.log) · [stderr](evidence/commands/06-initial-ready.stderr.log) |
| 07-initial-build-1 — Build every story that is ready, with repair calls on failed checks | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock build CsvStat_speckit --override --repair-attempts 6` | 0 | 78.7s | [stdout](evidence/commands/07-initial-build-1.stdout.log) · [stderr](evidence/commands/07-initial-build-1.stderr.log) · [llm](evidence/commands/07-initial-build-1.llm.log) |
| 08-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status CsvStat_speckit --ready` | 1 | 0.1s | [stdout](evidence/commands/08-initial-ready.stdout.log) · [stderr](evidence/commands/08-initial-ready.stderr.log) |
| 09-initial-complete — Confirm every story is implemented (status --check) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status CsvStat_speckit --check` | 1 | 0.1s | [stdout](evidence/commands/09-initial-complete.stdout.log) · [stderr](evidence/commands/09-initial-complete.stderr.log) |
| 10-after-initial-build-build-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock build status CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/10-after-initial-build-build-status.stdout.log) · [stderr](evidence/commands/10-after-initial-build-build-status.stderr.log) |
| 11-after-initial-build-target-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/11-after-initial-build-target-status.stdout.log) · [stderr](evidence/commands/11-after-initial-build-target-status.stderr.log) |
| 12-after-initial-build-workspace-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/12-after-initial-build-workspace-status.stdout.log) · [stderr](evidence/commands/12-after-initial-build-workspace-status.stderr.log) |
| 13-test | `python3 /home/barlo/projects/drydock/uat/CsvStat_speckit/grader/baseline.py .` | 0 | 0.1s | [stdout](evidence/commands/13-test.stdout.log) · [stderr](evidence/commands/13-test.stderr.log) |
| 14-score-acceptance | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock score ac CsvStat_speckit` | 0 | 2.1s | [stdout](evidence/commands/14-score-acceptance.stdout.log) · [stderr](evidence/commands/14-score-acceptance.stderr.log) |
| 15-score-build-report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock score build CsvStat_speckit` | 0 | 0.1s | [stdout](evidence/commands/15-score-build-report.stdout.log) · [stderr](evidence/commands/15-score-build-report.stderr.log) |
| 16-score-release | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock score release CsvStat_speckit` | 0 | 713.7s | [stdout](evidence/commands/16-score-release.stdout.log) · [stderr](evidence/commands/16-score-release.stderr.log) · [llm](evidence/commands/16-score-release.llm.log) |

## Evidence

- [`evidence/commands/`](evidence/commands) — stdout and stderr of every command
- [`evidence/prompts/`](evidence/prompts) — the assembled prompt for every LLM call
- [`evidence/provider_raw/`](evidence/provider_raw) — unmodified provider transcripts
- [`evidence/llm_logs/`](evidence/llm_logs) — call banners and token accounting
- [`result.json`](result.json) — the machine-readable record of this run
