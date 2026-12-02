# Verify CR-533 "A mini status at each wake of the Chief of Staff"

Head: cec51885b3ad35247db3391d503d073bb875fe28

Verifier run at the worktree head above (`git rev-parse HEAD` = that SHA, `git status --short` empty). CLI run from the worktree's own code: `uv run --no-sync --project <worktree> chantier ...` (the base's CLI source is unchanged, so the worktree's `references/` are what `help` reads). All claims judged at cec5188.

## Claims

1. `help wake-status` prints the new page whole, with no project. (cec5188)
   Cmd (cwd = a temp folder with no project): `uv run --no-sync --project <worktree> chantier help wake-status`
   Output: exit 0; first lines `topic wake-status: a wake of yours: a watcher block, a scheduled check (chief-of-staff)` then `--- references/topics/wake-status.md ---` then the page. `diff` of the output against `topics/wake-status.md` shows only those two header lines extra: the page is whole. Saved: `work/verifier/evidence/help-wake-status.txt`. The page is 1,882 bytes (the spec aimed at about 1.5 KB; the PR's Known gaps says so).
   The page carries the spec's area 1: When (every watcher block and scheduled check, even with nothing to do; not the owner's own message, a Foreman-ended-turn notice, or another role; a ready-to-merge CR or the end of a batch gets the report once), How (one tool call `status`; direct mode `status --refresh --batch <batch> --epoch <n>`; no figure not printed), Shape 1 to 4 (first sentence, open asks, one line per CR still held, spend as printed), no batch: first sentence alone, not a report.

2. `help --for chief-of-staff` lists `wake-status`; `help --for foreman` does not. (cec5188)
   Cmd: `... help --for chief-of-staff | grep -n wake-status` -> `98:wake-status: a wake of yours: a watcher block, a scheduled check` (exit 0).
   Cmd: `... help --for foreman | grep -c wake-status` -> `0`.
   Registration in `topics.json`: `readings: ["topics/wake-status.md"]`, `roles: ["chief-of-staff"]`, `trigger: "a wake of yours: a watcher block, a scheduled check"`.

3. The Chief of Staff card paragraph sits just before the Direct mode paragraph, and `wake-status` is not in Rare cases. (cec5188)
   Cmd: `grep -n "^At each wake\|^Direct mode\|^Never:\|^End:" skills/chantier/references/chief-of-staff.md` -> line 35 `At each wake of yours (a watcher block, a scheduled check) answer with the mini status, even with nothing to do (`help wake-status`).`, line 37 `Direct mode (...`; line 36 is blank. `grep -n wake-status chief-of-staff.md` -> line 35 only (not in a Rare-cases list).

4. The sentences of the spec's area 3 (cec5188), by `git diff <base> HEAD` and grep:
   - `status-layout.md` intro: "A wake's mini status (`help wake-status`) is a third message with its own shape, not a report; this layout does not govern it." (grep count 1).
   - `topics/wakes.md` (the spec's `wakes-p2`): "A turn ends when `status` shows nothing you can act on; the Chief of Staff's wake ends with its mini status (`help wake-status`), the Foreman's with nothing more." (count 1).
   - `topics/watcher-events.md` (the spec's `watcher-events-p2`): the config / `tracker saw` / `surface pull brought` / `another session wrote` line is now "said in the mini status's first sentence, act on nothing"; the `specifying.parallel` or role-key line "a few words in the mini status's first sentence, no action"; `tracker saw`: "record nothing" kept; the other `board wrote` line "said in the mini status's first sentence, no action".
   - `hosts/t3code.json` line 512, `run-watcher` row: "Its prompt runs `$CHANTIER status`, starts the watcher by this row on its `watch: not running` line, and answers with the mini status (`help wake-status`)."
   Departures from the spec text, all declared in the PR's Autonomous decisions and judged acceptable: (a) the spec's pages `wakes-p2` / `watcher-events-p2` and its `steering` topic no longer exist at the base (`git grep wakes-p2 HEAD` empty; `topics.json` has `steering-reports` but no `steering` entry; cb81bc15 joined the -pN pages), so the edits are on `wakes.md` / `watcher-events.md` and `wake-status` is its own topic; the sentence "Then one message, in the report format" is not in the page at this base, so there was nothing to change there. (b) The t3code row's closing line was reworded to keep each means line under the host-rows test's limit: "Delete it (`delete_scheduled_task`) once no batch runs or is paused, when you arm your heartbeat, at your `final` (Foreman): never two tasks of yours at once." The old "at the batch's close" is covered by "once no batch runs or is paused". (c) The other `board wrote` line was also changed, false for the same reason.

5. No CLI source change; nothing outside cards, one host row and tests. (cec5188)
   Cmd: `git diff --stat chantier/batch-33/cr-534-say-take-stack-every-time-a-stack-is-due HEAD -- skills/chantier/scripts/cli/src | wc -l` -> `0`.
   Cmd: `git diff --name-only <base> HEAD | grep -v "^skills/chantier/references/\|scripts/cli/tests/"` -> empty. Nine files changed: chief-of-staff.md, hosts/t3code.json, status-layout.md, topics.json, topics/wake-status.md (new), topics/wakes.md, topics/watcher-events.md, tests/test_brief_bytes.py, tests/test_help_topics.py. No `agents/`, `com.github.copilot/agents/`, `roles.yaml` or status skill file.

6. The targeted tests pass at the head. (cec5188)
   Cmd (from `skills/chantier/scripts/cli`): `uv run --no-sync --project <worktree> python -m pytest tests/test_help_topics.py tests/test_brief_bytes.py -q -p no:cacheprovider`
   Output: `44 passed in 22.29s`.
   The tests carry the spec's rows: `test_help_prints_the_topic_whole_with_no_project` is parametrized over `lease` and `wake-status`, and the per-role listing asserts `("wake-status" in names) == (role == "chief-of-staff")`. `test_brief_bytes.py`: the chief-of-staff brief ceiling goes 26,000 -> 26,100 (PR: measured 26,036); the test passes.

7. The PR's sample in Deliverables matches `evidence/wake-status-sample.md`, and each figure is a printed one. (cec5188)
   Cmd: `gh pr view 511 --repo gsemet/chantier --json headRefOid,isDraft,baseRefName,statusCheckRollup` -> head `cec51885b3ad35247db3391d503d073bb875fe28`, draft true, base the CR-534 branch, five checks SUCCESS (just check ubuntu / macos / windows, just scenario ubuntu, just eval-dry-run ubuntu). The PR body diffed against `work/pr-body.md`: identical but one trailing blank line.
   The seven rows of the PR's table equal the evidence file's `status` excerpt and mini status (CR-520 `r2/3`, `step: coder r2`; CR-521 `waits for CR-520 working`; CR-533 `r1/3`, `step: coder r1`; CR-535 `r1/3`, `step: coder r1`, lease not confirmed since 23:48 (11 min ago); CR-536 `r1/3`, `step: inspector r1`; header `budget none (spent unknown)`). Each figure of the written message (rounds, steps, queued-behind, lease time, `Spent: unknown; no budget set`) is in the printed excerpt; no cost, time or step is invented.
   I cannot replay the 01:00 output of 2026-12-02. Cross-check of the printed forms with a plain read-only `status --batch batch-33` run now: `batch: shape stack; ... budget none (spent unknown)`, `CR-521 queued r0/3 ... waits for CR-520 working`, `CR-520 working r2/3 ... step: inspector r2`: the same line shapes and words the sample uses.

## Not proved here (stated, not hidden)

- The "UNVERIFIED" the PR names: that a Chief of Staff session follows the page at a real wake. Not testable by this CR's evidence (cards only); the spec's Evidence asks for the structure tests and the real sample, both proved above.
- The long gate is waived (O-11, stack, validated by CR-548); not run, none owed per the brief.
- `just check` was not re-run by me: cited from the Driver's note (passes at cec5188 on Windows) and the PR's three green `just check` jobs; the targeted tests above were run by me.

VERIFIED
