# CR-706 description pass: NOT VERIFIED

Head: 8558425ac25589cf54cb1476c4aa690606036ed2
Judged: the body of https://github.com/gsemet/chantier/pull/769 as posted (`scratch/pr-body.forge.md`)
Failed: D1 Impacts, brief size figures: no proof at a judged SHA, and at odds with verify.md C22
Failed: D2 Test plan, "added ones read ... receipt label": no test reads a stored receipt label
Failed: D3 Test plan, box "they fail on the previous code" checked with no recorded proof
Failed: D4 Human decisions, "The session title says `SM`": not the user's decision
Failed: D5 Deliverables, "message prefixes are refused": no proof, nothing refuses them
Wording: 4, below

## Claims

All judged at 8558425 (`8558425ac25589cf54cb1476c4aa690606036ed2`).

D1 FAIL (8558425). Posted: "Site Manager's brief goes from 12515 to 12535 bytes ... the Foreman's
from 8696 to 8697 ... the others are unchanged or smaller". `grep -rnE "12515|12535|8696|8697"` in
the CR folder: besides the body and its copies, only `work/coder/r1.md`, measured at base `78bc0764`
on the uncommitted round 1 tree, a coder's note and no gate or evidence; the head and the base
(`dfb40f9`) both moved since. `verify.md` C22 and `verifier/brief-sizes.txt`, at `dfb40f9` and
`8558425`: site-manager 12521 -> 12537, foreman 8796 -> 8790 (shrinks).
Fix, the sentence from "Brief sizes" on: "Brief sizes, measured on `brief` output at `dfb40f9` and
`8558425`: no ceiling of `test_brief_bytes.py` is raised; the Site Manager's brief grows from 12521
to 12537 bytes and the 21 others shrink by 4 to 22 bytes."

D2 FAIL (8558425). `git diff dfb40f9 8558425 -- .../tests/test_cost_receipt.py
.../tests/test_board_activity_client.py`: the added cases are an old stored event `actor`, and an
old cost **row type** (`parametrize("kind", ...)`). `git grep -nE "steeringName|Chief of Staff,
steering" 8558425 -- .../tests hooks scenario`: no match (exit 1), so no test reads the stored
receipt label (`receipt.js` `steeringName`). `verify.md` C3 shows that label by a probe, not a test.
Fix: "added ones read an old stored event actor and an old cost row type".

D3 FAIL (8558425). Posted: "[x] New or changed tests (they fail on the previous code)". Neither
`verify.md`, `work/gates/` nor the evidence records a run of the new cases on the base; a search of
`work/` for "fails on the previous/base/old" finds nothing. Fix: record such a run with its SHA, or
post the box unchecked.

D4 FAIL (8558425). `02-answers.md` line 36 gives the `SM` title under "Settled by the Chief of Staff
on the critic's recommendations", not under the user's answers. Fix: remove the line from "Human
decisions" and add to "Autonomous decisions": "- The session title says `SM`, settled on the user's
behalf."

D5 FAIL (8558425). Posted: "the old command, role id and message prefixes are refused". Role id:
`verify.md` C2. Command: `skills/chief-of-staff/` is renamed away. Prefixes: no claim in
`verify.md`, gates or evidence; the messages are read by agents, and `git grep` of the CLI and the
cards finds no code or rule that refuses an old prefix. Fix: "There is no alias: the old command and
role id are refused, and the message prefixes are the new ones only."

## Checked and sound

- Render and diff (8558425): `gh pr view 769 --json body`: table, fold and five images in
  Deliverables; same text as `work/pr-body.md` (one blank line apart). The eight topics, the two
  unchanged pictures, the readers of old data and the four release note points match the diff and
  `verify.md` C1, C3, C33, C34. No `issue:` line, so no Issues References.
- Proofs (8558425): `gates/check-changed-rebase.txt` 5507 passed, 39 skipped
  (`conflict-resolver/conflicts.md` names the head); `gates/mod-rebase.txt` 137 pass; `log CR-706`:
  inspector approved at 8558425ac25589cf54cb1476c4aa690606036ed2, verdict VERIFIED at it;
  `gh pr checks 769`: six jobs `pass`, `headRefOid` is this head.
- Known gaps (8558425): the two pictures; `verify.md` has no `UNVERIFIED` claim and no pair that
  was not captured.
- Images (8558425): the five attachments answer 200 `image/png`; `sha256sum` of each equals its file
  in `verifier/evidence/`. Each was opened again: no username, login name or home folder (demo
  projects `shop-api`, `mobile-app`); captions and SHAs (`dfb40f9`, `8558425`) match.

## Wording

Wording: Deliverables: "Inbox page:" -> "Notifications page:"
Wording: Deliverables: "![Inbox page, before dfb40f9, after 8558425]" -> "![Notifications page, before dfb40f9, after 8558425]"
Wording: Changes: ", and two dated lines of `evals/results/`" -> ""
Wording: Human decisions: "The rename reaches `main` at the end of the batch." -> "The rename reaches `main` after the other changes under way, then every session starts again."
