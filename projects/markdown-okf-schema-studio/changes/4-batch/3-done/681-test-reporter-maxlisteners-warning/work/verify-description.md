# CR-681 description pass: VERIFIED (posted body of PR 805)

Head: 0e201c1dc97e35ebc63f70c798f25329f7b12fbe
open: none
Wording: 5 items, at the end of this file; none changes the verdict.

Judged: the body as posted (`gh pr view 805`), equal to `work/pr-body.md`; draft, base `main` = ab2b3c5 (`git ls-remote`), PR head = the SHA above. Paths below are relative to `work/`.

## Checks

- Renders: sections in order, no hard-wrapped lines, no image link, no fold. The one Mermaid block draws with Mermaid 12.4.1 of the worktree (`verifier/render-mermaid.mjs`; `verifier/evidence/description-mermaid.png`, looked at: all 9 labels readable, "After" drawn above "Before" (Wording 1); no username or home folder).
- Diff (`git diff origin/main...HEAD`, 6 files): the new reporter, the runner, the new case and the requirement note are all named; the rest is a header comment and the requirements log entry. No claimed change is missing. Nothing under `src/`; `scripts/**`, `test/**` and `requirements/**` are in `.vscodeignore` ("nothing in the extension or its package").
- Summary "4 `end` listeners per reporter, three passed the limit of 10": `node verifier/listeners-run.mjs <scratch>` (`verifier/evidence/description-listeners.log`), Node 24.22.2: 1, 2, 3 reporters give 4, 8, 12 listeners, warning at 3 only.
- Deliverables (same report, JUnit, signal line; limit untouched, nothing hidden): `verify.md` C3, C4, C5.
- Known gap: `scripts/visual-scope-paths.txt` read at head lists `scripts/node-test.mjs`, not `scripts/node-test-spec.mjs`; `equality-scope-paths.txt` does not either. `static-unit` and `static-windows-unit` run on this PR (`gh pr checks 805`).
- New case red on the previous runner: `verify.md` C1. Requirement and file list: the diff; `scratch/requirements-update.log`.
- Changelog "No user-facing change": no `CHANGELOG.md` in the diff, commit type `test`.
- Local gates: `just-check.log` (`unit` and `release-tests` FAILED, the 16 other steps passed); the 5 failed `unit` tests are each in `unit-rerun.log` (4 pass, studioLine fails once) and `studioLine-1..3.log` pass; `review-rerun.log` 64 passed; `scratch/c2-unit.log` 8483 tests, fail 0, 0 `MaxListeners`; `scratch/c2-clip-kit.log` 0.
- Review: `chantier log CR-681`: "r1 approved at ab2b3c5, committed as 0e201c1".
- Verified: `verify.md` head block, VERIFIED at 0e201c1.
- CI: `gh pr checks 805` at 0e201c1: every check not skipped passes. First attempt of `static-windows-unit`: `work/debugger/diagnosis.md`, log and notes (10.6 s, no totals, one re-run, cause not proven).
- Gaps: `verify.md` has no `UNVERIFIED` claim; no before and after is due (no visual change). The local `just check` failures and the CI flake are both stated.
- No `issue:` line; no invented or dropped decision (the choice not to raise the limit is stated under Deliverables). Title is a Conventional Commit subject that says what changes.

## Wording

Wording: Deliverables: "  end" (last line inside the Mermaid block, closing the "After" subgraph) -> "  end" followed by a line "  Before ~~~ After" (drawn with it, "Before" is on the left: `verifier/evidence/description-mermaid-suggested.png`, looked at, no username or home folder)
Wording: Test plan: "A solo `just unit` on the same change, before the commit, had 0 failures." -> "A solo `just unit` on the working tree over `ab2b3c5`, before the commit, had 0 failures."
Wording: Test plan: "scenarios unchanged), `just requirements-update`." -> "scenarios unchanged), `just requirements-update` on the working tree over `ab2b3c5`."
Wording: Autonomous decisions: "" -> "## Autonomous decisions (new section, before Internal references) - The listener limit was not raised, although these listeners are legitimate: with two reporters there is no need to."
Wording: Internal references: "" -> "🤖 Generated with [Claude Code](https://claude.com/claude-code)" (last line of the body)
