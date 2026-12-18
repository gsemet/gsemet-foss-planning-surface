# Description pass 2 CR-642 (PR 747)

Result: VERIFIED (F1 fixed, the three Wording lines applied)
Head: 651829ea02989d22dda69acbd8729d8075b498ad
Judged: the body read from the forge with `gh pr view 747 -R gsemet/markdown-okf-schema-studio --json body,headRefOid` (headRefOid = the head above; copy in `work/scratch/forge-body-2.txt`). It equals `work/pr-body.md` (only the trailing newline differs). Only F1 and the three Wording lines of `verify-description.md` were judged; the rest is carried from that pass (same head, same diff).

## F1: fixed

- Command: `git grep -n -E "(tests|implements)_req +SwRS-MDOKFSTUDIO-DELIV-(001|008|009|010|014)" HEAD -- test` at 651829ea. Output lists markers only for 001 S1, S3, S5; 008 S1; 009 S1, S5; 010 S2; 014 S1 (plus `@implements_req` lines of the wrapper). No marker for 001 S4, S6, S7, 008 S2, S3, 009 S3, S4, 010 S1, 014 S2.
- Body, Known gaps, third bullet as posted: names the nine scenarios that lost their marker; the six declared scenarios (001 S1, 001 S3, 011 S2, 014 S3, 036 S2, 008 S4) stay in the first bullet. Both lists agree with `verify.md` C7 and with the grep above.
- Test plan line "the scenarios that lost a marker are in Known gaps" is now true.

## Wording lines: applied

- Deliverables: "`delivery` is marked `apart` (okfreq lists an apart scope last, outside the product scopes)" is posted.
- Changes: "Requirement markers of the 13 delivery software requirements (SwRS) 001, 007-014, 016-018 and 036" is posted.
- Known gaps wording line (the bullet naming all nine) is posted as part of F1.

## Other checks

- Renders as before: sections, `<details>` with blank lines, one table, three before/after pairs with forge image URLs (not re-opened: no image changed since the earlier pass), Internal references last; no empty or "None" section; no `STALE` mark.
- No new fault found in the diff between the first checked copy and the posted body: the changes are the three lines above and the six image links (relative paths replaced by forge URLs).

Wording: 0 new.

Housekeeping: no server or background task started; no code edited.
