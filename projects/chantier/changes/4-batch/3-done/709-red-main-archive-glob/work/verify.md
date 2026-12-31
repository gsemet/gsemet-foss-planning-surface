# CR-709 verification, PR 770

VERIFIED
Head: a8906046beecce8fb31212d71b5b21e344bd5662
Claims: C1 to C6 proven.
open: none

## Claims

All judged at a8906046. Base: origin/main = merge base = dfb40f9f. `<cr>` is the CR folder, `<py>` the worktree's `.venv/Scripts/python.exe`.

C1 proven: pin 11:02 with the old `*{n}-*` + `next` lookup fails both cases (judged a8906046).

- Setup: `git archive a8906046` of the plugin into scratch; `<cr>/work/verifier/variants.py` wrote the check-only copies there (worktree untouched).
- Command: `<py> -B -m pytest ... -k test_close_refuses_a_claude_batch_it_cannot_price .../test_v_old1102.py`, exit 1.
- Output (`<cr>/work/verifier/c1-old-lookup-at-1102.txt`): `2 failed in 34.34s`; case0 and case1 fail at `test_v_old1102.py:278` (the spec's line 274 plus the 4 added lines); the page read is `'# CR-101 Held\n\n✅ merged · batch-01...'`, as in the CI failure the spec cites.

C2 proven: the committed test (pin `2026-12-31T11:02:00Z`) passes both cases (judged a8906046).

- Command, in the worktree: `<py> -B -m pytest -p no:cacheprovider -v -k test_close_refuses_a_claude_batch_it_cannot_price skills/chantier/scripts/cli/tests/test_open_empty_batch.py`.
- Output: `[case0] PASSED`, `[case1] PASSED`, `2 passed, 13 deselected in 190.39s`.

C3 proven: both cases pass at 11:01 and at 15:30 (judged a8906046).

- Command: as C1, on `test_v_new1101.py` and `test_v_new1530.py` (only the pinned time changed), exit 0.
- Output (`<cr>/work/verifier/c3-pinned-1101-1530.txt`): `4 passed in 12.17s`.

C4 proven: no product file touched, no assertion removed or loosened (judged a8906046).

- Command: `git diff --numstat origin/main...HEAD` -> `7 1 skills/chantier/scripts/cli/tests/test_open_empty_batch.py`, the only file.
- Command: `git diff origin/main...HEAD`: adds the `clock` import, a comment, `monkeypatch.setattr(clock, "_fixed", [])`, `clock.fix("2026-12-31T11:02:00Z")` before `open_batch`; the one removed line is the `next(...glob(f"*{n}-*"))` lookup, replaced by two one-match unpackings (`*-101-*`, `*-102-*`). No `assert` line is in the diff.

C5 proven: the search holds; no other lookup by number has the defect (judged a8906046, base dfb40f9f).

- Commands: `git grep -nE "glob\(|fnmatch"` over the CLI's tests, `scenario`, `evals/kit`, `scripts` (filtered to hits with a digit, a number placeholder or "archive"); the same paths for `5-archives` with `glob|iterdir|listdir|scandir|startswith|endswith|in .*\.name|re\.|next\(`; `git grep` for name matching (`in x.name`, `.name.startswith|endswith|split`, `re.*(.name`) over the tests, `scenario`, `evals/kit`.
- Number lookups in an archive's name use a whole part: `test_demo_driver.py:249`, `run_scenario.py:13232` (`*-<n>-*`), `:6785` (`<date>-*-10[1245]-*`), `:13127` (regex `\d{6}-\d{4}-101-`), `audit.py:1400` (`6-trash/??????-????-<n>-*`), and the two new lines.
- Name or slug lookups (safe): `test_no_pr.py:133`, `:207`, `test_study.py:370`, `:386`, `run_scenario.py:6782`, `:11405`, `:13494`, `:13513`, `:14102`, `:14134`.
- Folders whose name holds no time (safe): `test_brief_step.py:139` (`*101*` in `2-actives`), `test_demo_driver.py:69`, `:222`, `:241`, `audit.py:1397` (`3-done/<n>-*`).
- The other hits are file globs or literal paths.

C6 proven: the gate's checks and the PR's `just check` jobs on Linux and Windows are green at the head (judged a8906046).

- `gh pr checks 770 --watch`, exit 0 (`<cr>/work/gates/verifier-ci-watch-a890604.txt`), and `gh pr view 770`, `headRefOid` a8906046: `just check (ubuntu-latest)` pass 16m46s; `just check (windows-latest, 1/2)` pass 16m35s; `just check (windows-latest, 2/2)` pass 32m39s; also `just scenario (ubuntu-latest)` pass, `just eval-dry-run` ubuntu and Windows pass. Run 52966786244.
- Local `just check-changed`: not run by me (not my check). The Coder's log `<cr>/work/gates/check-changed-r1.txt` ends `563 passed`, `wait-end exit=0`; it names no SHA and ran before the commit. The CI `just check` above, a superset, is the proof at the head.

## Not a claim of the specification

The local long gate `scenario` had no recorded pass at a8906046 when this was written: `handoff CR-709` shows `[ ] long gate passed` and `gate running` (log `20261231-134504.log`). Not run or judged here.

No image in this CR's proof; the PR's description was not judged (full pass).
