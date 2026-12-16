# Verify CR-650

Head: 920569daf8de8cb8b72bf5a03a7ecce853fe0a0f

Restack move 0362926..920569d (new base cdc16d3). The base now carries renames ("forge hub" -> "forge reader", "server" -> "Board"), so the moved text and the cross-references were redone: every claim is judged again at 920569d. Scratch: work/scratch/v2 (removed.txt, const.txt, cmp.out; copy = git archive of HEAD, never the worktree). Worktree clean (`git status --short`: empty). CI at 920569d: `gh pr checks 677` shows all 8 jobs pending, not judged here.

1. AGENTS.md is short (920569d). Base cdc16d3 AGENTS.md, CRLF as LF (`git show cdc16d3:AGENTS.md | tr -d '\r' | wc`): 490 lines, 52,733 bytes. Head: 153 lines, 16,611 bytes. PASS.

2. Guard (920569d). pytest of test_help_topics, test_host_rows, test_card_homes, test_command_names, test_board_read_key, test_board_running_lane, test_watch_seatless, test_launch_modes, test_gate_refusals: 235 passed. On the scratch copy with AGENTS.md at 553 lines: `1 failed`, "AGENTS.md is 553 lines and 17,411 bytes; the limits are 500 lines and 18,000 bytes. Move text to CONSTITUTION.md or to a guideline in .agents/guidelines/; never raise the limit." On a copy at 154 lines: `1 failed`, "AGENTS.md is 154 lines and 19,612 bytes; ..." with the same message. PASS.

3. Nothing lost (920569d). Words of base cdc16d3 AGENTS.md lines 83-421 (the two removed bullets) against CONSTITUTION.md, whitespace-split, bullet dashes ignored (scratch/v2/cmp.py, cmp.out). Words in the base and not in CONSTITUTION.md, as a multiset: one x1, next x2, bullet x1, bullet's, and forms with trailing punctuation (command; agent); add`); cost; issues.json`; (below):). Each explained: "the next bullet's / next bullet names" became a reference to the section on git exceptions; "(below):" became (in "The commands"):; the ";" forms end a paragraph now followed by a heading; "one" is re-capitalised. Added: opening paragraph, index, headings (themes, one per command, "First and second exceptions" and so on). The planning sync paragraph is kept whole under its own heading "The planning sync" (it stood inside the removed text). PASS.

4. Kept rules unchanged (920569d). `git diff -U0 cdc16d3 HEAD -- AGENTS.md`: the hunks are "see `CONSTITUTION.md`" cross-references (lines 34, 60, 62 area, 76), re-joined line wraps of kept bullets, the removal of the two bullets and the new 8-line bullet (lines 77-84). No other rule text changed. PASS.

5. Rank (920569d). New bullet: "That file is part of the project's rules, with the same rank as this one, read by section: before you change what a command, the Chantier Board, a watcher or the planning sync reads, writes or runs, read its section there. A new exception is written there, not in this bullet; ..." CONSTITUTION.md opening: "It is part of the project's rules, with the same rank as `AGENTS.md`, which sends here." Named as code, not linked. PASS.

6. Not loaded at start (920569d). test_rules_does_not_list_the_constitution passes (in the 235). PASS.

7. Pinned phrases and pointers (920569d). Tests of the spec's section 2 table pass (in the 235). `git grep AGENTS.md` for exception, forge call, scope, fourth, models set, griller outside CONSTITUTION.md: only generic hits (docs diagrams "reads the project's AGENTS.md"), none sends there for a moved exception. CONTRIBUTING.md, docs/protective-rules.md C26 and board/griller.py header name CONSTITUTION.md. PASS.

8. Host row (920569d). t3code.json line: "Driver's first call in chantier's repo, before the shorter `AGENTS.md`: 69.9k tokens; no setting cuts it: ..."; docs/proofs/t3code.md start-driver: 2026-12-10 10:20 UTC to 2026-12-12 19:52 UTC, 69,888 tokens, 35 Drivers, mark "before the shorter `AGENTS.md` of CR-650", the script named, "The figure with the shorter `AGENTS.md` does not exist yet". No figure for the shorter file. test_host_rows passes (in the 235). PASS.

9. Baseline script (920569d). `python -I experiments/context.py <project's own transcripts folder> 2026-12-10T10:20:00Z 2026-12-12T19:52:00Z`: CR Driver 35 / 69,888 / 130,417 / 136,991; Verifier 88 / 31,127 / 70,202 / 89,902; Inspector 80 / 30,851 / 65,331 / 75,126; Coder 60 / 31,663 / 78,527 / 96,080 = spec section 4. `grep -c "gaeta\|/Users/"` on the script and README: 0 and 0. PASS.

10. Cards do not grow (920569d). test_the_cards_stay_within_their_totals is in test_help_topics.py (passed); its diff adds only the new tests, no figure raised. PASS.

Description (not judged; the restack came after it): the posted body still names 34262f1 in its Test plan and gives the old base's figures (AGENTS.md "484 lines / 51,244 bytes" before, "153 lines / 15,737 bytes" after; CONSTITUTION.md "514 lines"). At 920569d they are 490 / 52,733 -> 153 / 16,611, and CONSTITUTION.md is 521 lines (`tr -d '\r' < CONSTITUTION.md | wc -l`). The Driver reposts the body and a description pass follows.

VERIFIED
