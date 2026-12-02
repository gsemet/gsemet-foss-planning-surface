# Verify CR-544, Show the project and plan paths in the pane and on the web Home

Head: fb62818b115b81e54cee22bccd406748093ac1ff

Second judgment, after the restack move `873da35..fb62818` (conflict, onto the stack whose base is CR-543's `b9de5c2d`). Runs below were made in the worktree at this head, Windows, with the worktree's own `.venv`.

## 1. The move kept the CR's hunks (fb62818)

Command: `git range-diff 873da35~3..873da35 b9de5c2d..HEAD`.
Output: `1: 9e3e5d38 ! 1: d4d93a84 feat(board): show the project and plan paths ...` (differs only in the context lines of `test_status_index_services.py`: new neighbour imports `autostart`, `figures_text`, and a neighbour test above the CR's), `2: 29a57947 = 2: b13a24e4`, `3: 873da35a = 3: fb62818b`. The CR's code hunks (`status/write.py` `paths_view`, `board/state.py` `plan_path`, `home-project.js`, `home.js`, i18n, `types/index.d.ts`, `hooks/register.tsx`) read the same as at 873da35 (`git diff b9de5c2d..HEAD`). PASS.

## 2. Index, board payload, Home client, static checks (fb62818)

Command: `uv run --no-sync --project <worktree> python -m pytest -q skills/chantier/scripts/cli/tests/test_status_index_services.py .../test_board.py .../test_board_web_menu.py .../test_board_design.py`
Output (`work/verifier/evidence/pytest-fb62818.txt`): `80 passed in 149.38s`. These hold: a project alone gives `project_path` and `plan_path: null`; a project in a surface gives `plan_path` = `<surface>/projects/<name>`; `dashboard_view` holds neither key; `project_paths` carries `plan_path` in a surface only; Home draws `projectBlock` before `batchBlock`, uses `project.p_plan`, has no `project.p_folder`, same keys in en and fr. PASS.
The live probes (throwaway project and surface, real `board.get` payload, the client modules run in node on it) are carried from 873da35: carried from 873da35: the code they exercise is unchanged by the move (claim 1) and the same assertions pass here; their evidence stays in `work/verifier/evidence/api-payloads.txt`, `dashboard-view.txt`, `home-render.txt`.

## 3. The pane's tests at this head: FAIL (fb62818)

AGENTS.md: a change to `hooks/` passes `just mod` before its PR; the spec's Evidence names `hooks/register.test.tsx` parametrized over the three cases plus the index without the keys.
Command: `uv run --no-project python scripts/mod.py` (that is `just mod`), from the worktree at fb62818.
Output (`work/verifier/evidence/just-mod-fb62818.txt`): `122 pass`, `8 fail`, `Ran 130 tests`, `just mod: claude plugin test failed (1)`. All eight fail with `ReferenceError: skill is not defined`:

- the CR's four tests (`register.test.tsx:2006` and `:2023` call `await skill($)`):
  - `the board says the project's path, and the plan's only in a surface: a project's own folder`
  - `... a project with a planning pointer`
  - `... a session in the surface with two projects`
  - `an index without the paths draws neither line and no error`
- four neighbour tests (`a batch with {"spent_usd":...} says spent ...`, `a folded (paused) batch ...`, `register.test.tsx:1643,1658`), not the CR's.

Cause: the base commit `b9de5c2d` (CR-543, "open the pane on /chantier-board only") removed the helper `const skill = ...` and replaced its uses by `openBoard($)`. The CR's tests were written against the old helper and the move kept them (its conflict hunks were in this file's neighbourhood). The pane code is not at fault: in a copy of the tree at this head under the CR's `work/scratch/` (since removed), with the CR's two `await skill($)` calls (lines 2006, 2023) turned into `await openBoard($)`, `just mod` gave `126 pass`, `4 fail`, the four failures being the neighbour tests above, and the CR's four tests passed. Nothing was changed in the worktree.
CI does not run `just mod` (`justfile`: "not part of check: CI has no claude"), so a green CI does not cover this. FAIL: the CR's own pane tests are red at its pushed head, and the project's rule requires `just mod` to pass. The four neighbour failures are the base's (CR-542/543 stack), reported for the Driver but not this CR's.

## 4. CI, gates, the PR (fb62818)

`gh pr checks 522` at the head `fb62818b115b81e54cee22bccd406748093ac1ff` (`gh pr view 522 --json headRefOid`): `just check (windows-latest)` pass; macos, ubuntu, `just eval-dry-run` and `just scenario` pending at the time of the run. Long gate: waived (`gate: waived (O-11, stack): run no long gate; validated by CR-548`), none run here. The PR description's line "Local gates at `873da35`: `just mod` (123 pass)" and "Verified at `873da35`" are stale for this head (the move is a later head); its Known gaps still names both missing screenshots; no image attached. No screenshot of the pane or of Home was captured by me (not available to a scratch run without the home folder showing).

NOT VERIFIED
