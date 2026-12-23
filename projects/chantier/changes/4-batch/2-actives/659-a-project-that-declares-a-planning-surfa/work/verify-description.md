# CR-659 description pass, PR 700 as posted

Result: VERIFIED
Head: 2e0943e30fd4f763fa3c1375c899be1f017a0b0b
open: none
Checked: the title and body read from the forge (`gh pr view 700 --json title,body,headRefOid`); the body equals `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` (a trailing blank line apart). 9 wording lines below, none changes the verdict.

## D1. Head and carried proofs (judged at 2e0943e)

- The PR's `headRefOid` and the worktree's head are 2e0943e.
- `git range-diff 1c95153..7851dd1 19ec4d0..2e0943e`: `1:  7851dd12 = 1:  2e0943e3`, the same patch, so the proofs of `verify.md` (7851dd1) carry.
- `$CHANTIER log CR-659`: `r1 approved at 1c95153, committed as 7851dd1`, then `carry head=a6e8bab... verdict_from=7851dd1` and `carry head=2e0943e... verdict_from=7851dd1`. The Review box names the move's head of a recorded pass.

## D2. It renders (2e0943e)

Headings, the text block, the lists and the `<details>` fold (blank line after `<summary>`) are well formed; no image; no empty or "None" section; no `issue:` line in the specification or the request, so no Issues References. No `STALE` mark. The CLI output is not coloured (no colour code in `cli.py`, `preflight.py`, `brief.py`, `opening.py`, `core/`), so no screenshot is owed.

## D3. It matches the diff (2e0943e)

`git diff HEAD~1 HEAD` (9 files): `declared_surface.py`, `plugin_files.py` (shared `section_entries`), `opening.py` (refusal, then `ensure_gitignore`), `preflight.py` (`P6 warn`), `brief.py` (`warning:` on stderr), `session-start-surface.md`, `docs/planning-modes.md`, `CONSTITUTION.md`, `test_declared_surface.py`. Each claimed change is there and none delivered is missing. Blast radius: `Repo.find()` is `Repo.find(readonly=True)` plus `ensure_gitignore` (`core/repo.py`), so `open` is otherwise as before.

## D4. Stated facts (judged at the SHA named)

- The 2026-12-21 event: `intake/request.md` (the request's own observation).
- Deliverables, clones, no fetch or switch: `verify.md` C1 to C6 (7851dd1) and the diff.
- Printed command drops typed options: `_way_out` prints `cli_command(there)` then `open`, `preflight` or `brief <role> [<cr>]` only; `verifier/evidence/before-after.md`. `--default-branch`, `--mode`, `--direct`, `--slots` are options of `open` (`declare/opening.py`).
- Trailing period and linked worktree (2e0943e): `python -I verifier/desc_probe.py <scratch>` under `uv run --locked --project <worktree>`, log `verifier/desc_probe.log`: `period: name read = 'demo.'`; `linked worktree: offered = ['s/projects/demo', 's-wt/projects/demo']`. Its throwaway repositories are removed.
- Windows scenario: `work/gates/20261223-212613.log` (7851dd1): `timed out  release (github)`, `result: stopped ... no pass`.
- CI (2e0943e), `gh pr checks 700` read now: `scenario` (ubuntu), `check` (ubuntu, windows 1/2 and 2/2), `eval-dry-run` (ubuntu, windows) pass; macOS `check` 1/2 and 2/2 pending.

## D5. Boxes, gaps and decisions

- Tests: `verify.md` C8. Evidence: `verifier/evidence/before-after.md` (base 1c95153, head 7851dd1). Review: D1. Verified: `verify.md` and D1. CI: D4.
- Local gates: nothing ran at 2e0943e (log: the only local gate is `scenario` at 7851dd1, which Known gaps states).
- No `UNVERIFIED` claim, no failed claim, no uncaptured pair.
- Autonomous decisions match `02-answers.md` (D1, D2, the three open questions): none invented or dropped.

## Wording

Wording: Summary: "a batch was opened as `batch-01` in the repository while the surface was at `batch-15`" -> "a new batch, numbered from 1, was opened in the repository itself, although the project's batches live in its planning surface"
Wording: Test plan: "New or changed tests (they fail on the previous code), at `2e0943e` (carried from `7851dd1`)" -> "New or changed tests (they fail on the previous code), at `2e0943e` (carried from `7851dd1`: clean rebase, same patch)"
Wording: Test plan: "Local gates at `2e0943e`: none before the push, the PR's CI is the pre-push gate" -> "Local gates at `2e0943e`: none at this head, the PR's CI is the pre-push gate (a local long-gate run at `7851dd1` did not finish, see Known gaps)"
Wording: Test plan: "Evidence: before at the base, after at `2e0943e` (carried from `7851dd1`), in text" -> "Evidence: before at `1c95153`, after at `2e0943e` (carried from `7851dd1`: clean rebase, same patch), in text"
Wording: Test plan: "Review: approved, committed at `2e0943e` (carried over a clean rebase)" -> "Review: approved at `2e0943e` (carried from `7851dd1`: clean rebase, same patch; approved at `1c95153`, committed as `7851dd1`)"
Wording: Test plan: "Verified at `2e0943e` (carried from `7851dd1`)" -> "Verified at `2e0943e` (carried from `7851dd1`: clean rebase, same patch)"
Wording: Known gaps: "The long end-to-end scenario did not finish on Windows: the local run" -> "The long end-to-end scenario did not finish on Windows at `7851dd1`: the local run"
Wording: Known gaps: "but not the other options typed" -> "but not the CR folders named to `open` or the other options typed"
Wording: Known gaps: "" -> "- Run without `--project` from the surface's own project clone (`projects/<name>/.repo`), `open` still refuses, but says no local clone was found although the surface is the folder around it."

## Verdict command

`$CHANTIER verdict CR-659 VERIFIED` at 2e0943e was refused (exit 2): `error: CR-659: verdict VERIFIED needs .../work/verify.md with a line "Head: <full SHA>" for the head 2e0943e it records: its Head: line names 7851dd1`. `verify.md` was left as it is (this pass writes here only), so no new verdict is recorded; the one carried from 7851dd1 stands.
