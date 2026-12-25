# CR-682 description pass: VERIFIED

Head: 36e84274e88e26015fc73448718eee8692d5bc83

- The missing Known gaps bullet is posted; the Evidence line says the SHAs that were run.
- open: none

## This pass (failed items and the change only)

At `36e84274e88e26015fc73448718eee8692d5bc83`. `gh pr view 736 --json
title,body,headRefOid,baseRefName,isDraft,state`: `headRefOid` is the head above (and the
worktree's `git rev-parse HEAD`, tree clean), PR draft, open, title unchanged.

The change since the text judged last: `git diff --no-index --ignore-space-at-eol
work/scratch/pr-body.checked-1.md work/scratch/pr-body.posted-2.md` (the posted body) shows the new
Known gaps bullet, the new Evidence line and one blank line at the end. Nothing else.

## Known gaps bullet: holds

"No before and after by a real run for a gate elsewhere, its kept result, `--resend` and the cleanup
line: the second clone's worktree path was too long for Windows. Tests prove them, and the CI
scenario also runs the gates and the resend; the cleanup line is proved by tests only."

- Not captured, and why: `verifier/evidence/before-after.md`, "Not captured"; `verify.md`, "Not
  proved by the real flow".
- CI scenario runs the gates and the resend: `verify.md`, C9 and C10 (`remote-driver`, 9/9 checks).
- Cleanup line by tests only: `verify.md`, C8 (`test_what_is_left_on_the_machine`); the Grep of
  `cleanup|resend` in `scenario/run_scenario.py` shows no `cleanup:` check in the remote case.

## Evidence line: holds

"before at `abae305`, after at `0a335d7`, carried to `36e8427` (the commit added since changes only
the gate's run id); one id per gate run: before at `e2d6164`, after at `36e8427`"

- The SHAs: `before-after.md`, the head lines and its delta section (`e2d61645`, `36e84274`).
- The added commit: `git show --stat 36e84274`: `clients/gate_step.py` and
  `tests/test_remote_steps.py` only. The restack under it: `verify.md`, "This pass".

## Rendering

`gh api repos/gsemet/chantier/pulls/736` as `application/vnd.github.html+json`: headings, lists, the
diagram, the fold and the six checked boxes render; no image; no username or home folder.
