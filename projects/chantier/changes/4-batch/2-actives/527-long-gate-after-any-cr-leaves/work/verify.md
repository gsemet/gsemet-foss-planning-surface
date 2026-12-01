# CR-527 verification

Head: 0ba8328240e2fd238c95430acf7d6bb85b426643

Worktree clean at that head (`git status --short` empty, `git rev-parse HEAD` = the SHA above).

## Claim 1: the diff against origin/main is one line, in scenario/run_scenario.py only (judged at 0ba8328)
Command: `git diff origin/main...HEAD --stat` and `git diff origin/main...HEAD`
Output: `scenario/run_scenario.py | 2 +-` / `1 file changed, 1 insertion(+), 1 deletion(-)`; the hunk in World.__init__ changes
`"COPILOT_AGENT_SESSION_ID"):` to `"COPILOT_AGENT_SESSION_ID", "T3CODE_THREAD_ID"):` in the tuple of variables popped from `self.env`.

## Claim 2: the red cause, by the real code path (judged at 0ba8328)
Command (from the worktree, `python -I`, `detect_host` from skills/chantier/scripts/cli/src/chantier/plugin_files.py, CHANTIER_HOST unset):
- `env -u CHANTIER_HOST CLAUDE_CODE_ENTRYPOINT=claude-vscode T3CODE_THREAD_ID=x uv run --no-sync --project . python -I -c "...detect_host()"` -> `t3code`
- `env -u CHANTIER_HOST -u T3CODE_THREAD_ID CLAUDE_CODE_ENTRYPOINT=claude-vscode uv run --no-sync --project . python -I -c "...detect_host()"` -> `claude`
Source (plugin_files.py:128-131): the `T3CODE_THREAD_ID` test comes before the `CLAUDE_CODE_ENTRYPOINT` test. So a T3 Code Driver's env, passed through to the scenario world, made preflight see t3code, not Claude in VS Code.

## Claim 3: the fix, by the real flow (judged at 0ba8328)
Command: `T3CODE_THREAD_ID=x uv run --locked python scenario/run_scenario.py --unit parallel` (exit 0, 198.9 s)
Output, first line: `ok  parallel (github): 311/311 checks, 198.9 s`
Transcript scenario/results/scenario-20261201-213540-25612.md, line 28: `- [x] preflight refuses Claude in VS Code (P1) and says to start nothing`
(Before the fix, per the CR's notes, the same unit was 310/312 with that check failing at 5776b305.)

## Claim 4: the forge's checks at that head (judged at 0ba8328)
Command: `gh pr view 497 --json headRefOid` -> `{"headRefOid":"0ba8328240e2fd238c95430acf7d6bb85b426643"}`
Command: `gh pr checks 497` ->
just check (macos-latest) pass 13m18s; just check (ubuntu-latest) pass 2m21s; just check (windows-latest) pass 12m28s; just eval-dry-run (ubuntu-latest) pass 1m46s; just scenario (ubuntu-latest) pass 7m11s.

## Gate
The CR's gate line is `waived (O-11, stack): run no long gate; validated by CR-538`; I ran none (the scenario run above is the unit `parallel` only, as the brief's evidence plan asks).

VERIFIED
