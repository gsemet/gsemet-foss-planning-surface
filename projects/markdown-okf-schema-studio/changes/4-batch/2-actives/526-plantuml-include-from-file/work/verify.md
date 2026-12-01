Head: 1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39

# CR-526 verification, third pass (the PR description only, same head)

- Base: `860e9424f0c164ab30822a7a6b07d94af8b8b5b9`. PR #560. Previous judgments: `work/verify-1.md`, `work/verify-2.md`.
- `<wt>`: the CR worktree; `<V>`: `work/verifier/` of the CR folder; `<ws>`: the harness's made-up workspace.
- Head and base have not moved: the code claims (13 to 20) are carried, not run again. The posted description is judged.
- Result: the two failures of the second pass (a false sentence in Known gaps, proofs naming no SHA) are fixed. The posted description holds.

## 1. Head and PR: PASS (1ea4cd7, judged now)

`git rev-parse HEAD; git status --short --branch; gh pr view 560 --json headRefOid,baseRefOid,isDraft,state,mergeStateStatus,updatedAt; git ls-remote origin refs/heads/main <branch ref>`

```
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39
## chantier/batch-11/cr-526-fix-include-in-a-plantuml-diagram-read-f      (no changed file)
{"baseRefOid":"860e9424f0c164ab30822a7a6b07d94af8b8b5b9","headRefOid":"1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39","isDraft":true,"state":"OPEN","mergeStateStatus":"CLEAN","updatedAt":"2026-12-01T18:33:19Z"}
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39  refs/heads/chantier/batch-11/cr-526-fix-include-in-a-plantuml-diagram-read-f
860e9424f0c164ab30822a7a6b07d94af8b8b5b9  refs/heads/main
```

## 2. What changed in the description: (1ea4cd7, judged now)

`gh pr view 560 --json body -q .body | diff --strip-trailing-cr - work/pr-body.md` -> only the CLI's trailing blank line: posted = `work/pr-body.md`.

`diff work/pr-body.verified-2.md work/pr-body.md` -> the headers of both Impacts tables (`Before (860e942)`, `After (1ea4cd7)`), the Impacts intro ("before at 860e942 and after at 1ea4cd7"), the Test plan items "New or changed tests", "Requirements" and "Changelog" (SHA added), Known gaps bullet 2 (rewritten), one trailing blank line removed. Nothing else.

## 3. Form: PASS (1ea4cd7, judged now)

`node <V>/pr-render.cjs <wt> <V>/pr560-body-3.json <V>/pr560-mermaid-3.png` (`<V>/pr-description-3.log`, first line the head, `EXIT=0`), and counts in `body_html` (`gh api .../pulls/560`, `application/vnd.github.full+json`):

```
mermaid blocks: 1 images in the body: 4 STALE marks: 0
sections: Summary | Deliverables | Changes | Impacts | Blast radius | Test plan | Autonomous decisions | Known gaps | Internal references
block 1: drawn, five messages in order            (picture opened)
<h2 9   <table 2   <tr 8   <img 4   type="checkbox" 6   <details 0
th: Engine and trust, Before (860e942), After (1ea4cd7), Case, Before (860e942), After (1ea4cd7)
```

No fold: `.github/PULL_REQUEST_TEMPLATE.md` ranks above the chantier template and has the same flat sections.

On the posted body: `grep -ciw "$USERNAME"` -> 0 (the home folder has the same name); closing keyword before `#<n>` -> 0; `STALE|UNVERIFIED` -> 0; CR, batch and role names: one line, `110:- CR-526 include-fix` under Internal references. "Part of #557" with no closing keyword is what the specification asks (lines 224-228).

## 4. Images: PASS (1ea4cd7, before at 860e942, judged now)

`curl -sL -w '%{stderr}%{http_code} %{content_type}\n' <asset URL> | sha256sum` against `sha256sum <V>/evidence/*.png`; the four local files, identical bytes, opened.

| Asset | HTTP | SHA-256 (start), downloaded = local | Local file | What it shows |
| --- | --- | --- | --- | --- |
| 7cf15e13 | 200 image/png | 7a5f98a852483e73 | before-uml-file.png | "participants.puml could not be read" |
| cef23c88 | 200 image/png | 4fd8e534f535865f | after-uml-file.png | Writer and Reviewer diagram |
| 49ae0642 | 200 image/png | 7e30a0ce18be8397 | before-included-doc.png | "roles.puml could not be read" |
| 73f58c5f | 200 image/png | 1b37f9b98070037f | after-included-doc.png | Author and Editor diagram |

Each sits in the cell and has the alt text of its picture. No picture shows a path, the account name or the home folder.

## 5. SHAs of the proofs: PASS (1ea4cd7, judged now)

`grep -noE '860e942...|1ea4cd7...|ced2f57...'` on the posted body: lines 47, 55, 57 (both Impacts tables and the intro: 860e942 and 1ea4cd7), 72-73 (new tests), 75 (requirements), 76 (changelog), 77-78 (local gates), 80 (review), 81 (CI). Every Test plan item and both picture captions (intro and column headers) name their SHA. `<V>/evidence/before-after.md`: "Before: base 860e942... After: head 1ea4cd7...".

## 6. Test plan "New or changed tests": PASS (1ea4cd7 tests on 860e942)

carried from 1ea4cd7: head and base unchanged. `<V>/ac2-base-with-head-tests.log`: first line `860e9424...`, `compile EXIT=2`, `tests 43`, `pass 35`, `fail 8`. The text now says which side is which, as run.

## 7. Test plan "Requirements" at 1ea4cd7: PASS

carried from 1ea4cd7: head unchanged. `<V>/head-requirements.log`, first line `1ea4cd7b...`; the commands of the `just requirements-update` recipe (justfile lines 194-196):

```
okfreq update-coverage requirements        0 files updated
okfreq lint requirements --prose ...       0 indexes updated, 0 requirement OKF projections updated; update EXIT=0
--- git status --porcelain after update:   (empty)
```

DIAG-053, DIAG-068 and the markers: claim 19.

## 8. Test plan "Changelog" at 1ea4cd7: PASS (judged now)

`git diff 860e9424..HEAD -- CHANGELOG.md`: one added bullet under `## Unreleased`, "A PlantUML diagram read from a `.puml` file, or written in a document pulled in by `{include}`, draws its `!include` files with the built-in engine ... (CR-526 include-fix, PR #560, issue #557)".

## 9. Known gaps bullet 2, first sentence: PASS (1ea4cd7)

"a diagram from a `{uml}` file or an included document that only the old text holds, once the comparison shows it, has its top-level includes refused, as before this change, when no render ... named its file (for example when the preview is opened after the removal)."

carried from 1ea4cd7: head unchanged; the runs are those of the earlier passes, logs read again, picture opened again.

```
<V>/run-head-sbs.log        {uml}: preview opened after the removal -> participants.puml refused; open before -> served
<V>/run-base-sbs.log        {uml}: refused in both
<V>/run-head-sbs-nested.log first line 1ea4cd7; note, list, quote: opened after -> "roles.puml could not be read", ok:false from <ws>/docs/chapters/review.md; open before -> ok:true, drawn
<V>/sbs-nested-note.png     the "Last commit" side shows the included diagram with that message
```

"as before this change", also for the included document: `git show 860e9424:src/session/features/plantUml.ts` line 138 `if (message.from !== null && !preview.plantUml.issuedIds.has(message.from))` refuses; `git grep -n issuedIds 860e9424 -- src`: filled only at line 151, from an include answer (no render fills it). The nested case was not run on the base.

## 10. Known gaps bullet 2, second sentence: PASS (1ea4cd7, judged now)

"A removed top-level `{include}` shows no diagram in the comparison; one removed with its note, list or quote does."

- Second half: claim 9, `cards: [{"kind":"removed","diagramsOfLastCommit":1,"visible":true}]` for note, list and quote.
- First half, runs of the second pass: `run-head-sbs.log` and `run-head-sbs-nested.log` ("nested top", both orders) `cards: []`.
- First half, more contents of the included document, run now: `python -I <V>/sbs-top.py` (writes `harness-top.cjs`, removed after the run), then `fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs <V>/harness-top.cjs <wt> <empty folder> tops` (`<V>/run-head-sbs-top.log`, first line the head, `EXIT=0`):

```
[ok ] uml-file, in-note, in-list, in-quote, in-dropdown :: cards []
[ok ] with-paragraph :: [{"kind":"removed","diagrams":0,"text":"An old sentence that goes too."}]
[ok ] replaced       :: [{"kind":"added","diagrams":0,"text":"A new sentence takes the place of the chapter."}]
[NOT] in-tabs        :: cards []
checks=8 not-ok=1
```

The one NOT is `in-tabs`: its control counted no second diagram before the removal, so it proves nothing either way and is not counted (it also showed no card).
Cause, read at the head: `mystRenderer.ts` `setIncludedSourceLine` flags every node of an included tree; `src/page/modules/sideBySide.ts` line 10 excludes anything under that flag; `git diff --stat 860e9424..HEAD -- src/page` is empty.

## 11. Test plan "CI green" and "Local gates": PASS (1ea4cd7, judged now)

`gh pr checks 560` at 2026-12-01T18:41:06Z:

```
pass (7): checks report static static-windows viewer-graph visual visual-2
skipping (10): acceptance gallery integration pages perf-547 release release-check stress tag-release toc-loop
```

`work/gates/prepush-preflight.log`: first line `ced2f570...`; `tests 56 pass 56`; `tests 5589 pass 5581 fail 0 skipped 8`; `tests 116 pass 116`; `ci-static: passed`. `git diff --stat ced2f570 1ea4cd7b`: `CHANGELOG.md | 2 +-` only. `release_notes.py --check` (the `release-notes-check` recipe) at 1ea4cd7: `release-notes EXIT=0` in `<V>/head-requirements.log`. `handoff`: no long gate is named in chantier.yaml.

## 12. The unchanged text: PASS (1ea4cd7)

carried from 1ea4cd7: same head, and the diff of claim 2 touches none of it. Summary, Deliverables (`verify-2.md` claim 12: `git grep -c plantUmlBases 860e9424 -- src` -> none), Changes, the Impacts table's rows, Blast radius, Review, Autonomous decisions (`verify-1.md` claim 10), Known gaps bullets 1 (`bound`: base 6 of 1030 refused, 7 and 1030 served) and 3 (`verify-2.md` claim 16: no JAR or `setup-java` in `ci.yml` or the justfile; the real editor jobs run on pushes to `main`), Internal references. Known gaps has a bullet for each gap found; it holds no "None".

# Code claims, carried

All carried from 1ea4cd7: head, base and patch unchanged. Commands in full in `verify-2.md` claims 2 to 9.

## 13. AC1, refused on the base and drawn at the head, both cases: PASS (1ea4cd7, before at 860e942)

`<V>/harness.cjs ... ac1-uml ac1-included`: `run-base-ac1.log` both `state=error ... could not be read`, `checks=6 not-ok=6`; `run-head-ac1.log` both `state=rendered`, `checks=6 not-ok=0`.

## 14. Real flow, host and default matrix, patch and bound: PASS (1ea4cd7)

`... patch gate matrix` and `patch bound sbs`: `run-head-flow.log` invented, raw-HTML, outside-workspace and dropped `from` refused, trusted and Restricted Mode limits as specified (`checks=27 not-ok=1`, the faulty first scenario, rerun); `run-head-patch-bound-sbs.log` `checks=9 not-ok=0`. `git diff 860e9424..HEAD --stat` lists no `plantUmlRenderer.ts`.

## 15. AC2, the new tests guard the fix: PASS (1ea4cd7)

`ac2-base-with-head-tests.log` 8 of 43 fail; `ac2-head-src-in-base-tree.log` 43 of 43 pass; `ac2-mutations.log` M1 to M9 each CAUGHT.

## 16. AC3, invented `from` refused, switch clears, dropped base refused until re-render: PASS (1ea4cd7)

The tests pass in `head-just-check.log` (lines 2054-2055, 5267-5270), and claim 14.

## 17. AC4, read rules unchanged: PASS (1ea4cd7)

`git diff 860e9424..HEAD -- src/core/render/plantUmlIncludes.ts src/core/security/ | wc -c` -> 0; the DIAG-054 to DIAG-061 test files unchanged.

## 18. AC5, no assertion removed or weakened: PASS (1ea4cd7)

`git diff 860e9424..HEAD -- test/ | grep -E "^-[^-]"`: seven removed lines, none an assertion.

## 19. AC6 requirements and AC7 docs: PASS (1ea4cd7)

`head-requirements.log`: `1231 requirements, 0 errors, 26 warnings`, `lint EXIT=0`; `git diff 860e9424 -- requirements/tiers/strs/ | wc -c` -> 0; DIAG-053, DIAG-068, the log entry, `docs/user/plantuml.md` and the changelog read as specified.

## 20. AC8 gates: PASS (1ea4cd7)

`head-just-check.log` 0 fail, `EXIT=0`; the other `ci-static` steps `EXIT=0` (`head-ci-static-rest.log`); CI: claim 11.

## Notes, not failing

- Claim 9's condition is the usual one, not the only one: the host also accepts an id it gave in an earlier include answer (`git grep -n issuedIds HEAD -- src/session`: `plantUml.ts:165` remembers `answer.id`). A removed diagram whose own file another diagram had `!include`d would be served though no render named it. Read from the code, not run; it narrows the gap and hides none.
- The pictures are `user-attachments` uploads from a harness; the project's `pull-request.guidelines.md` ("Screenshots in the PR") asks for e2e or visual captures on an `-assets` branch. Already reported as a rule conflict; the project guideline ranks higher.
- In the comparison runs, a card's diagram is drawn only after the page draws diagrams again (a theme switch); `src/page` is unchanged here.
- Removed after use, created by this pass: `<V>/harness-top.cjs`, `work/scratch/nv3top` (harness pages hold local paths).

## Not run

- No VS Code window and no JAR; the real editor jobs are skipped on the PR.
- `just preflight` as one command was not run at the head (claims 11, 20).

VERIFIED
