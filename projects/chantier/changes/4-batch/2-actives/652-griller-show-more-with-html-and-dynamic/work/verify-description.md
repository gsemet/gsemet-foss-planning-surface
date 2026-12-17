Head: 0290b0959a4ed674df542018cc6f48cb7ba2d5f1

Description pass on PR 686's posted body (gh pr view, head 0290b09). Posted text equals work/pr-body.md (diff: one trailing blank line only).

Checked, ok:
- Renders: sections, Details fold, checkbox list; no images.
- Matches the diff (22 files): help topic grill-visuals, host rows show-visual (3 hosts), board-griller, spec-writer, concepts/planning docs, griller-skill closing + question tool, t3code ask-questions row, proof files, tests (grill_visuals, brief_bytes, host_rows, help_topics). No CLI code (verify.md part 5).
- Known gaps = the four UNVERIFIED items of the closing note.
- Review box: log note "r1 approved at 0290b095, committed as 0290b095".
- Verified box: verify.md at 0290b09. CI box: closing note, 8 jobs pass. Long gate: gate log pass at 0290b09.

Failed:
- Test plan, "Local gates at `0290b09`: `just check-changed origin/main` (531 passed)": the only proof is work/coder/r1.md line 15, written for the uncommitted state ("Not committed"), no SHA and no log. No `before first push at <sha7>: <command>: pass` note naming 0290b09 exists, and verify.md does not carry it. The fact "531 passed at 0290b09" has no proof at that head. Fix: record the run at 0290b09 (note and log naming the SHA), or reword to what CI proves ("CI green at 0290b09") and drop "531 passed" and the local-gate claim.

Wording: 0
