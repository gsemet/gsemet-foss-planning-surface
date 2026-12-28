# Verify CR-710, description pass: NOT VERIFIED
Head: 31a7bcad9e40ba7fb5b510ca72411588bcc0c6d2

One posted statement is false. The three items failed last time are fixed and the 12 Wording lines are applied.
Failed (1):
- "Description: known gaps": the card-with-alert gap is listed under "As on the base branch"; the base does something else.

UNVERIFIED: none.

## Failed claim

### Description: known gaps
Judged at 31a7bca, body as posted (`gh pr view 848`, equal to `work/pr-body.md` but for line endings).
As posted: "As on the base branch: ...; context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block; ..."

`node --import ./scripts/register-myst-patches.mjs <work>/scratch/verifier-ci/probe6.js <worktree> head|base`, case `tags-around-card`
(`<task>`, `:::{card} Title`, `> [!NOTE]`, `> ZZINSIDE`, `:::`, blank line, `</task>`), run at 31a7bca, both exit 0:
```
head: text "<task>\n\n{card} Title\n\n````{note}\n:class: simple\nZZINSIDE\n````\n:::\n\nLater heading..."  unresolved 1, alert text present
base: text ":::\n\n\n</task>\n\nLater heading..."                                                      unresolved 0, alert text absent
```
The base shows no card, no unresolved directive and no alert source. The head's half of the sentence holds.
My last report gave this sentence as a replacement inside that bullet, while noting it is not as on the base: the placement is the fault.

Fix, two edits:
1. In the "As on the base branch" bullet, remove "context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block; ".
2. Add a bullet of its own: "- Context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block; the base branch showed neither the card nor the alert there."

## Claims that hold, at 31a7bca

Impacts: two before/after pairs. `curl` of the four raw URLs at 61a55b4: 200, image/png; `sha256sum` of each equals its file in `work/verifier/evidence/`. `gh api .../commits/61a55b4...`: those four files only; it is the head of the branch `...-assets`. Base 1b84627 and after c85abb2 match `before-after.md`; `git diff c85abb2 31a7bca` holds no `src/` change.

Acceptances sentence: as posted, the replacement. `grep` of `myst.acceptance.ts`: clicks (lines 257, 273, 306), `press` Enter and undo (281, 289).

Known gaps, the 512-line gap: added. Same output on head and base (`probe3-{head,base}.log`) for: upper-case tags, alert in `<div>` and `<details>`, tags inside a directive container, cards and grids in an included document.

Test plan: review record in `chantier log CR-710` ("r4 inspector approved at c85abb2", "committed as 31a7bca"). `just check` at c85abb2: `work/gates/check-before-push.log` ("check: passed"). `test:walks` 46 pass, 0 fail: `work/conflict-resolver/conflicts.md` line 4.

The 12 Wording lines: all in the posted text.

Rendering: `body_html` has 9 headings, 3 folds, 7 tables, 4 images with their alt texts and the diagram. No local path and no `STALE` mark in the body. PR draft, head 31a7bca.

## The look
The four posted images, each opened: grid card base (title above header), grid card after (header above title), alert base (heading and last paragraph only), alert after (context panel, note, following text, next section). Each matches its caption. No username, home folder or path in any.
