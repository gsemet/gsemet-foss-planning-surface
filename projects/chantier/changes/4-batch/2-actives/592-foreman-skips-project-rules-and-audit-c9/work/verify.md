# Verify CR-592

Head: 77aaf0b28dc7252316dba7abc270f65d2147e555

Evidence in verifier/evidence/. All judged at 77aaf0b.

1. Foreman brief holds `project rules (above this card): $CHANTIER rules` (77aaf0b).
   `chantier brief foreman --batch batch-34` (worktree build) -> brief line 60 (verifier/evidence/brief-foreman-lines.txt):
   `project rules (above this card): $CHANTIER rules`, after `Repository:` (line 59).
2. Foreman card start step names `rules` then `status` (77aaf0b): brief line 9:
   `- Run \`$CHANTIER rules\` and read what it lists, then \`$CHANTIER status\`; send \`ready\` ...`.
   Test test_a_foreman_is_given_the_command_that_reads_the_project_rules: pass (verifier/evidence/tests.txt, 101 passed).
3. `status` batch line ends with floor label (77aaf0b), verifier/evidence/status-batch-line.txt:
   `...; merges: the user; floor: <worktree>/skills/chantier/references/floor.md (after a compaction, run your brief again)`.
   tests/test_reload_rules.py passes (tests.txt).
4. Audit C9 on prepared transcripts (77aaf0b): `uv run --locked python evals/kit/dry_run.py --case audit-help-call`
   -> `ok audit-help-call: help reads with no epoch pass [C9]; a real agents set after them, and one whose quoted text holds --help, fail it` / `dry run: 1 of 1 cases as expected` / exit 0 (evidence/dry-run-audit-help-call.txt).
   Case commands (dry_run.py:1351-1353): `agents set --help; U() {...}; U agents set --help 2>&1; U take -h` pass; same then `; U agents set CR-101 agent-1` fails; `agents set CR-101 agent-1 --note "see --help"` fails.
   tests/test_eval_audit_readers.py: pass (101 passed with the others), incl. the new parametrized help cases.
5. Brief size figure (77aaf0b): `pytest tests/test_brief_bytes.py -s -k "foreman and starts"` -> `brief-bytes role=foreman bytes=7128`; figure is 7_200 (7128 rounded up to next 100), docstring gains the CR-592 reason. Growth vs spec's 7,033 = 95 bytes (spec said about 90). Evidence/brief-bytes-head.txt.
6. Gates: long gate pass, log work/gates/20261209-075641.log first line:
   `gate CR-592 branch chantier/batch-34/cr-592-... head 77aaf0b28dc7252316dba7abc270f65d2147e555`; `handoff CR-592` shows `[x] long gate passed`.
   CI at 77aaf0b (gh pr checks 597): just check on ubuntu, macos 1/2 2/2, windows 1/2 2/2, just eval-dry-run, just scenario: all pass.
7. Minor, not blocking: the spec says "The PR states the measured growth"; the PR body states only the figure 7,100 -> 7,200, not the measured 95 bytes.
8. Not proved by these checks (as the spec says): that a real Foreman runs `rules`; left to the closing real-foreman eval.

Side effect: `brief foreman` rewrote the git folder's briefs/chantier/batch-34/none-foreman.md (overwritten at each run, by design).

VERIFIED
