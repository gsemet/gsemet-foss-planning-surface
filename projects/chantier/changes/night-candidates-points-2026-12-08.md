# Candidate CRs to specify tonight for batch-34 (not asked for by the user one by one)

- Fix the flaky long-gate case of the seat take and the surface entry read (inbox `flaky-surface-entry-server-json-read` merged into `2-backlog/P1/flaky-seat-take-watcher-ci-case`).
  evidence: `backlog-review-2026-12-08.md` (planning folder): seen 4 times (CI, local, 2 gates of CR-561), cause found; `run_scenario.py` line 2504 still reads with no retry.
- In a stack, tell the Driver its right base before its pre-push gates, by one line the CLI prints, with no new rule (`2-backlog/P1/stack-base-known-late`).
  evidence: `5-archives/batches/batch-33.md` line 92: 3 CRs ran check, CI and long gate again.
- Fix the false C9 alarm of the eval audit and give the Foreman card a command for "Read rules" (`1-inbox/foreman-skips-project-rules-and-audit-c9`).
  evidence: `backlog-review-2026-12-08.md`: the false alarm failed eval run 10 (396/398); `evals/kit/audit.py` lines 1025-1030 have no `--help` filter.
- Make the PR body readable by an outside reader at the first draft, preferably by lightening the check rather than adding card text (`2-backlog/P1/pr-body-outside-reader`).
  evidence: `5-archives/batches/batch-33.md` line 88: 15 Verifier passes refused over 12 CRs.
- Analysis CR with no PR: check what the plugin's mod really does on T3 Code with the Claude provider, and correct the host reference's rows.
  evidence: `skills/chantier/references/hosts/t3code.json` rows `compact`, `write-guard`, `reload-after-compact` say no hook ("never tried"), yet a T3 Code session received after a compaction the reload message of `hooks/register.tsx` line 31, word for word.
