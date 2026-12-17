# Diagnosis: 4 local failures at 79c5e70 (CR-654 rebased on CR-651's head c4d0f62)

Verdict: not CR-654's change, not the local environment. They are the base's (CR-651, branch
chantier/batch-36/cr-651-lighter-context-worker-notes-open-with-a, PR 684, head c4d0f62), whose CI
had not finished (queued) when this was run.

## Reproduction
Worktree head (79c5e70):
  cd <worktree>/skills/chantier/scripts/cli && uv run --no-sync --project <worktree> python -m pytest tests/test_brief_bytes.py tests/test_cli_runs.py -q
Base only (no worktree: `git archive c4d0f627 | tar -x -C work/debugger/base-c4d0f62`, then the worktree's
interpreter with PYTHONPATH=<extract>/skills/chantier/scripts/cli/src, cwd the extract's tests folder's parent):
  -> same 4 fail, 32 pass: test_brief_bytes [coder, conflict-resolver, investigator] and
     test_cli_runs [copilot].
Same run with the host variables unset (CLAUDECODE, AI_AGENT, CLAUDE_CODE_*, CLAUDE_PID,
CLAUDE_AGENT_SDK_VERSION, T3CODE_*): same 4 fail, byte counts identical.

## Cause and evidence
1. test_brief_bytes: figures coder 4400, conflict-resolver 4200, investigator 4200; measured 4471,
   4325, 4228 at the base and at the head (identical, so CR-654 adds 0 byte to these three). Commit
   c4d0f627 (CR-651, "worker notes open with a verdict block") grows references/coder.md,
   conflict-resolver.md, investigator.md and left BRIEF_BYTES and its history paragraph untouched
   (git diff c4d0f627..HEAD on the test shows only CR-654's own rows: demo-driver, chief-of-staff,
   griller). The test prints paths as one byte each, so the host's paths do not count.
2. test_cli_runs[copilot]: commit 79d9b08f (CR-651, "a bare 'context: not measured' on T3 Code and
   Copilot") makes `note <cr> context` print `context: not measured` for Copilot; the test at
   skills/chantier/scripts/cli/tests/test_cli_runs.py:119-123 still expects the old long line
   (`... (no agent recorded); autocompact 300000 (Copilot compacts), maximum 400000 (current settings)`).
   CR-654 does not touch that test or file (git diff c4d0f627..HEAD is empty for it). The claude
   variant passes.
3. CI was green at 7006439 because it ran on the older base (before CR-651's two commits landed
   under it); the rebase on c4d0f62 is what brings the 4 red tests.

## Place to fix
In CR-651 (its branch, PR 684), not in CR-654: raise BRIEF_BYTES for coder/conflict-resolver/investigator
to cover 4471/4325/4228 (with a CR-651 line in the history paragraph) and update the copilot expectation
in test_cli_runs.py:119-123 to the bare `context: not measured`. CR-654 gets them by rebasing on
CR-651's fixed head. Fixing them in CR-654 would put CR-651's work in CR-654's PR.
