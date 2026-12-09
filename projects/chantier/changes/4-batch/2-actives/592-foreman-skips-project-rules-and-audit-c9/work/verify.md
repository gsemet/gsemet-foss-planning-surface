# Verify CR-592

Head: db86b781cc2191b85ae3478aa488d203776662ca

Move judged: 77aaf0b -> db86b78 (join on CR-591 at 8a77129). `git range-diff 8a77129~1..77aaf0b 8a77129..db86b78`:
commit 1 differs only in tests/test_brief_bytes.py (docstring merge, foreman figure 7_200 -> 7_300 on a base already at 7_200);
commits 2 and 3 `=`; new commit db86b78 changes tests/test_reload_rules.py only (`brief_path(out)` replaces parsing `out[-1]`).
The base brought changes to brief.py, roles/briefs and the scenario, so every claim below was judged again at db86b78.
Previous note (VERIFIED at 77aaf0b) superseded.

1. Foreman brief holds `project rules (above this card): $CHANTIER rules` (db86b78).
   `chantier --project <planning> brief foreman --batch batch-34` (worktree build), then grep of
   `.git/chantier/briefs/chantier/batch-34/none-foreman.md`: line 59 `Repository: C:/Users/gaeta/Projets/chantier`,
   line 60 `project rules (above this card): $CHANTIER rules`.
2. Foreman card start step names `rules` then `status` (db86b78): same brief, line 9
   ``- Run `$CHANTIER rules` and read what it lists, then `$CHANTIER status`; send `ready` (`$CHANTIER host message-chief`).``
   roles.yaml foreman `commands: [foreman, next, rules, status, ...]` (git diff 8a77129 db86b78 -- skills/chantier/roles.yaml).
3. `status` batch line labels the floor `floor:` (db86b78): `git diff 8a77129 db86b78 -- .../status/ready_line.py` shows
   `; rules: {skill_dir}/references/floor.md` -> `; floor: ...`. Live capture carried from 77aaf0b (verifier/evidence/status-batch-line.txt):
   the move did not touch ready_line.py's patch; test proof below re-run at db86b78.
4. Tests (db86b78): `uv run --no-sync python -m pytest -q tests/test_reload_rules.py tests/test_brief_bytes.py tests/test_eval_audit_readers.py tests/test_driver_prompt.py`
   -> `120 passed in 103.50s`. Includes test_a_foreman_is_given_the_command_that_reads_the_project_rules (new brief_path helper) and the help-read audit cases.
5. Brief size (db86b78): `pytest tests/test_brief_bytes.py -s -k "foreman and starts"` -> `brief-bytes role=foreman bytes=7231`, `1 passed`;
   figure 7_300 = 7231 rounded up to next 100. The CR's own brief text is unchanged by the move (range-diff), so its growth stays 95 bytes.
6. Audit C9 (db86b78): `uv run --locked python evals/kit/dry_run.py --case audit-help-call` ->
   `ok audit-help-call: help reads with no epoch pass [C9]; a real `agents set` after them, and one whose quoted text holds `--help`, fail it` /
   `dry run: 1 of 1 cases as expected` / exit 0.
7. Long gate (db86b78): run by me, `gate CR-592 scenario --batch batch-34`; log work/gates/20261209-085946.log first line
   `gate CR-592 branch chantier/batch-34/cr-592-have-the-foreman-read-the-project-rules- head db86b781cc2191b85ae3478aa488d203776662ca`,
   last `result: pass at db86b781cc2191b85ae3478aa488d203776662ca` (WARN stack 841.0 s, surface-board 896.2 s over budget, not failures).
   `handoff CR-592` -> `[x] long gate passed`.
8. CI (db86b78): `gh pr checks 597`: just check ubuntu, macos 1/2 2/2, windows 1/2 2/2, eval-dry-run ubuntu and windows, just scenario ubuntu: all pass.
   PR head `db86b781cc2191b85ae3478aa488d203776662ca` (gh pr view 597 --json headRefOid).
9. Not proved (as the spec says): that a real Foreman runs `rules`; marked UNVERIFIED in Known gaps.

10. PR description (db86b78), second pass. `gh pr view 597 --json body -q .body` saved verifier/evidence/pr-body-db86b78-v2.txt;
    `diff` against work/pr-body.md: only a trailing blank line differs. `gh pr view 597 --json headRefOid` -> db86b781cc2191b85ae3478aa488d203776662ca.
    - Changes list vs `git diff 8a77129 db86b78 --stat` (9 files: audit.py, dry_run.py, foreman.md, roles.yaml, brief.py, ready_line.py,
      test_brief_bytes.py, test_eval_audit_readers.py, test_reload_rules.py): every file named, none unmentioned.
    - Figures: "7,100 to 7,300 (... measures 7,231)": the figure 7_300 is the diff's (7_200 on 8a77129, raised by CR-591's base,
      and 7_100 before both, per conflict-resolver/conflicts.md), 7,231 is claim 5. "95 bytes (7,136 to 7,231)": the CR's brief text
      from `git diff 8a77129 db86b78 -- foreman.md brief.py`: step text +46 bytes ("Read rules and `status`" 23 -> 69),
      new facts line "project rules (above this card): $CHANTIER rules" 48 + newline = 49; _foreman_lines' `*_base()` = the two old lines
      (brief.py:130-131). 46 + 49 = 95; 7,231 - 95 = 7,136.
    - Local gates: long gate = claim 7; `just check-changed` on CR-591's head, 366 passed: conflict-resolver/conflicts.md "after it: 366 passed;
      release-notes check ok", run on the tree the Driver then committed as db86b78 (its one change, test_reload_rules.py, is that fix; worktree clean).
    - CI: claim 8, 8 checks pass at db86b78.
    - Review box `Review: approved at db86b78`: `log CR-592` -> `2026-12-09T08:41:15Z driver note note=move 77aaf0b..db86b78 (join on CR-591) inspector approved at db86b78`.
    - No role named as a doer outside Internal references ("Foreman" is the product term of the change itself); no STALE mark;
      Known gaps carries the UNVERIFIED bullet (claim 9) and the three narrowed limits; renders: sections, tables, the <details> fold, no images.
    Holds.

Background task: none started in this pass (the gate, my earlier host task b23qoof17, exited 0 on its own).

VERIFIED
