# MANIFEST: CsvStat_speckit
updated:     2026-12-24T03:47:12+00:00
state:       approved
blocks:      1
source:      speckit

applied_specs: |
  speckit/001-csv-profile-us1.md sha256=8d3b4c9accf816e565a328c8829a72841f664f0267815605d1bcbe1a912216e9 commit=b812ba31496ab1ce6a829f04d9e18c3be8e759ab applied_by=block-1 applied_at=2026-12-24T03:49:01+00:00 build_sha256=2a00cb5e1bab0ec18ab839c9b36868e8c2d37f57caae70e7cde45cf33313249b
## story 1: 001-csv-profile US1: Profile an integer column
id:           001-csv-profile-us1
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
type:         service
kind:         capability
phase:        1
block:        1
implements:   speckit/001-csv-profile-us1.md
context:      specs/001-csv-profile/spec.md, specs/001-csv-profile/plan.md, .specify/memory/constitution.md
instructions: |
  Implement 001-csv-profile US1: Profile an integer column from the Spec Kit sources for 001-csv-profile in context. They are authoritative; do not edit them.
  Scope: User Story 1 only.
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   builder
acceptance:   yes
state: closed/implemented
