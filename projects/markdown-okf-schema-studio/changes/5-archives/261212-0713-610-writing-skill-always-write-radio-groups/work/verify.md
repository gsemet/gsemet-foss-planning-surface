Head: 49ebd02cfc2da69defceaaf9f2f422f9bdccf210

All claims judged at 49ebd02 (`git rev-parse HEAD` in the worktree; `git diff HEAD~1` read in full).

1. Radio groups section, single example, Common mistakes (a)-(d), Choices row, Taste pointer, examples.md sentence, definition-list example, guideline rules 2/3 and "How to check", SwRS S1/S2, log entry: present in `git diff HEAD~1` as specified. SKILL.md is 178 lines (`wc -l`), under the 179 allowed. `MAX_SKILL_LINES = 180`. Pass.
2. Tests at 49ebd02: `npm run compile` then `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/writingSkill.test.js`: 15 pass, 0 fail (new tests, definition list family, 100 columns, shape).
3. Fail-first on the previous skill (HEAD~1 `skills/` with the new compiled test): 7 fail, 8 pass; the four new tests, the 100-column test and the families test fail (the two "target" failures come from my copy lacking the user guide files, not the CR). Backs the PR's "seen failing first".
4. Real flow, rendering the SKILL.md "Radio groups" example with `renderPreviewDocument` (probe, removed after): `SKILL example radiogroup: 1 radio: 2 checked: 1 labelledby: true diag: []`. The mistaken form (`( ) Pilot first` / `(x) Everyone at once` with no `- `): `radiogroup: 0 radio: 0 checked: 0 labelledby: false diag: []` (no radio, no warning, as the CR says).
5. SwRS CORE-073 and the guideline agree with the test constant (180, 179 lines or fewer). `okfreq validate --check-links`: only pre-existing W2 broken-link warnings on unrelated SwRS (PALETTE-264, REVIEW-226); none on CORE-073. `git status` clean (no diff left). I did not run `just requirements-update`.
6. Commit type: `docs(skill): always write radio groups as a Markdown list`; no CHANGELOG change in the diff.
7. CI: `$CHANTIER log CR-610`: `gh pr checks 687 at 49ebd02: static, static-windows, security, viewer-graph, visual-scope, checks pass; heavy jobs skipped by design`; `before first push at 49ebd02: just check: pass`.
8. PR #687 description (as posted, draft): renders; Changes match the diff; Review box matches log notes `r1 approved at c9d7510, committed as 49ebd02`; no STALE mark; "CI green" left unchecked while CI pending/skipped heavy jobs is consistent.

No probe app or background task was started. Two scratch copies I made were removed (no process left).

Wording: none.

VERIFIED

Description pass (posted body of PR #687 read from the forge, at 49ebd02cfc2da69defceaaf9f2f422f9bdccf210):
- Body renders (sections in template order, fenced example uses a four-backtick fence). Changes match `git diff HEAD~1 HEAD --stat` (SKILL.md, examples.md, test, SwRS CORE-073, guideline) at 49ebd02. "seen failing first (5 failures)" and "just requirements-update run" are recorded in work/coder/r1.md; "5" agrees with my fail-first run (7 fails, 2 from my copy). Review box matches the log note `r1 approved at c9d7510, committed as 49ebd02`; CI note and `just check` note match the log. No internal reference, no STALE mark, no UNVERIFIED gap.
Wording: Changes: "- SwRS CORE-073 and the writing-skill maintenance guideline are updated to match." -> "- SwRS CORE-073, the writing-skill maintenance guideline and a dated entry in `requirements/tiers/log.md` are updated to match."

VERIFIED
