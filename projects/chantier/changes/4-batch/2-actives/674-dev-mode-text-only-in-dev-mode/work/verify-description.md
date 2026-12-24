# CR-674 description pass

Result: VERIFIED
Head: c034d631b551bf403a11d47415406e31061f6fe0
open: none
Judged: title and body of https://github.com/gsemet/chantier/pull/723 as posted. Wording: none.

All claims below are judged at c034d631b551bf403a11d47415406e31061f6fe0.

## Posted text

`gh pr view 723 --json headRefOid,title`: c034d631..., "feat(help): print the checkout sync instructions in dev mode only". `gh pr view 723 --json body --jq .body | diff --strip-trailing-cr -B - work/pr-body.md`: SAME. The head has not moved past any proof.

## Renders: PASS

`gh api repos/gsemet/chantier/pulls/723` (`application/vnd.github.html+json`, `body_html`): headings, the three-column table, the closed `details` fold with its sections, six checked boxes, Internal references last and outside the fold. No image. No empty section.

## Matches the diff: PASS

`git diff origin/main...HEAD` (one commit, seven files): `commands/help.py`, `topics.json`, `CONSTITUTION.md`, `CONTRIBUTING.md`, `declare/help.py`, two test files. Changes, Impacts, the table and Blast radius claim what the diff does; nothing delivered is left out.

## Facts and boxes: PASS

- Table and behaviour: `verify.md` E1 (cells by mode), E2 (lookup once, only for a dev reading). "Cannot be found or read": E1 cells 5a-5f; `launch.is_chantier_project` reads an unreadable manifest as not chantier.
- Bytes 7,259 and 3,298: `verify.md` E5, `evidence/verifier-runs.md` (CRLF, Windows).
- New tests fail on the previous code, before at c1505b8: `evidence/verifier-tests.md`, 10 failed, 43 passed on the base, 53 passed at the head. Every new test function fails there; the dev-mode case passes, its output being unchanged.
- Local gates "None": the brief's gates block shows the long gate unchecked at this head, and `log CR-674` has no `before first push` note.
- Review approved: `log CR-674`, "move 3236186..c034d63 (conflict) inspector approved at c034d631...".
- Verified: `log CR-674`, `verdict result=VERIFIED head=c034d631...`; `verify.md`.
- CI green: `gh pr checks 723`: check (ubuntu, windows 1/2, 2/2), eval-dry-run (ubuntu, windows), scenario (ubuntu): all pass.

## Gaps, decisions, ticket, images: PASS

- No `UNVERIFIED` or `STALE` claim, no `before-after.md`, no accepted failed claim. The local Windows long gate is owed by the stack's top, not by this PR (`verify.md`).
- Autonomous decisions match D1 to D4 (`02-answers.md`, taken by the Chief of Staff) and the Coder's note on an unreadable project. No Human decisions: the answers are not the owner's. The "own CR" answer is planning, not a choice in the change.
- No `issue:` line, so no ticket verb.
- No screenshot owed: the change is plain command text (`screenshots.guidelines.md`, "When a PR carries screenshots").
