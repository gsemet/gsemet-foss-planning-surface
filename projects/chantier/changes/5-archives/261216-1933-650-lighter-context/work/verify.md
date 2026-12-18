# Verify CR-650

Head: 9738aa5bee37095a9c040bbbec91a1d1b6f918a5

Restack move 920569d..9738aa5 (new base CR-646 f064ee8; conflict in AGENTS.md resolved: the CR-640 text added to the `brief` bullet is carried into CONSTITUTION.md). Worktree clean (`git status --short`: empty). Scratch: work/scratch/v3 (removed.txt, const.txt, cmp.out). `git range-diff` shows the CR's own commit as the only changed one ("!"), the rest of the move is the base.

1. AGENTS.md short (9738aa5). `git show f064ee8:AGENTS.md | tr -d '\r' | wc -lc`: 490 lines, 53,105 bytes. Head: 153 lines, 16,611 bytes. PASS.

2. Guard and pinned-phrase tests (9738aa5). pytest of test_help_topics, test_host_rows, test_card_homes, test_command_names, test_board_read_key, test_board_running_lane, test_watch_seatless, test_launch_modes, test_gate_refusals: `235 passed in 124.90s`. Guard failure on over-limit copies carried from 920569d (the guard test is unchanged by the move: `git diff 920569d 9738aa5 -- skills/chantier/scripts/cli/tests/test_help_topics.py` only shows the base's card-size figures). PASS.

3. Nothing lost (9738aa5). Word comparison of the removed AGENTS.md lines (`git diff -U0 f064ee8 HEAD -- AGENTS.md`, minus lines) against CONSTITUTION.md (scratch/v3/cmp.py, cmp.out): the only differences are headings, index, opening paragraph, "see/below" rewordings and re-wrapped kept bullets, as at 920569d. The conflict text is carried: `grep -c "pr-body.checked-<n>.md"`: CONSTITUTION.md 1, AGENTS.md 0; no conflict marker in either (`grep -c "<<<<<<<\|>>>>>>>"`: 0, 0). The `brief` section holds "records nothing and runs no git write, but for the copies it saves in a CR's `work/scratch/` ... (CR-640)". PASS.

4. Kept rules unchanged, rank, not loaded at start, pointers, host row, baseline script, cards (carried from 920569d: the CR's commit differs from 920569d's only in the `brief` text above; AGENTS.md is 16,611 bytes both times, the host row, docs, script and tests are untouched by the move; `git diff f064ee8 HEAD --stat` lists the same 13 files; the tests of these claims are in the 235 passed above). PASS.

CI at 9738aa5: `gh pr checks 677`: all 8 jobs pending, not judged here.

Description (not judged here; the restack came after it): the posted body gives the old figures (AGENTS.md "490 lines / 52,733 bytes" before, CONSTITUTION.md "521 lines") and names 920569d in its boxes. At 9738aa5: before 490 lines / 53,105 bytes, after 153 / 16,611, CONSTITUTION.md 525 lines (`tr -d '\r' < CONSTITUTION.md | wc -l`). The Driver reposts the body and a description pass follows.

VERIFIED
