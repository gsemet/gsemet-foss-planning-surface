# CR-745 description check: NOT VERIFIED

Head: b9c26872f3c5769c9713745421b7d707ed8181c9
Posted title and body of PR 896 (draft), read with `gh pr view 896 --json title,body,headRefOid,isDraft`.
Failed: Impacts (see F1).

## F1. Impacts differs from the diff

Posted: "No visual change: tests and one guideline sentence only, no product code."
`git diff origin/main...HEAD` at b9c2687 also changes `docs/how-we-test.md` ("is the one exception" -> "is one
exception"), which the body does not mention. In `requirements/guidelines/project.guidelines.md` it changes more than
one sentence: the walk rule, a new bullet for PREVIEW-003 S1, "The one exception" -> "One exception", and the rule of
walks in real VS Code. "No visual change" and "no product code" are true (no file under `src/`).
Fix: "No visual change and no product code: tests, the project guidelines (the new exception) and one related sentence
of `docs/how-we-test.md`."

## Checked and holding

- Renders: sections, table and checkboxes are plain Markdown; no image, no fold.
- Summary, Deliverables, Changes: match the diff; cause of the second pass and both defects guarded: verify.md C1-C3; the
  simulated failure and the four points still checked: C7.
- Local gates: note `before first push at 1fe58de47: just check: pass`; rebase left the commit unchanged (verify.md C9).
- Review box: Driver note `move 1fe58de..b9c2687 (clean rebase) inspector approved at b9c26872f...`.
- CI green: `gh pr checks 896` at b9c2687: all pass, others skipping. `acceptance (rendering-core)` success in run
  52506044600 (C8); the two red jobs and their timeouts: C8.
- "Both passed on `main`": not in verify.md, proved here: `gh run view 52498585349` (push on main, head 27cd6f626):
  `acceptance (gfm)` success, `acceptance (palette-slash)` success. Both also success in run 52499769309 (1fe58de47).
- Autonomous decisions match the diff and C10. No `issue:` ticket in the specification. No `STALE` mark, no
  `UNVERIFIED` claim. Head has not moved.

## Wording (does not change the verdict)

Wording: Test plan: "`just check` passed before the clean rebase that gave b9c2687" -> "`just check` passed before the clean rebase that gave b9c2687, which left the commit unchanged" (the earlier SHA, 1fe58de, is not named; `chantier ship` flags it when it is)
Wording: Test plan: "timed out waiting for the VS Code window" -> "timed out waiting for the Studio page to be ready"
