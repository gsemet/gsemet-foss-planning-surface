# CR-708 description pass 2, short (PR 850, posted text)

Result: VERIFIED
Head: 5d1c302a773151fa5e1eb1217511cc417ce9c7ec
open: none (one optional Wording line below)

`W` is the worktree, `CR` the CR folder. Judged: the body on GitHub (updated 2026-12-28T04:39:43Z), saved as `CR/work/scratch/posted-body.2.md`; it equals `CR/work/pr-body.md` but for one trailing newline. `gh pr view 850`: head 5d1c302a, as `git rev-parse HEAD`.
Scope: D1 to D5 of pass 1 and its Wording lines, against `diff posted-body.md posted-body.2.md`. The unchanged text is carried from 5d1c302: same head, held by pass 1.

## Failed items of pass 1

D1 HOLDS (5d1c302). `gh api .../pulls/850` with `full+json`, `.body_html` (`CR/work/scratch/posted-body.2.html`): row 002 S7 reads `"a lone raw &lt;img&gt; block is a mapped block with a source line"`; `grep -c '<img'` = 0, one `<details>`, no math block. A search of the markdown for `<...>` outside code spans and fences finds only `<br>`, `<details>` and `<summary>`.

D2 HOLDS (5d1c302). The box reads "CI green at `5d1c302`". `gh pr checks 850`: 18 pass, 10 skipping, no other state. `gh api .../actions/runs/52219489670`: 5d1c302a, success; run 52219585823: 5d1c302a, success, attempt 2.

D3 HOLDS (5d1c302). `python -I CR/work/verifier/table.py W CR/work/scratch/posted-body.2.md`: 93 rows; 002 S3 and 012 S3 are no longer flagged (title and marker found in the named file). The one `ABSENT` is 002 S7, the script not decoding `&lt;img&gt;`: `git grep` finds the title with `<img>` at `test/core/render/mystFeatures.test.ts:1444`. The 11 other flagged rows are built or quoted titles, marked, unchanged.

D4 HOLDS (5d1c302). Changes and Autonomous decisions say eight tests in four new files. `git show HEAD:test/page/<f>.test.ts | grep -cE '^\s*(test|it)\('`: 2 in each of the four; none exists at 1b846272; `package.json` `test:breakout` names all four.

D5 HOLDS (5d1c302). `CR/02-answers.md`: Q1 (the owner) is now under Human decisions; Q3 and Q4 (Griller) under Autonomous decisions. Each matches the recorded answer and the diff of `SwRS-MDOKFSTUDIO-PREVIEW-008.md` (title, description, statement).

## Wording lines of pass 1

All 12 are applied (the same `diff`). The new facts they bring:
- "27 new of each": `CR/work/verify.md` C3 (27 preview walks) and C6 (27 acceptances).
- Three theme requirements and the link criterion (5d1c302): `git diff 1b846272 HEAD`: verification notes of PREVIEW-026, 027, 028; one criterion in PREVIEW-053.
- Documentation (5d1c302): `git diff --stat`: `CONTRIBUTING.md`, `docs/how-we-test.md`, `ci.guidelines.md`, `project.guidelines.md`.
- Plain click in edit mode (5d1c302): `linkNavigation.ts` stops the click at the document and prevents its default; `CHANGELOG.md:37` says the same.
- "seven of these breaks": `CR/work/verifier/breaks.mjs` applies the same text as the table rows 003 S1, 005 S2, 007 S2, 011 S1, 015 S1, 017 S2, 018 S1; all failed (`verify.md` C4). "Run on Windows": `CR/evidence/c4-walk-breaks.md`.

## Wording

Optional, not part of the verdict: the bullet follows the reduced-motion one, and "the same correction" is only explained in the next section.

Wording: Autonomous decisions: "The related requirement on failed renders gets the same correction, title included." -> "The preview requirement on failed renders is corrected like the use case text, title included."

## Look

The PR carries no image (`body_html` holds no `<img`). None captured.

## Background tasks

None started.
