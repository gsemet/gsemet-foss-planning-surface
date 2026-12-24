# CR-672 PR description check

Result: VERIFIED.
Head: b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e
open: none
Scope: the description of PR 714 as posted on the forge, and its title. The claims on the code are in `verify.md`.

Every item below is judged at b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e (`gh pr view 714 --json headRefOid`; same as the worktree's HEAD, tree clean).

## Rendering
`gh api repos/gsemet/chantier/pulls/714 -H "Accept: application/vnd.github.full+json" --jq .body_html` (saved in `scratch/posted/body.html`): headings, three tables, the "Details" fold, six checked boxes and six images render. The six images download as PNG files. No empty section.

## Images
The six posted images are byte-identical (SHA-256) to the files in `verifier/evidence/`, each under the right name: `before-laptop` = `before-continuous-laptop` (= `before-final-laptop`), `before-375` = `before-continuous-375` (= `before-final-375`), and the four "after" files.
Look, each of the six opened: fictional demo only; no username, home folder or local path. The chip reads "Stack", "Continuous stack" and "Final stack" (all "· Foreman") as each caption says.

## Against the diff
`git diff 312e962 b7ccf2b` (tests left out of the listing; `gh pr view --json files` lists the two added test files).
- The `delivery` key, the chip and tooltip words, both translation files, `DESIGN.md`, `docs/chantier-web.md` and the two tests are all in the description. No delivered change is missing, none claimed is absent.
- The four tooltip sentences in the description are the strings in `en-batch.js` and `fr-batch.js`.
- The title matches the commit and the diff.

## Facts and their proof
- Labels table, closed record, no-delivery case, switch unchanged: `verify.md` claims 3, 7, 8 and its note for the owner.
- Six new tests fail on `312e962`; 11 passed at `b7ccf2b`: `verify.md` claim 1.
- Before/after and the 375 px limit: `verify.md` claim 6, `verifier/evidence/before-after.md` (four pairs captured, none reported missing).
- Next refresh: `verify.md` claim 9 (read, not run live).
- Translation files at the line limit: `wc -l` gives `en.js` 299, `fr.js` 300.
- Review box: `chantier log CR-672`: "r1 inspector approved at 312e962", "r1 approved at 312e962, committed as b7ccf2b"; `inspector-r1.json` has no open point.
- Verified box: the log's `verdict result=VERIFIED head=b7ccf2b...`.
- CI box: `gh pr checks 714`: ubuntu `check`, `eval-dry-run` and `scenario` pass, windows `check` 1/2 and 2/2 and `eval-dry-run` pass, macOS `check` 1/2 and 2/2 pending.

## Gaps, decisions, ticket
No `**UNVERIFIED:**` claim and no accepted failure. D1 and the proposed tooltip sentences match `02-answers.md` and the specification; the quoted owner's words match. No `issue:` line in the CR folder. No `STALE` mark.
