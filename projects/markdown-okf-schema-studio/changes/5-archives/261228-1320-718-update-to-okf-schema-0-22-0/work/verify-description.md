# CR-718 description pass 2: VERIFIED

Head: 4063424a662903a9947dccab51dbe10d46ef791c

open: none
Judged: the failed item D1 and the applied Wording line of pass 1, the only changes since the copy of that check.
Posted body of PR 856 read from the forge; same as `work/pr-body.md` but for a trailing newline.

## Claims

All judged at 4063424a662903a9947dccab51dbe10d46ef791c (`gh pr view 856 --json headRefOid`, unchanged).

D1: proven. The decision taken without the user is now listed.

- `gh pr view 856 --json body`: an "Autonomous decisions" section says the repository's copies of the okfreq requirements guideline and agent skills are not refreshed here, left to a separate change after the release.
- Matches `02-answers.md` item 2 (the only decision there not taken by the owner) and `03-change-spec.md` section 6, question 1 (lines 77 to 81): older than 0.21.0, writing rules to compare, a local section to keep.
- `gh api .../pulls/856` (`body_html`): the heading and its bullet render; no chantier role named as the doer.

D2: carried from 4063424: renders; the new section and the changed line checked in this pass's `body_html`.
D3: carried from 4063424: same head, so same diff; `git diff --no-index` of the pass 1 copy against `work/pr-body.md` shows only the two changes judged here.
D4: carried from 4063424: stated facts and checked boxes unchanged. The one changed fact, "35 to 71 s against 20 to 42 s, three noisy runs each", matches `work/scratch/verifier-timing.log` (0.22.0: 71.0, 63.7, 34.6 s; 0.21.0: 41.9, 25.3, 19.6 s).
D5: carried from 4063424: no other gap or ticket; no image.

## Wording

None left: the pass 1 line is applied as written.
