# CR-674 verification

Result: VERIFIED
Head: c034d631b551bf403a11d47415406e31061f6fe0
open: none
First pass; base c1505b8f. PR https://github.com/gsemet/chantier/pull/723 (head matches the worktree).

## Proof files (in the CR folder)

All claims below are judged at c034d631b551bf403a11d47415406e31061f6fe0.

- `evidence/verifier-runs.md`: real `help` runs, written by `work/verifier/run_cells.py`.
- `evidence/verifier-help-sync-1a.txt` (dev output) and `evidence/verifier-help-sync-4.txt` (plugin output).
- `evidence/verifier-tests.md`: the CR's own tests, written by `work/verifier/run_base_tests.py`.

## Claims

E1 `help sync` by mode: PASS. Each cell's stdout equals, line for line, the text built from the shipped `topics.json`, `topics/main-checkout.md` (whole in every cell) and `sync-checkout.md`; all exit 0 (`verifier-runs.md`, "help sync by mode"). Command: `help sync`.
- 1a/1b/1c: checkout on the chantier project (live surface with `--project`; worktree as cwd; a scratch repository whose manifest names chantier): `sync-checkout.md` whole, 7,259 bytes.
- 2a/2b: checkout on another project (launcher, so `uvx --from <worktree> chantier --skill ...`; and the dev form): the one line, 3,298 bytes.
- 3/3b/4: plugin copy (`git archive` of the head, no `.git`) on chantier (scratch and live surface) and on another project: the one line.
- 5a/5b/5f: no project found (a folder outside any repository, by `GIT_CEILING_DIRECTORIES`): the one line, exit 0.
- 5c/5d/5e: ambiguous surface; `--project` naming no folder; `CHANTIER_ROOT` naming no folder: the one line, exit 0.
- The line is exactly `--- references/sync-checkout.md: only for chantier's own dev mode, not printed ---`.
- Served source: `uv run --project <worktree>` and `uvx --from <worktree>` import the worktree's `chantier`; the copy's `uvx` imports its own build from uv's cache. The `uvx` runs used the CR worktree and the scratch copy, never the main checkout.

E2 no project lookup without a dev reading: PASS. With `GIT_TRACE`, from another repository, an ambiguous surface and `--project` on the live project: `help lease`, `help topics` and `help --for foreman` make 0 git calls; `help sync` and `help sync lease sync` make one lookup (1 `rev-parse`; 2 with `--project`), so once per call. The scratch repository's `git status` is empty after all runs (nothing written). `commands/help.py` `show` computes `dev` once, before the print loop, with `Repo.find(readonly=True)` and `plugin_files.is_dev_mode`.

E3 prepared `topics.json` refused, naming the topic: PASS. Real CLI with `--skill` on the scratch copy, `help sync`, exit 2 with `topics.json: topic sync: ...` for: dev file missing; dev section empty; dev heading missing; unknown key alone; `dev` plus another key; `dev` plus a host key; empty value; non-string value. The map refusals name both permitted maps. Controls: a valid `{"dev": "v.md#Full"}` gives the one line in plugin mode, and prints the section once the copy is made a checkout and the project is chantier.

E4 tests: PASS. `verifier-tests.md`. Run although CI covers the head, by the card's one exception (the CR adds tests; a base failure has no CI proof); only `test_help_pages.py` and the walking tests of the two help test files.
- Head tests on base c1505b8f: 10 failed, 43 passed (3 prepared refusals, 5 mode cells, 2 lookup cases). The `[True-chantier]` mode cell passes on base, as expected: dev-mode output is unchanged.
- Same targets at the head: 53 passed.
- Head copy with `sync-checkout.md` removed: the walking tests fail (5 failed), so the dev reading's file is still checked.

E5 byte counts: PASS. Fresh runs 1a and 2a: dev 7,259 bytes, plugin 3,298 as written (CRLF), 3,961 smaller; with LF 7,228 and 3,284, 3,944 smaller.

D1 PASS: the diff `c1505b8f..c034d63` touches none of `batch-plan.md`, `board-restart.md`, `main-checkout.md`, `host-allow-broad.md`, `hosts/claude-code.md`.
D2 PASS: `sync-checkout.md` is not in that diff (same path and text).
D3 PASS: the mode is `plugin_files.is_dev_mode`; the diff adds no flag or environment variable.
D4 PASS: plugin mode prints the one line (E1).

Spec 2, the one topic: PASS. `topics.json` diff: only `sync`'s second reading becomes `{"dev": "sync-checkout.md"}` (plus the `paths` description); name, roles and trigger unchanged; `grep -c sync-checkout topics.json` is 1.

Spec 3, documents: PASS. The diff updates `CONSTITUTION.md` "`help`" (project found read-only, git reads included), `commands/help.py`'s docstring, `declare/help.py`'s text (seen in `chantier --help`) and `CONTRIBUTING.md`; each matches the behaviour seen in E1 and E2.

CI and long gate: `gh pr checks 723` at head c034d63 (`gh pr view`: `headRefOid` c034d631..., `CLEAN`): `just check` ubuntu and windows 1/2, 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: all pass. The last is the pipeline's long gate, so no local gate was run and there is no local gate log; `handoff CR-674` shows the long gate box unchecked. The local Windows run that `AGENTS.md` asks of a stack's top is not claimed here (`status` names CR-675 as the long gate owed).

Images: none captured. The PR's description was not judged (full pass).
