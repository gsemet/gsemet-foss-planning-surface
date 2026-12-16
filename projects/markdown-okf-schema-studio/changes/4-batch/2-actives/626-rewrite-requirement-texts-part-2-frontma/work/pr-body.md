## Summary

The requirements of the `frontmatter`, `preview`, `tables` and `trust` scopes still carried long titles, statements with several SHALLs, implementation details (setting keys, message names, pixels, milliseconds) and first-person user needs. They now follow the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, refusals and boundaries as scenarios, and implementation details in the verification notes. Nothing the extension does changes.

## Deliverables

- The wording check (`scripts/check_requirement_wording.py`) reports 0 warnings in the four scopes (189 at the base); the other scopes' counts are unchanged (410 lines left, all in other scopes).
- 15 SwRS that held two behaviours are split into 15 new SwRS, with their markers moved: frontmatter 035 to 037, preview 070 to 075, tables 028 to 030, trust 023 to 025. Each pair relates to each other and the parent StRS cite the new part in their Main paths.
- Every `tables` SwRS names the table form it covers.
- The per-requirement tables (old and new title and statement, where each extra clause went, each SwRS read for splitting, uncovered scenarios, meaning corrected, known issues, requirements in the wrong scope) are posted as comments on this pull request, one per scope.

## Changes

- Requirement files of the four scopes (StRS and SwRS), the generated Links blocks and indexes, and one dated entry in `requirements/tiers/log.md`.
- Marker lines, comments and test titles that cite a split id move with it (`src/`, `test/`, `docs/security-evidence.md`); no code, assertion, setting or UI changes.
- `test/core/render/incrementalCorpus.ts`: the SwRS-TABLE-022 entry of `REAL_SPLITTABLE_FILES` now points to a frozen copy of its previous text, `test/fixtures/incremental-render/long-requirement.md`. The rewritten SwRS body (15,957 characters, 16,495 before) is shorter than the 16,384 characters the incremental renderer needs to split it; no repository Markdown file other than SwRS-PREVIEW-022 (16,665 characters, was 16,639) qualifies. Assertions are unchanged.

## Impacts

No visual or behavioural change.

## Blast radius

Grade: 1. Documentation and marker lines only; `git revert` restores the previous texts.

### Approved requirements changed

Five approved StRS are reworded, form only, with the owner's agreement ("yes, form only"): StRS-PREVIEW-001, StRS-PREVIEW-004, StRS-PREVIEW-005, StRS-TABLE-001, StRS-TRUST-007. `approved_by` and `approved_at` are set; the old and new title, description and need are in the scope comments. The owner's review is requested before the merge.

## Test plan

- [ ] New or changed tests (they fail on the previous code): none; no behaviour change, one test input moved (see Changes)
- [ ] Requirements: SwRS reworded and split, markers moved, `just requirements-update` run
- [x] Changelog: no user-facing change
- [ ] Local gates: wording check, `just requirements-lint`, `just check-markers`, `okfreq validate --check-links`, `just requirements-ids-check`, `incrementalSanitizeCorpus` test
- [ ] Review
- [ ] CI green
