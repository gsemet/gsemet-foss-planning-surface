# CR-135 description check, PR 120: VERIFIED

Head: 083969f99fc4fe3d604b6a9e99497f30cf5ade1c

open: none
Wording: 0

Judged: title and body as posted on PR 120 (`gh pr view 120`); body equal to `work/pr-body.md`.

## Checks, at 083969f

- Renders: forge HTML (`gh api .../pulls/120`, `body_html`): headings, lists, nested code block and task boxes; no image, no fold, no empty section.
- Diff: `git diff origin/main...HEAD` (20 files). Each claimed change is in it: warning by code at the four call sites, missing `config.yml` message and `load_config` error, `scopes:` `{}`, copies warning, merged-configuration check, requirement scenarios 005 S8, 006 S3, 022 S4 and S5, 025 S4, the pages, `CHANGELOG.md`, the one patched purge test. No delivered change is left out. No file under `src/okf_schema/data/`, `examples/`, `justfile`, packaging or CI.
- Behaviour claims: proven in `verify.md` (C1 to C12).
- Showcase `config-merge` (`showcase.py` line 331): gate `20261228-025837.log` runs the showcase, `test_okfreq_showcase_runs_in_an_empty_project` PASSED, `result: pass at 083969f`.
- CI: `gh pr checks 120`: `preflight (3.12)`, `preflight (3.13)`, `cross-platform (windows-latest)` pass; `macos` fail, annotation "The job was not acquired by Runner of type hosted even after multiple attempts".
- Checked boxes: preflight (gate log), tests (diff and gate), documentation (C10). "No new warnings" is unchecked.
- Gaps: Windows-only long gate, macOS, the dropped "and" in the coverage map (seen in the diff) are all stated. `before-after.md` names no pair as not captured.
- No Review box, no `issue:` line, no `STALE` mark, no invented decision.
