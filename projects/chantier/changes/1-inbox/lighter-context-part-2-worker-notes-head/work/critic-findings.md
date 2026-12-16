# Spec critic findings (2026-12-16), for the writer of part 2 (notes' head block, lean CLI outputs, the cards)
Findings of the critic on the un-split spec that belong to part 2: 3, 7, 8, 9, 2.
2. `help` pages are the largest CLI output a Driver reads (27 % of tool results, 163 calls, 1.31M of 4.91M characters in 35 transcripts, an upper bound). Decision Q13: NOT in this CR; state the volume and send it to the P2 item "lighter cards".
3. A notes file right but with no head block: decision Q14: the Driver reads it by its headings, writes a note and goes on; no restart (not `help trouble-worker`'s restart).
7. `topics/restart.md` line 4 (`resume: closing`) says read `work/verify.md` with no range; `topics/conflicts.md` line 7 holds the format check of `conflicts.md`. Add both to the table with the read rule and the block.
8. The block misses what the next steps need: `cr-path.md` line 19 sends back what `r<n>.md` marks `open` or leaves unmarked (an unmarked checklist item counts as an open point); lines 55 and 60 need each claim's SHA, the evidence files `verify.md` names and the `UNVERIFIED` claims: add them to the parts the closing reads.
9. The block is written "last", but `verdict VERIFIED` is refused until `verify.md` holds the `Head:` line (`commands/delivery.py`, `_verify_note_gap`) and that line is in the block: "last, and for the Verifier before `verdict`".
Also (shared with part 1): name CR-638, 642, 645 in the overlaps; CR-640 rewrites the same cards (this CR is after it).
