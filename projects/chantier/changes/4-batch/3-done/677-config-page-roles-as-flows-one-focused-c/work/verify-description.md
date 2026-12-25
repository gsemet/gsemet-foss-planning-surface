# CR-677 description pass (PR 727, reposted body)
result: VERIFIED (F1, F2, F3, F4 hold; the changed text holds)
Head: 268ed758d16f8babc515c4c53d1cef5b6f0bde38
failed: none
open: none
Accepted, not fixed, and said in Known gaps: the false Copilot sentence of `docs/agents-and-models.md`; no run of the tests on the previous code.
Wording: none.

## What was judged
At 268ed75. `gh pr view 727 --repo gsemet/chantier --json body,headRefOid,title,state,isDraft,baseRefName`: head 268ed758d16f8babc515c4c53d1cef5b6f0bde38, base main, OPEN, draft, the body reads as `work/pr-body.md`. Rendered: `gh api repos/gsemet/chantier/pulls/727 -H "Accept: application/vnd.github.full+json" --jq .body_html`. Changes since the last check: `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`. `git rev-parse HEAD origin/<branch>`: both 268ed758.

## F1
F1: PASS at 268ed75. `body_html`, Human decisions: `A "Newest <code class="notranslate">&lt;family&gt;</code>" choice is used at once ...`; the word is no longer swallowed.

## F2
F2: PASS at 268ed75. Posted, Known gaps: "an older chantier refuses it on Claude Code and takes it for a model's name on T3 Code and Copilot". Carried from 268ed75 (same head, base unchanged): `verifier/desc_older.py`, base 938b345 CLI with `coder.model: newest-opus`: claude `model "newest-opus" is unknown on Claude Code`, exit 2; copilot and t3code `coder: newest-opus (surface project)`, exit 0.
The added line on the docs is true: `docs/agents-and-models.md:193-195` at the head says "refuses `newest-` on Claude Code and Copilot".

## F3
F3: PASS at 268ed75. The box is unchecked and says `**UNVERIFIED:**` (`body_html`: "Incomplete task"), and Known gaps lists "no run of the new or changed tests on the previous code is recorded".

## F4
F4: PASS at 268ed75. Autonomous decisions: "On Claude Code the page offers families only, with no exact version to pin, since Claude Code picks the version of a family." Matches D13 and section 3 of the specification; delivered (`verify.md`, C19).

## The rest of the changed text
- "the same notice to the sessions watching the project": `verify.md`, the `events` poll and `watch` lines of C16, PASS at 268ed75.
- "the `newest@1` lines left in a journal are then of an unknown type and wake no one": `verifier/desc_revert.py` (the base 938b345 journal module reads one such line) at 268ed75: `published: False`, `status: unknown audience: []`, `waking: False for project: False`, exit 0.
- "Waiting" rows, amber badge, "Default here": `verify.md`, C13, carried from 5e3d40b.
- "An exact version can be pinned": D4 and `02-answers.md`, the owner's words; its limit on Claude Code is in Autonomous decisions.
- "carried from `e00cc97`: the same patches restacked onto main": `git range-diff f9f9156..e00cc97 938b345..268ed75`: three commits `=`.
- "carried from `5e3d40b`: the page is unchanged": `verify.md`, "How it was checked": no i18n, CSS or markup file since.
- "after CR-675, CR-676 and CR-680, all on main": `gh pr list --repo gsemet/chantier --state merged`: 722 (CR-675), 724 (CR-675, CR-676), 729 (CR-680).
- CI: `gh pr checks 727`: 6 pass at 268ed75.

## Carried
Images: carried from 268ed75: the same eight asset ids in the same places; each was fetched, compared with its evidence capture and passed the look then. Title, sections, fold, deliverables, gates, Verified and Review boxes: carried from 268ed75: their text is unchanged but as above.
