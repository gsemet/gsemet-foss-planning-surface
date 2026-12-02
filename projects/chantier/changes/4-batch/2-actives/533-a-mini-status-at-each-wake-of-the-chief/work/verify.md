# Verify CR-533 "A mini status at each wake of the Chief of Staff"

Head: 9eba7e336592fd6ef1f50ebbd65b1282e4c5d6e8

Judged at the head above after the restack move `cec5188..4df615c (conflict)` and the later rebase to `9eba7e3` (on CR-521, `6b814611`). `git rev-parse HEAD` = that SHA and `git status --short` is empty. CLI run from the worktree's own code: `uv run --no-sync --project <worktree> chantier ...`; `help` read the worktree's `references/`.

Move check: the CR's single commit is the same patch before and after the last move.
Cmd: `git range-diff 4df615c8~1..4df615c8 HEAD~1..HEAD` -> `1:  4df615c8 = 1:  9eba7e33 docs(cards): answer each Chief of Staff wake with a short plain status` (`=` is an identical patch). The merged hunks are therefore the neighbours' (CR-516..521, CR-534) own changes underneath. The claims below were re-run at the new head, not carried.

## Claims

1. `help wake-status` prints the new page whole, with no project. (9eba7e3)
   Cmd (cwd = an empty temp folder): `uv run --no-sync --project <worktree> chantier help wake-status` -> exit 0; line 1 `topic wake-status: a wake of yours: a watcher block, a scheduled check (chief-of-staff)`, line 2 `--- references/topics/wake-status.md ---`, then the page.
   Cmd: `diff <(sed '1,2d' out | tr -d '\r') <(tr -d '\r' < topics/wake-status.md)` -> empty (`PAGE-WHOLE`; the worktree file is CRLF on this checkout, git's is LF: `git ls-files --eol` says `i/lf w/crlf`). Saved: `work/verifier/evidence/help-wake-status-9eba7e3.txt`.
   Page size in git: `git show HEAD:skills/chantier/references/topics/wake-status.md | wc -c` -> 1882 (spec said about 1.5 KB; the PR's Known gaps names it).
   The page carries the spec's area 1: When (every watcher block and scheduled check, even with nothing to do; not the owner's own message, a Foreman-ended-turn notice or another role; a ready-to-merge CR or the batch's end gets the report once, **For you** first), How (one tool call `status`; direct mode `status --refresh --batch <batch> --epoch <n>`; no figure the CLI did not print), Shape 1 to 4 (first sentence, open asks, one line per CR still held, spend as printed, never an invented 0), no batch: first sentence alone, and "not a report: no `status --refresh`, no cost tables, no delivery time".

2. `help --for chief-of-staff` lists `wake-status`; `help --for foreman` does not. (9eba7e3)
   Cmd: `... help --for chief-of-staff | grep -n wake-status` -> `99:wake-status: a wake of yours: a watcher block, a scheduled check`.
   Cmd: `... help --for foreman | grep -c wake-status` -> `0`.
   `topics.json` entry (read with python): `{'readings': ['topics/wake-status.md'], 'roles': ['chief-of-staff'], 'trigger': 'a wake of yours: a watcher block, a scheduled check'}`.

3. The Chief of Staff card paragraph sits just before the Direct mode paragraph; `wake-status` is not in Rare cases. (9eba7e3)
   Cmd: `grep -n "^At each wake\|^Direct mode\|wake-status" skills/chantier/references/chief-of-staff.md` -> line 35 `At each wake of yours (a watcher block, a scheduled check) answer with the mini status, even with nothing to do (`help wake-status`).`, line 37 `Direct mode (...`; `wake-status` appears on line 35 only.

4. The sentences that became false are changed (area 3). (9eba7e3)
   Cmd: `git diff HEAD~1 HEAD -- skills/chantier/references` shows:
   - `status-layout.md` intro: "A wake's mini status (`help wake-status`) is a third message with its own shape, not a report; this layout does not govern it."
   - `topics/wakes.md`: "A turn ends when `status` shows nothing you can act on; the Chief of Staff's wake ends with its mini status (`help wake-status`), the Foreman's with nothing more."
   - `topics/watcher-events.md`: the config / `tracker saw` / `surface pull brought` / `another session wrote` line "said in the mini status's first sentence, act on nothing"; the `specifying.parallel` or role-key line "a few words in the mini status's first sentence, no action"; "`tracker saw`: record nothing" kept; "no action" and "record nothing" stay.
   - `hosts/t3code.json` `run-watcher` row (read with python): "Its prompt runs `$CHANTIER status`, starts the watcher by this row on its `watch: not running` line, and answers with the mini status (`help wake-status`)."
   Cmd: `help wakes | grep -c "mini status"` -> 1; `help watcher-events | grep -c "mini status"` -> 2 (the CLI prints these edits).
   Departures from the spec text, declared in the PR's Autonomous decisions, judged acceptable: (a) the spec's `wakes-p2`, `watcher-events-p2`, `steering-reports-p2` and its `steering` topic are gone at this base (`git grep -n "wakes-p2\|watcher-events-p2\|steering-reports-p2" HEAD` -> empty; `topics.json` has `steering-messages` and `steering-reports` but no `steering`), so the edits are on `wakes.md` and `watcher-events.md` and `wake-status` is its own topic; the sentence "Then one message, in the report format" no longer exists (`git grep -n "in the report format" HEAD -- skills/chantier/references` -> empty), so nothing was left to change. (b) The t3code row's closing line is reworded to stay under the host-rows test's limit: "Delete it (`delete_scheduled_task`) once no batch runs or is paused, when you arm your heartbeat, at your `final` (Foreman): never two tasks of yours at once." (the old "at the batch's close" is covered by "once no batch runs or is paused"). (c) The other `board wrote` line ("said in the mini status's first sentence, no action") is also changed, false for the same reason.
   Neighbours: the remaining "one line to the user" sentences in the references are `sync-checkout.md:17` (a sync failure) and `topics/steering-reports.md:4` (a Foreman stopped on an error, still no tool call). Neither is a wake's watcher line, and the spec keeps the Foreman-ended-turn notice as is. No second page contradicts the mini status.

5. No CLI source, agent, roles or status-skill change; nothing outside cards, one host row and tests. (9eba7e3)
   Cmd: `git diff --name-only HEAD~1 HEAD | grep -v "^skills/chantier/references/\|scripts/cli/tests/"` -> empty. `git diff --stat HEAD~1 HEAD -- skills/chantier/scripts/cli/src agents com.github.copilot | wc -l` -> `0`. Nine files: chief-of-staff.md, hosts/t3code.json, status-layout.md, topics.json, topics/wake-status.md (new), topics/wakes.md, topics/watcher-events.md, tests/test_brief_bytes.py, tests/test_help_topics.py.

6. The tests pass at the head, and carry the spec's new rows. (9eba7e3)
   Cmd (from `skills/chantier/scripts/cli`): `uv run --no-sync --project <worktree> python -m pytest tests/test_help_topics.py tests/test_brief_bytes.py tests/test_card_homes.py tests/test_card_names.py tests/test_plugin_files.py -q -p no:cacheprovider` -> `115 passed in 35.89s`.
   The diff of the tests: `test_help_prints_the_topic_whole_with_no_project` is parametrized over `lease` and `wake-status`; `test_for_lists_only_that_roles_topics` asserts `("wake-status" in names) == (role == "chief-of-staff")`; `test_brief_bytes.py` raises the chief-of-staff ceiling 8,700 -> 8,900 (the card's one line; the test passes, so the brief is within it).

7. CI at the head: five checks green. (9eba7e3)
   Cmd: `gh pr view 511 --repo gsemet/chantier --json headRefOid,isDraft,baseRefName,statusCheckRollup` -> head `9eba7e336592fd6ef1f50ebbd65b1282e4c5d6e8`, draft true, base `chantier/batch-33/cr-521-group-chantier-help-and-list-each-role-s`; `just check` on ubuntu, macos and windows, `just scenario` (ubuntu) and `just eval-dry-run` (ubuntu): all SUCCESS. The long gate is waived (O-11, stack; validated by CR-548): none run here.

8. The PR's real sample (Deliverables) matches `evidence/wake-status-sample.md`, and each figure is a printed one. (carried from cec5188: the sample is a recorded output of 2026-12-02 01:00, the CR's patch is identical at this head per the range-diff above, and `evidence/wake-status-sample.md` is unchanged)
   Judged at cec5188: the seven rows of the PR's table equal the evidence file's `status` excerpt and mini status (CR-520 `r2/3`, `step: coder r2`; CR-521 `waits for CR-520 working`; CR-533 `r1/3`, `step: coder r1`; CR-535 `r1/3`; CR-536 `r1/3`, `step: inspector r1`; `budget none (spent unknown)`); no cost, time or step is invented. A read-only `status` run then showed the same line shapes and words.
   PR body vs `work/pr-body.md`: `diff` differs by one blank line at the end only.

## Not proved here (stated, not hidden)

- The PR's checklist still names `cec5188` ("Local gates at `cec5188`", "Verified at `cec5188`", "CI green at `cec5188`", "Review: approved at `a11c696`, committed as `cec5188`"); the head is `9eba7e3` after the restack. Not a defect of the change; the Driver updates the body's SHAs at hand-back.
- That a Chief of Staff session follows the page at a real wake: not testable by cards-only evidence (the PR names it UNVERIFIED). The spec's Evidence asks for the structure tests and the real sample, both proved above.
- `just check` was not re-run by me; the targeted tests above were run by me at the head, and the three `just check` jobs of CI are green at the head.

VERIFIED
