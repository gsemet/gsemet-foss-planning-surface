# CR-718 rebase onto CR-710 (005bc13e)
result: done, 4063424 -> adb1cee2, one commit, same message; not pushed
gate: `just check` (lifecycle guideline fast gate) NOT RUN, on the order's instruction; no tests run
checks: `requirements_log.py --check` passed; `just requirements-lint` exit 0 (okf-schema 0.22.0), no errors, no W006
open: none
note: the commit no longer changes the two tests and two SwRS files (lower CRs already do); see "Follow-up"

## test/core/render/plantUmlCache.test.ts
Took the base side of the hunk. The base (95fa393d) removed the `DIAG-018#S4` and `#S6` markers above
"a second render of the same source starts no process" and already marks `DIAG-047#S1` there.
CR-718 only meant to add the `DIAG-047#S1` line; its copy of the DIAG-018 lines was context, not a change.

## test/page/modules/firstClearance.test.ts
Kept the base line `PREVIEW-019#S3` (added by 9a790ba9). The CR-718 side of the hunk was empty.
The `PREVIEW-072#S1` and `#S2` markers CR-718 added are already in the base, once each.

## SwRS DIAG-047 and PREVIEW-072 (no conflict)
`tested_in_files` is identical in the base, so nothing is left to apply.

## requirements/tiers/log.md (auto-merged, one fix)
The CR-718 entry sits at the end of the `## 2026-12-28` section, after the CR-708 entries.
Added the missing blank line before its heading. Entry text unchanged.

## Lint warnings (exit 0, not fixed)
- `okfreq lint`: 34 W2 (broken cross-link) and 10 W12 (footnote without source); not compared with origin/main.
- wording check: title-length on SwRS-EDIT-139 (78 characters) and EDIT-140 (80), limit 70.

## Follow-up (for the Driver)
- The log entry still says DIAG-047 and PREVIEW-072 are "marked in their tests" under CR-718. In the stack,
  the markers come from 95fa393d and 9a790ba9. Reword or keep: not decided here.
- `work/pr-body.md`, the spec and the verification may list the four files that left the diff; not checked.
- Diff over 005bc13e: CONTRIBUTING.md, pyproject.toml, requirements/tiers/log.md, uv.lock.
