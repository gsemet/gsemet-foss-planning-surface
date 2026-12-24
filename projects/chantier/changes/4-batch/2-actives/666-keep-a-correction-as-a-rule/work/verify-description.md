# CR-666 description pass: NOT VERIFIED
Head: 64ca6863d28868edefae37401681c9cdd01bf0c6
Failed: "Autonomous decisions, first sentence": it says the change was not discussed with the owner beforehand; the record says it was proposed to the owner, who ordered it.
Wording: 2, below. Everything else in the posted description passes.
open: the failed claim above (a description edit only; no code change asked)

Judged: the text of PR https://github.com/gsemet/chantier/pull/705 as posted, at 64ca686. `<cr>` is the CR's folder.

## The owner's involvement: FAIL
Judged at 64ca686.

Posted, under "Autonomous decisions":

> The change was not discussed with the owner beforehand; these readings were taken by default, please check them.

`cat <cr>/intake/request.md`:

    User's order, 2026-12-23: "ok pour 1, 2, 3 en CR P1" (this is 2 of 3). Not grilled, not specified.
    ## Wanted, as proposed to the user
    - The question comes only after a real correction that would hold next time; never for a typo, a wrong name or a single value.
    - One question per correction, in the user's words. A yes writes one line; a no is not asked again.
    - Asked outright to keep something, the agent keeps it and says where in one line.
    - One or two sentences in the cards, no new command.

`<cr>/02-answers.md` and the specification say "Not grilled" and that the owner asked for defaults on the open points. Neither says the change was not discussed. So the sentence has no proof, and the request contradicts it.

Replace the sentence with:

> The owner approved the change as proposed; its open points were not discussed, and these readings were taken by default, please check them.

And add under "Human decisions":

> - The owner approved the proposal: ask only after a correction that would hold next time, once per correction; keep it without asking when asked outright; no new command.

## Wording
- Wording: Blast radius: "It touches no code, and" -> "It touches no CLI code, and" (the diff adds one test file and edits two)
- Wording: Test plan: "pass with the changes at `cbaea57`" -> "pass with the changes at `64ca686` (carried from `cbaea57`: neither the test nor the cards changed since)"

## Posted text, head and rendering: PASS
Judged at 64ca686.

`gh pr view 705 --json headRefOid,body`: head 64ca6863d28868edefae37401681c9cdd01bf0c6; the body differs from `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` by a trailing blank line of the command's output only.

`gh api repos/gsemet/chantier/pulls/705 -H "Accept: application/vnd.github.html+json" --jq .body_html`: the headings, the table, the lists, the six boxes and the Details fold render; no image; no empty or "None" section; "Internal references" is last, outside the fold. No `STALE` mark. No `issue:` line in `01-intent.md`, so no ticket is owed.

## Against the diff: PASS
Judged at 64ca686.

`git diff 19ec4d0d..64ca6863`: `docs/use-cases.md` (two sentences), `chief-of-staff.md`, `griller-skill.md` (one paragraph each, the Griller's above `## Start`), `topics/retro.md`, `roles.yaml` (`file` added to the Chief of Staff's commands), `test_brief_bytes.py` (two figures raised), `test_help_topics.py` (`REFERENCES_TOTAL` raised), `test_cards_correction_rule.py` (new). Each is in "Changes"; the six table rows match the two paragraphs; no path under `cli/src/`.

## Stated facts, boxes and gaps: PASS (but the failed claim)
Judged at 64ca686.

- "A few hundred bytes longer": `verify.md`, "Size caps" (12,038 to 12,585 and 8,404 to 9,052).
- Tests fail on the previous code, and the Evidence box: `verify.md`, "Evidence 1" (15 passed; 14 failed, 1 passed with the three cards at the base), carried from cbaea57.
- "Local gates": "None: the PR's CI is the pre-push gate", the template's text for this project's rule.
- "Review: approved at `64ca686`": `chantier log CR-666`, "r2 approved at cbaea57, committed as 64ca686".
- "Verified at `64ca686`": the same log, `verdict result=VERIFIED head=64ca6863...`, and `verify.md`.
- "CI green at `64ca686`": `gh pr view 705 --json statusCheckRollup`: the 8 checks COMPLETED, SUCCESS (five `just check`, `just scenario (ubuntu-latest)`, two `just eval-dry-run`). This also closes `verify.md`'s open claim "CI and long gate": the project's long gate is that `just scenario` job. No local Windows run was made at this head; the project's rules ask it of the top of the stack only.
- "UNVERIFIED" on a live session asking at the right moment: listed in "Known gaps".
- "Autonomous decisions" bullets match `02-answers.md` (D1, Q1 to Q4) and the specification, part 2; "Human decisions" matches `02-answers.md`.
