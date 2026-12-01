# CR-519 before and after

Before: base `0830cbb3dbacf3e8637998576202221e46d559df` (detached worktree `v519-base`).
After: pushed head `fc52f44a5e58881a849908ceff7382be6776c56d` (detached worktree `v519-head`).
CLI run in each: `uv run --no-sync --project <wt> chantier --skill <wt>/skills/chantier help ...`
(after `uv sync --locked --offline` in each detached worktree).

| Pair | Shows | Reproduce |
| --- | --- | --- |
| `help-board-v519-base.txt` / `help-board-v519-head.txt` | one page `board-p1.md` -> `board.md` | `chantier help board` |
| `help-direct-mode-switch-v519-base.txt` / `-head.txt` | four parts p1..p4 + `direct-mode-back.md` -> `direct-mode-switch.md` + `direct-mode-back.md` | `chantier help direct-mode-switch` |
| `help-list-v519-base.txt` / `-head.txt` | identical (`topics: 192; ...`), `diff -q` silent | `chantier help` |
| `new-test-at-base.txt` / `tests-head.txt` | the new test fails at the base (83 part files listed), the four test files pass at the head (46 passed) | `pytest ...::test_no_topic_page_is_cut_in_parts` |
| `proof-head.txt` / `proof-mutated.txt` | proof script PASSED at the head (exit 0), FAILED with one byte changed in `topics/board.md` (exit 1) | `python work/scratch/proof.py <wt> 0830cbb3` |
