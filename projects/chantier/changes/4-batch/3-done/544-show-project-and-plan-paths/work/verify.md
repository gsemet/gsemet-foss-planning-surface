# Verify CR-544, Show the project and plan paths in the pane and on the web Home

Head: eff8f3ce31a833e60caca9cf231a0106befee1b9

Third judgment, at the head `eff8f3c` (the CR's four commits on CR-543's amended head `b2cfdf3`, plus the test fix `eff8f3c`). Runs were made in the worktree, Windows, with the worktree's own `.venv`. The earlier NOT VERIFIED (at `fb62818`) was `just mod` red: the CR's own pane tests called the removed helper `skill($)`.

## 1. The head holds the same CR hunks as the judged ones (eff8f3c)

Command: `git range-diff fb62818b~3..fb62818b b2cfdf32..HEAD`.
Output: `1: d4d93a84 = 1: 1ea98a6b feat(board): show the project and plan paths ...`, `2: b13a24e4 = 2: f569517c ...`, `3: fb62818b = 3: bde71196 ...`, `-: -------- > 4: eff8f3ce test(board): use openBoard in the project-path pane tests`: three patches identical, one new.
Command: `git diff fb62818b HEAD --stat`: `hooks/register.test.tsx | 8 ++++----` (4 insertions, 4 deletions), nothing else. The new commit changes only the CR's own pane tests (`skill($)` to `openBoard($)`; `git diff b2cfdf32..HEAD -- hooks/register.test.tsx` shows `await openBoard($)` in all four). PASS.

## 2. The pane's tests and `just mod` (eff8f3c)

AGENTS.md: a change to `hooks/` passes `just mod` before its PR.
Command: `uv run --no-project python scripts/mod.py` (that is `just mod`), worktree at `eff8f3c`; exit 0.
Output (`work/verifier/evidence/just-mod-eff8f3c.txt`): `claude plugin validate .` then `130 pass`, `0 fail`, `Ran 130 tests across 1 file.`; `grep -c "^(fail)"` gives 0. The CR's four tests pass:
- `the board says the project's path, and the plan's only in a surface: a project's own folder`
- `... a project with a planning pointer`
- `... a session in the surface with two projects`
- `an index without the paths draws neither line and no error`
The four neighbour tests red at `fb62818` (`skill is not defined`) pass too, on CR-543's amended base. PASS.

## 3. Index, board payload, Home client, static checks (eff8f3c)

Command: `uv run --no-sync --project <worktree> python -m pytest -q skills/chantier/scripts/cli/tests/test_status_index_services.py .../test_board.py .../test_board_web_menu.py .../test_board_design.py`
Output (`work/verifier/evidence/pytest-eff8f3c.txt`): `80 passed in 24.66s`. They hold: a project alone gives `project_path` and `plan_path: null`; a project in a surface gives `plan_path` = `<surface>/projects/<name>` and the checkout as `project_path`; `dashboard_view` holds neither key; `project_paths` carries `plan_path` in a surface only; Home draws `projectBlock` before `batchBlock`, uses `project.p_plan`, has no `project.p_folder`, same keys in en and fr. PASS.
The live probes (throwaway project and surface, real `board.get` payload, the Home client modules run in node on it): carried from 873da35: the code they exercise is unchanged (claim 1: all three code patches `=`, the only change since the judged head is a test file); evidence stays in `work/verifier/evidence/api-payloads.txt`, `dashboard-view.txt`, `home-render.txt`.

## 4. CI, gates, the PR (eff8f3c)

Command: `gh pr checks 522` and `gh pr view 522 --json headRefOid`: head `eff8f3ce31a833e60caca9cf231a0106befee1b9`, draft; `just check (ubuntu-latest)` pass, `just eval-dry-run (ubuntu-latest)` pass; `just check (macos-latest)`, `just check (windows-latest)`, `just scenario (ubuntu-latest)` pending when read. Long gate: waived (`gate: waived (O-11, stack): run no long gate; validated by CR-548`), none run here; `scenario` passed at `873da35` and the code is unchanged since (claim 1).
The PR description: its Test plan names `just mod` at `eff8f3c` (130 pass), which I reproduced (claim 2); its CI line says pending at `eff8f3c`, true when written (now two of five green); its Known gaps names both missing screenshots ("no screenshot of the pane from a real session"), as AGENTS.md asks until one is there; the Verified line awaits this judgment. No image is attached, none to check. I captured no screenshot (a scratch run would show the home folder). Per the project's rule the missing screenshot is a Known gap the ready line quotes, not a failure.

VERIFIED
