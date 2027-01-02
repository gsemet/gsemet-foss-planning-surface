# CR-759 description pass

Result: VERIFIED
Head: 87f2d336fae1c62d58f474076915d7d42e5f4798
Checked: title and body of PR 927 as posted (equal to work/pr-body.md but for a final newline).
open: none

## The posted text

- Same head everywhere: `gh pr view 927` head 87f2d336f..., worktree `rev-parse HEAD` the same, `git status --short` empty, main on GitHub still e1b587186 (the base of `verify.md`). No proof is stale.
- Renders: `bodyHTML` from the forge has the six headings, the table, the two lists and six task boxes. No image, no fold: no image look to do. No username or home folder in the text.
- Against the diff: `CHANGELOG.md`, `package-lock.json`, `package.json`, nothing else; the body names all three. The title is the commit's subject.
- No internal reference, no `STALE`, no `issue:` line, no uncaptured before/after pair. No "Autonomous decisions" owed: the versions are those of the request.

## Stated facts and their proof (all at 87f2d33)

- Summary, "one patch release behind": `gh pr view 917` (closed dependency update) asks vega 6.4.6 and vega-interpreter 2.3.6; the diff of `package.json` goes from 6.4.5 and 2.3.5.
- Table: `node verifier/lockdiff.mjs <worktree>` rerun: `vega-lite 6.5.0`, `added [] removed []`, 29 packages moved, each by one patch, so 27 besides the two pins; no nested Vega path, 32 entries with 32 distinct names.
- Lock command: `node verifier/lockcmd.mjs <worktree> scratch` (copies of the base `package.json` and lock, new pins). With `--before=2026-12-30`: `paths whose version differs from the head lock: 0`.
- "Vega 6.5.0 came out on 2026-12-31": `npm view vega time`: 6.5.0 at 2026-12-31T01:35:46Z.
- "plain `npm install` ... many copies of `vega-util`": same script, no date: 29 copies of `vega-util`, 9 of `vega-scale`, 5 of `vega-scenegraph`, 40 nested Vega paths (`verifier/lockcmd.txt`).
- "draws no chart": that plain lock installed in scratch, the product's drawing path bundled against it, 8 charts (`verifier/draw-plain-each.txt`). Six reject with `Invalid function parameter value`; the pie and faceted charts return SVG whose marks have no area (pie slices `M0,-150L0,0Z`, facet groups of width 0).
- Impacts, SVG roles and "no visual change": `verify.md`, section on the SVG (`verifier/draw.txt`), and the visual jobs.
- Blast radius: grade 2 kept with its reason; the diff is a revertible three-file change.
- Tests, 79 pass: `verify.md` C5. Requirements and changelog boxes: the diff.
- Local gates: `work/just-check.log` (1 failed, 1084 passed in release-tests; every other step passed), `work/release-tests-rerun.log` (1085 passed), `just audit` in `verify.md` C7.
- Review box: `chantier log CR-759`: "r1 inspector approved at e1b5871", "r1 approved at e1b5871, committed as 87f2d33".
- CI box: `gh pr checks 927`: no failed or pending check. `gh run view 53128544811`: `workflow_dispatch`, `headSha 87f2d336f...`, `completed success`; integration (1 to 3), acceptance (all groups), perf and stress (1, 2) success.

## C9, left UNVERIFIED by the first pass

C9: met at 87f2d33, by run 53128544811 above. No claim of `verify.md` stays open.

No wording fault.
