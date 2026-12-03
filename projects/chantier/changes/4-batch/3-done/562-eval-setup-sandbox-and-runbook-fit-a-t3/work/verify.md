Head: 36f7d4b7a0a80b4f4d6cb79881c82629c0f177ba

Verifier of CR-562 after a move (not a round). Windows, uv 0.13.6, run from the worktree at 36f7d4b (local, not pushed). Evidence in `work/verifier/evidence/`. The long gate `scenario` is not run here: the stack driver runs it at the stack's top.

## The move
- Old head b9f95b2 on old base e3954e6 (CR-561's old head); new head 36f7d4b on new base 4fd8da4 (CR-561's new head). Kind: conflict resolution (`git rebase --onto 4fd8da44 e3954e6e`; `evals/kit/dry_run.py` conflicted, resolved by the conflict-resolver, `work/conflict-resolver/conflicts.md`).
- Command: `git range-diff e3954e6e..b9f95b2 4fd8da44..36f7d4b`, and a per-file `git patch-id --stable` of `git diff e3954e6e b9f95b2 -- <f>` against `git diff 4fd8da44 36f7d4b -- <f>`. Output: same patch for evals/README.md, evals/claude-planted/RUNBOOK.md, evals/full/RUNBOOK.md, evals/real-direct/RUNBOOK.md, evals/real-foreman/RUNBOOK.md, evals/kit/setup.py; DIFF for evals/kit/audit.py (range-diff: hunk context only, `import os` now beside the CR's `import shutil`, the CR's lines unchanged) and evals/kit/dry_run.py (the docstring's `t3code-clean` line and `case_t3code_clean`'s return line merged with CR-561's text; `CASES`/`FUNCTIONS` hold both CRs' cases).
- `git diff --name-only e3954e6e 4fd8da44`: the base brought, among others, evals/kit/audit.py, evals/kit/dry_run.py and evals/SCORECARD.md, which the dry-run cases and the audit proof run: claims 2 and 3 are touched and judged again; claim 1's audit.py counts re-run too.
- `git grep -n -E '^(<<<<<<<|=======$|>>>>>>>)' -- evals` at 36f7d4b: no output. `python -m py_compile evals/kit/dry_run.py evals/kit/audit.py`: `compiled`.

## 1. The docs (36f7d4b)
- Re-run at 36f7d4b: `grep -c 'uv sync --locked --check --project'` README 3, full 1, real-foreman 1, real-direct 1, claude-planted 1, audit.py 2; `grep -c` of the old form `uv run --locked --project <this checkout> python evals/kit/audit.py`: 0 in all six; the only `uv run --locked --project` left is README:561 and audit.py:14 (the Copilot batch's cost call, kept by the spec). `git diff 4fd8da44..HEAD -- evals/copilot/RUNBOOK.md | wc -c`: 0. `grep -n 'gh workflow run'` over README and runbooks: rc 1. `git diff 4fd8da44..HEAD | grep -E 'uvx --refresh|refreshed'`: rc 1. PASS
- Budget figures ($30 / raise to $45 / trash for T3 Code), `one hour` lines, setup.py's `CHANTIER = uv run --no-sync --project` and `chantier init`: carried from b9f95b2: the README, runbook and setup.py patches are identical by patch-id and the base did not touch those files. PASS

## 2. The audit's cost call, real flow (36f7d4b)
Command: `uv run --no-sync --project . python work/proof-b.py . work/verifier/empty` (empty folder removed afterwards). Output: evidence/proof-b-run-36f7d4b.txt.
- Holder PID 28876 held `.venv/Scripts/chantier.exe`; another-process open: `[Errno 13] Permission denied`.
- `uv sync --locked --check`: `Would make no changes`, `exit=0`.
- Under the hold the documented audit: `exit=0 (11 s)`; `## Cost`: `batch-01: $0.001 over 90 model calls`, no `not measured` on the batch line. PASS
- The bonus old-form run failed against the empty folder (no lockfile), as at b9f95b2: not claimed.

## 3. Dry-run cases and `just eval-dry-run` (36f7d4b)
Command: `just eval-dry-run` (evidence/eval-dry-run-36f7d4b.txt): `dry run: 34 of 34 cases as expected`, `exit 0` (333 s).
- t3code-setup: `ok`: `--budget 30` for the real campaigns, `CHANTIER =` and `chantier init` with `uv run --no-sync`. PASS
- t3code-clean: `ok: audit (uv sync --locked --check, exit 0, then uv run --no-sync --project) exit 0, no failed check, ... 3 Driver tasks (thread: in the log, node: in the store, ...) ... a task left out of the store fails the found check`: CR-562's audit commands and CR-561's checks both hold after the merge. PASS
- audit-stack-merge, audit-cleanup (CR-561's, kept by the resolution): `ok`. PASS
- audit-cost-no-uv: `ok` in the full run. Command `uv run --locked python evals/kit/dry_run.py --case audit-cost-no-uv` (evidence/case-audit-cost-no-uv-36f7d4b.txt): `ok ... claude exit 0, t3code exit 0, a figure each; planted: not measured (...); copilot: today's uv run --locked call`, `1 of 1`, exit 0. PASS
- Observation, not a failure: in the full run the same case reports `claude exit 1` (the case asserts the cost figure, not that exit code). It runs after CR-561's `audit-cleanup` on the shared clean world; alone it reports `claude exit 0`. That ordering effect comes from CR-561's case's restore on the shared world, not from CR-562's patch; noted for CR-561.

## 4. Diff scope (36f7d4b)
`git diff --name-only 4fd8da44..HEAD`: the same eight files as at b9f95b2 (evals/README.md, the four Claude runbooks, evals/kit/audit.py, dry_run.py, setup.py); no CLI source, card or version. PASS

## Carried
- The PR description pass: carried from b9f95b2: description VERIFIED there; the move does not change what it claims (the CR's patch is the same but the merged dry_run.py lines). It still names b9f95b2 as head until the push.
- `just check`: not re-run by me; the conflict-resolver's run at 36f7d4b passed (work/scratch/cr-check-36f7d4b.log, cited, not claimed by me).

VERIFIED
