# Verify CR-650

Head: 34262f1bc9a925e3caac914e073d5fb0c57f5fd4

Base: chantier/batch-36/cr-646-batch-kanban-a-soft-shadow-where-a-colum. All claims judged at 34262f1. Scratch files: work/scratch/v, work/scratch/copy (a git-archive copy of the head, never the worktree). CI not judged (macOS 1/2 re-running, per the brief).

1. AGENTS.md is short (34262f1). `git show <rev>:AGENTS.md | tr -d '\r' | wc`: base 484 lines, 51,244 bytes; head 153 lines, 15,737 bytes. PASS.

2. Guard (34262f1). `pytest ... test_help_topics.py test_host_rows.py test_card_homes.py test_command_names.py test_board_read_key.py test_board_running_lane.py test_watch_seatless.py test_launch_modes.py test_gate_refusals.py`: 224 passed. On the scratch copy with AGENTS.md at 553 lines / 16,537 bytes: `1 failed`, "AGENTS.md is 553 lines and 16,537 bytes; the limits are 500 lines and 18,000 bytes. Move text to CONSTITUTION.md or to a guideline in .agents/guidelines/; never raise the limit." With 156 lines / 18,740 bytes: `1 failed`, same message with those figures. Worktree untouched (git status clean). PASS.

3. Nothing lost (34262f1). Words of base AGENTS.md lines 77-415 (the two removed bullets) vs CONSTITUTION.md, whitespace-split, bullet dashes ignored (work/scratch/v/cmp.py, cmp.out). Words lost, as a multiset: next x2, one, bullet, bullet's, and trailing-punctuation forms (`command;`, `agent);`, `add`);`, `cost;`, `issues.json`;`, `(below):`). Each explained: "the next bullet's" and "the next bullet names" became 'the section "The git exceptions"'; "(below):" became '(in "The commands"):'; the `;` forms are the end of a paragraph that is now followed by a heading (`command.` then "## The surface server's exceptions", etc.). The "next" x2 are those two cross-references; "one" is the paragraph start re-capitalised ("One"). Words added: the opening paragraph, the index, 33 headings (themes and one per command), and the planning sync paragraph moved under its own heading "The planning sync" (words kept; it stood in the middle of the "forge calls" text before). PASS.

4. Kept rules unchanged (34262f1). `git diff -U0 base..HEAD -- AGENTS.md` hunks: @@ -34 (profiles: "see `CONSTITUTION.md`"), -60 (forge calls: "see `CONSTITUTION.md`"), -76 and -78,338 +78,7. Added lines: those cross-references (line 34, 60, 62-ish, 76) and the new 7-line bullet. Nothing else. PASS.

5. Rank (34262f1). New bullet: "That file is part of the project's rules, with the same rank as this one, read by section: before you change what a command, the surface server, a watcher or the planning sync reads, writes or runs, read its section there. A new exception is written there, not in this bullet; a new written file or use of the network also goes in the "no setup" bullet." CONSTITUTION.md opening: "It is part of the project's rules, with the same rank as `AGENTS.md`, which sends here. It is read by section ...". It is named as code, not a link. PASS.

6. Not loaded at start (34262f1). `test_rules_does_not_list_the_constitution` passes (in the 224). PASS.

7. Pinned phrases and pointers (34262f1). Tests of the section 2 table pass (in the 224). Search `git grep AGENTS.md` for exception/forge call/scope/fourth/models set/griller in the tracked files outside CONSTITUTION.md and release notes: remaining hits are about the project's rules in general (CONTRIBUTING.md:110, docs diagrams, scenario/README.md, protective-rules P11), none sends to AGENTS.md for a moved exception. CONTRIBUTING.md (3 places), docs/protective-rules.md C26 and board/griller.py header now name CONSTITUTION.md. PASS.

8. Host row (34262f1). t3code.json: "Driver's first call in chantier's repo, before the shorter `AGENTS.md`: 69.9k tokens; no setting cuts it: `docs/proofs/t3code.md#start-driver`." (replaces the old line; no date, test_host_rows forbids it). docs/proofs/t3code.md start-driver adds batch-35's figure: 2026-12-10 10:20 UTC to 2026-12-12 19:52 UTC, 69,888 tokens, 35 Drivers, "before the shorter `AGENTS.md` of CR-650", the script, the unchanged host limit, and "The figure with the shorter AGENTS.md does not exist yet". No figure for the shorter file. test_host_rows passes. PASS.

9. Baseline script (34262f1). `python experiments/context.py <project's own transcripts folder> 2026-12-10T10:20:00Z 2026-12-12T19:52:00Z` (the README's command; transcripts are still on the machine). Output: CR Driver 35 / 69,888 / 130,417 / 136,991; Verifier 88 / 31,127 / 70,202 / 89,902; Inspector 80 / 30,851 / 65,331 / 75,126; Coder 60 / 31,663 / 78,527 / 96,080. Identical to spec section 4. The script and README hold no home path or user name (grep). PASS.

10. Cards do not grow (34262f1). test_the_cards_stay_within_their_totals is in test_help_topics.py (passed); the diff of that file adds only the two new tests and an import, no figure changed. PASS.

Wording: none (no PR description was asked of me).

VERIFIED

## PR description pass (posted body, head 34262f1)

Checked against the diff, this file and `gh pr checks 677` (all 8 jobs pass at 34262f1, macOS rerun green). Figures AGENTS.md 484/51,244 -> 153/15,737 and CONSTITUTION.md 514 lines: match. Fault: the posted "553 lines and 18,740 bytes" pairs two separate copies (claim 2: 553 lines / 16,537 bytes, and 156 lines / 18,740 bytes), so it has no proof. The new bullet is 7 lines (git diff of AGENTS.md; claim 4 says 7-line), not 8.

Wording: Deliverables: "AGENTS.md: ... replaced by one 8-line bullet" -> "replaced by one 7-line bullet"
Wording: Test plan: "the guard fails on copies of 553 lines and 18,740 bytes" -> "the guard fails on a copy of 553 lines and on a copy of 18,740 bytes"

NOT VERIFIED (description only; the CR's own claims above stay VERIFIED at 34262f1)

## PR description pass 2 (posted body, head 34262f1bc9a925e3caac914e073d5fb0c57f5fd4)

`awk 'NR>=77&&NR<=84' AGENTS.md | wc -l` in the worktree at 34262f1: 8. The bullet starts at line 77 ("The CLI's scope:", kept) and ends at line 84; the diff's added hunk (+78,7) counts only the 7 new lines after the kept first one. So "7-line bullet" is wrong for the bullet. CI: `gh pr checks 677`, 8 jobs pass at 34262f1. Other figures (484/51,244 -> 153/15,737; 514 lines; 553 lines; 18,740 bytes) match claims 1-2.

Wording: Deliverables: "replaced by one 7-line bullet" -> "replaced by one 8-line bullet"
Wording: Deliverables: "batch-35's measured first call" -> "the measured first call of a Driver in the last batch" (internal reference outside Internal references; also in Human decisions: "batch-35's figure")

NOT VERIFIED (description only)

## PR description pass 3 (posted body, head 34262f1bc9a925e3caac914e073d5fb0c57f5fd4)

Posted body read with `gh pr view 677 --json body`. Bullet: AGENTS.md lines 77-84 = 8 lines (pass 2 count), body says "8-line": match. No batch-35 or other CR/batch mention outside Internal references. Figures 484/51,244 -> 153/15,737, CONSTITUTION.md 514 lines: match (claim 1; wc at head). Guard "a copy of 553 lines and a copy of 18,740 bytes": claim 2. "613 passed": work/scratch/gate5.log line 26 and coder/r2.md. CI: `gh pr checks 677`, 8 jobs pass at 34262f1 (macOS both pass). Files listed in Changes match `git diff --stat` (13 files). Review box: notes "r2 approved at 2378f8e, committed as 34262f1b". Verified box: claims 1-10 above at 34262f1. Host-row figures: claim 8. Details fold and sections render.

Wording: none

VERIFIED (description)
