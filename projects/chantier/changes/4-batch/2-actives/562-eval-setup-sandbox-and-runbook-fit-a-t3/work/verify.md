Head: b9f95b2b67ad8ca6225179b2a94a7cdb7ef24d5f

Verifier of CR-562, judged at b9f95b2 (all claims). Evidence copies in `work/verifier/evidence/`. `just scenario` not run (red at the base e3954e6e, CR-561's own head, by the brief). Windows, uv 0.13.6, run from the worktree.

## 1. The docs at the head (b9f95b2)
Commands: `grep` over evals/README.md, evals/*/RUNBOOK.md, evals/kit/audit.py, setup.py; `git diff e3954e6e..HEAD -- evals/copilot/RUNBOOK.md | wc -c`.
- Two audit commands: `uv sync --locked --check --project` / `uv run --no-sync --project ... evals/kit/audit.py` counts: README 3/3, full 1/1, real-foreman 1/1, real-direct 1/1, claude-planted 1/1, audit.py docstring 2/2. PASS
- Old form `uv run --locked --project <this checkout> python evals/kit/audit.py`: none. The only `uv run --locked --project` left (README:561, audit.py:14) is the Copilot-recorded batch's `chantier cost` call, as the spec (Q9/Q14) keeps it. PASS
- evals/copilot/RUNBOOK.md: diff against e3954e6e is empty (0 bytes). PASS
- T3 Code budget: README:58,59,262-263 ($20 beside T3 Code $30, "one raise to $45, then the trash"); real-foreman RUNBOOK lines 17,20,104-106 ($30, `order budget --note 45`, `order drop CR-<n> --note trash`); real-direct RUNBOOK lines 14,65-67 (same). Other hosts' figures kept ($20, `$30`). PASS
- `one hour`: README:248, full:100, real-foreman:109, real-direct:70, one each; `gh workflow run`: grep finds nothing (rc 1) in README and all runbooks. PASS
- No refresh: grep `refreshes|uvx` over README, runbooks, setup.py finds nothing; `git diff e3954e6e..HEAD | grep 'uvx --refresh|refreshed'` finds nothing. The PR body (gh pr view 549) mentions uvx only in its "Known gaps" bullet (stale uvx build remains, not fixed here). PASS
- setup.py: `CHANTIER = uv run --no-sync --project`, `chantier init` with `uv run --no-sync` (git diff of setup.py). README:204 and :401 say the same. PASS

## 2. The audit's cost call, real flow (b9f95b2)
Command: `uv sync --locked --check --project <worktree>` then `uv run --no-sync --project <worktree> python work/proof-b.py <worktree> <scratch>` (output: evidence/proof-b-run.txt).
- `uv sync --locked --check`: "Would make no changes", exit 0 (standalone and inside the harness).
- Holder (PID 23060) held the venv's `.venv/Scripts/chantier.exe` with no sharing: another-process open gave `[Errno 13] Permission denied`, so the exe was really held.
- Under the hold the documented audit exited 0 (12 s); its `## Cost` section printed `batch-01: $0.001 over 90 model calls`, Foreman $0.000 / Driver $0.001 / Worker $0.000, no `not measured (...)` on the batch line (the `not measured` on the orchestration line is "no parent link on this host", a normal cost line). `os error 32` appears only in the scorecard's C21 row text, not as an error. PASS
- The harness's bonus old-form run: it needs a scratch git worktree with a synced venv; I may not create one, so it ran against an empty folder and failed at "Unable to find lockfile" (not an old-form result). Optional per the brief; not claimed.

## 3. Dry-run cases (b9f95b2), `uv run --locked python evals/kit/dry_run.py --case <name>`
- audit-cost-no-uv: `ok` (131 s): two audit commands, $30/$45, `one hour`, no `gh workflow run`; `uv sync --locked --check` exit 0; cost call argv runs no `uv`; uv shim first on PATH + held venv exe: claude exit 0, t3code exit 0, a figure each; planted failure prints `not measured (...)`; copilot: today's `uv run --locked` call. PASS
- t3code-setup: `ok` (8 s): `--budget 30` for the real campaigns on t3code, `CHANTIER =` and `chantier init` with `uv run --no-sync`; dry_run.py:1477-1480 also asserts `--budget 20` for real-foreman and real-direct on claude. PASS
- t3code-clean: `ok` (56 s): audit via sync check exit 0 then `uv run --no-sync --project`, exit 0, no failed check, 3 Driver tasks found. PASS
Outputs: evidence/case-audit-cost-no-uv.txt, case-t3code-setup.txt, case-t3code-clean.txt.

## 4. Diff scope (b9f95b2)
`git diff e3954e6e..HEAD --name-only`: evals/README.md, evals/claude-planted/RUNBOOK.md, evals/full/RUNBOOK.md, evals/kit/audit.py, evals/kit/dry_run.py, evals/kit/setup.py, evals/real-direct/RUNBOOK.md, evals/real-foreman/RUNBOOK.md: exactly the eight; no CLI source, card or version. PASS

VERIFIED
