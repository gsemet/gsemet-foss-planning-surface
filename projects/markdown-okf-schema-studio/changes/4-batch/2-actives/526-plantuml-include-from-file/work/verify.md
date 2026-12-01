Head: 1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39

# CR-526 verification, second pass (same head)

- Base: `860e9424f0c164ab30822a7a6b07d94af8b8b5b9`. PR #560. Previous judgment: `work/verify-1.md`.
- `<wt>`: the CR worktree; `<V>`: `work/verifier/` of the CR folder; `<ws>`: the harness's made-up workspace.
- The head and the base have not moved: the code claims 2 to 9 are carried; the posted description is judged again.
- Result: the code does what AC1 to AC8 ask. The two sentences failed before are replaced. The description still fails on two points: one false sentence (claim 15) and proofs that name no SHA (claim 17).

## 1. Head and PR: PASS (1ea4cd7, judged now)

`git rev-parse HEAD; git status --porcelain | wc -l; git ls-remote origin <branch> refs/heads/main; gh pr view 560 --json headRefOid,baseRefName,isDraft,state,updatedAt`

```
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39
0
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39  refs/heads/chantier/batch-11/cr-526-fix-include-in-a-plantuml-diagram-read-f
860e9424f0c164ab30822a7a6b07d94af8b8b5b9  refs/heads/main
{"baseRefName":"main","headRefOid":"1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39","isDraft":true,"state":"OPEN","updatedAt":"2026-12-01T18:21:43Z"}
```

## 2. AC1, refused on the base and drawn at the head, both cases: PASS (1ea4cd7, before state at 860e942)

carried from 1ea4cd7: head, base and patch unchanged (claim 1).
`fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs <V>/harness.cjs <built tree> <empty folder> ac1-uml ac1-included`

```
<V>/run-base-ac1.log  state=error "... PlantUML file participants.puml could not be read."  (flow.puml)
                      state=error "... PlantUML file roles.puml could not be read."         (review.md)
                      == ac1-uml ac1-included: checks=6 not-ok=6   (the checks state the fixed behaviour)
<V>/run-head-ac1.log  state=rendered texts=["Writer","Reviewer",...]   include from <ws>/docs/diagrams/flow.puml ok:true
                      state=rendered texts=["Author","Editor",...]     include from <ws>/docs/chapters/review.md ok:true
                      == ac1-uml ac1-included: checks=6 not-ok=0
```

## 3. Real flow, host and default matrix, patch and bound: PASS (1ea4cd7)

carried from 1ea4cd7: same head. Same harness, `patch gate matrix` (`<V>/run-head-flow.log`) and `patch bound sbs` (`<V>/run-head-patch-bound-sbs.log`).

```
run-head-flow.log (checks=27 not-ok=1: the first `patch` scenario started with no diagram, so a reload was due; corrected, rerun below)
  invented from refused; data-plantuml-base of raw HTML refused; outside the workspace refused;
  after a document switch the old base refused, served again after the new render
  builtin-trusted: drawn, served; builtin-restricted: drawn, a file above the document's folder refused
  usejar-trusted: "The built-in PlantUML engine is not in use."; usejar-no-processes: builtin, drawn
run-head-patch-bound-sbs.log (checks=9 not-ok=0)
  content patch without reload, diagram drawn; base of an earlier applied render served
  base 6 of 1030 refused, 7 and 1030 served; base 7 accepted again after the render is applied again
```

`git diff 860e9424..HEAD --stat` lists no `plantUmlRenderer.ts` (JAR code unchanged). Raw HTML (`<V>/raw-probe.cjs`, `<V>/raw-html-render.log`): `plantUmlBases` holds only the `{uml}` file.

## 4. AC2, the new tests guard the fix: PASS (1ea4cd7)

carried from 1ea4cd7: same head. Head tests in a detached base tree (`git checkout 1ea4cd7 -- test/`, `npm run compile`, `node ... --test` on the five changed files):

```
<V>/ac2-base-with-head-tests.log    compile EXIT=2;  tests 43 | pass 35 | fail 8
<V>/ac2-head-src-in-base-tree.log   compile EXIT=0;  tests 43 | pass 43 | fail 0
<V>/ac2-mutations.log (python -I <V>/mutate.py <tree>)   M1 to M9 each CAUGHT, then restored 43/43
```

## 5. AC3, invented `from` refused, switch clears, dropped base refused until re-render: PASS (1ea4cd7)

carried from 1ea4cd7: same head; the tests of claim 4 pass in `<V>/head-just-check.log` lines 2054-2055 and 5267-5270, and the real flow of claim 3.

## 6. AC4, read rules unchanged: PASS (1ea4cd7)

carried from 1ea4cd7: same head and base.

```
git diff 860e9424..HEAD -- src/core/render/plantUmlIncludes.ts src/core/security/ | wc -c   -> 0
git diff --stat 860e9424..HEAD -- test/core/render/plantUmlIncludes.test.ts test/page/modules/plantumlDiagram.test.ts | wc -l   -> 0
```

## 7. AC5, no assertion removed or weakened: PASS (1ea4cd7)

carried from 1ea4cd7: same diff. `git diff 860e9424..HEAD -- test/ | grep -E "^-[^-]"`: seven removed lines, none an assertion, each replaced by an extended one.

## 8. AC6 requirements and AC7 docs: PASS (1ea4cd7)

carried from 1ea4cd7: same head. `<V>/head-requirements.log`:

```
okfreq validate: 1231 requirements, 0 errors, 26 warnings    lint EXIT=0
update-coverage: 0 files updated, 0 indexes updated          update EXIT=0 ; git status --porcelain: empty
scripts/release_notes.py --check: ok                         release-notes EXIT=0
git diff 860e9424 -- requirements/tiers/strs/ | wc -c  -> 0
```

DIAG-053, DIAG-068, `requirements/tiers/log.md`, `docs/user/plantuml.md` and the `## Unreleased` CHANGELOG line (PR #560, issue #557) read as the specification says.

## 9. AC8 gates and CI: PASS (1ea4cd7)

Local gates, carried from 1ea4cd7: same head. `work/gates/prepush-preflight.log`, first line `ced2f570a278eb3156ffa29f60b585be2b6784b8`, line 6115 `ci-static: passed`, tests 56/56, 5589 (5581 pass, 8 skipped), 116/116; `git diff ced2f570 1ea4cd7b --stat`: `CHANGELOG.md` only. `just check` at the head (`<V>/head-just-check.log`): 0 fail, `EXIT=0`; the other `ci-static` steps (`<V>/head-ci-static-rest.log`): each `EXIT=0`. `handoff`: no long gate is named in chantier.yaml.

CI, judged now (2026-12-01T18:29:02Z): `gh pr checks 560`; `gh run view 46705042232 --json headSha,status,conclusion,event`

```
pass (7): checks report static static-windows viewer-graph visual visual-2
skipping (10): acceptance gallery integration pages perf-547 release release-check stress tag-release toc-loop
{"conclusion":"success","event":"pull_request","headSha":"1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39","status":"completed"}
```

## 10. The posted description, form: PASS (1ea4cd7)

- `gh pr view 560 --json body -q .body | diff - work/pr-body.md` -> no difference: posted = `work/pr-body.md`.
- `diff work/pr-body.before-r3.md work/pr-body.md`: changed = the Deliverables sentence, the Impacts pictures with their intro, the two Test plan boxes, Known gaps bullets 2 and 3. Nothing else.
- `gh api .../pulls/560` with `application/vnd.github.full+json`, counted in `body_html`: `<h2` 9, `<table` 2, `<img` 4, `type="checkbox"` 6.
- `node <V>/pr-render.cjs <wt> <V>/pr560-body.json <V>/pr560-mermaid.png` (`<V>/pr-description-2.log`): `mermaid blocks: 1 images in the body: 4 STALE marks: 0`, the five messages drawn in order.
- On the posted body: `grep -ciw "$USERNAME"` -> 0 (the home folder has the same name); closing keywords before `#<n>` -> 0; CR, batch and role names: one line, `108:- CR-526` under Internal references. "Part of #557" with no closing keyword is what the specification asks (line 227).
- Unchanged sentences, carried from 1ea4cd7: the text and the head are the same as in `work/verify-1.md` claim 10.

## 11. The four uploaded images are the ones produced here: PASS (1ea4cd7, before at 860e942)

`curl -L` without credentials on each `user-attachments` URL of the body (each `http=200 type=image/png`), `sha256sum` against `<V>/evidence/`; each downloaded file opened.

| Asset | SHA-256 (start), downloaded = local | Local file | Cell in the body | What it shows |
| --- | --- | --- | --- | --- |
| 7cf15e13 | 7a5f98a852483e73 | before-uml-file.png | `{uml}`, Before | "participants.puml could not be read" |
| cef23c88 | 4fd8e534f535865f | after-uml-file.png | `{uml}`, After | Writer and Reviewer diagram |
| 49ae0642 | 7e30a0ce18be8397 | before-included-doc.png | included, Before | "roles.puml could not be read" |
| 73f58c5f | 1b37f9b98070037f | after-included-doc.png | included, After | Author and Editor diagram |

Each alt text matches its picture. No picture shows a path, the account name or the home folder.

## 12. Changed: the Deliverables sentence: PASS (1ea4cd7, about 860e942)

"the render gave the host no list of bases, so the second step did not exist: the HTML already carried the base, but the host only accepted a `from` it had given in an earlier include answer, and the first include of such a diagram was refused."

```
git grep -c plantUmlBases 860e9424 -- src                     -> none (no list, no rememberRenderBases input)
git show 860e9424:src/core/render/mystNormalize.ts            216: diagramProperties["data-plantuml-base"] = node.data.plantUmlBase;
git show 860e9424:src/session/features/plantUml.ts            138: if (message.from !== null && !preview.plantUml.issuedIds.has(message.from)) {
                                                              151:   preview.plantUml.issuedIds.remember(answer.id);
```

The refusal of the first include: claim 2, base.

## 13. Changed: the Impacts intro and table: PASS on content, SHA missing (claim 17)

"drawn from the real render, page and preview controller (outside a VS Code window)": `<V>/harness.cjs` runs the built `PreviewManager` with its controllers, the render worker and the page bundles in headless Chromium, with stand-in editor ports. Pictures: claim 11.

## 14. Changed: the two Test plan boxes: PASS on content, SHA missing on the first (claim 17)

- "8 of the 43 tests of the changed test files fail on the previous code": `<V>/ac2-base-with-head-tests.log` `tests 43 | pass 35 | fail 8`; `git diff --stat` lists those five test files. `git diff 860e9424..HEAD -- test/`: the five new tests and the three tests with new assertions are the eight that fail; the other changed lines are imports, a header comment, helpers of the new tests and a field added to stubs.
- "CI green: at 1ea4cd7, 7 checks pass (...); 10 jobs are skipped on pull requests, among them the real VS Code jobs": claim 9; `integration`, `acceptance` and `stress` are among the 10.

## 15. Changed: Known gaps, second bullet: FAIL (1ea4cd7)

First sentence (a `{uml}` diagram only the old text holds): true, carried from 1ea4cd7: same head; `<V>/run-head-sbs.log` lines 29-57 (refused when the preview opened after the removal, served when open before), `<V>/run-base-sbs.log` (refused in both).

Second sentence, "A diagram inside a removed `{include}` is not shown in the comparison.": **false** when the removed `{include}` sits inside another block removed with it. The earlier judgment tried only a top-level `{include}`.

`python -I <V>/sbs-nested.py` (writes `harness-nested.cjs`, the harness plus one scenario; the generated copy was removed after the run), then
`fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs <V>/harness-nested.cjs <wt> <empty folder> nested` (`<V>/run-head-sbs-nested.log`, first line the head, `EXIT=0`):

```
== nested top (preview opened after, and open before):   cards: []
== nested note: the preview opened after the removal
    cards: [{"kind":"removed","diagramsOfLastCommit":1,"visible":true}]
    figure side=base base=<ws>/docs/chapters/review.md state=error message="... PlantUML file roles.puml could not be read."
    include exchanges: [{"path":"roles.puml","from":"<ws>/docs/chapters/review.md","ok":false,...}]
== nested note: the preview was open before the removal
    figure side=base base=<ws>/docs/chapters/review.md state=rendered texts=["Author","Editor",...]
== nested list, nested quote:   the same two outcomes as note
```

Picture, opened (made-up text only): `<V>/sbs-nested-note.png`, the "Last commit" side of the card shows the included diagram with "PlantUML file roles.puml could not be read".
Cause: `src/page/modules/sideBySide.ts` line 10 keeps included elements from being chosen as blocks, but line 86 copies a chosen block with all its content, so a removed note, list or quote brings its included diagram along. `src/page` is unchanged by this CR: a fault of the description, not of the code. So the bullet also omits that such an included diagram has its includes refused.

Wording that the runs above support: "... a diagram from a `{uml}` file or an included document that only the old text holds, once the comparison shows it, has its top-level includes refused, as before this change, when no render the preview applied since it last followed another document named its file (...). A removed top-level `{include}` shows no diagram in the comparison." ("as before" for the nested case rests on base `plantUml.ts` line 138; it was not run on the base.)

## 16. Changed: Known gaps, third bullet: PASS (1ea4cd7)

"Not run in a real VS Code window, nor with the Java engine: ..., and the real VS Code jobs run on pushes to `main`."

```
grep -ciE "setup-java|plantuml\.jar|java -jar" .github/workflows/ci.yml justfile   -> 0 and 0
ci.yml: release-check `if: github.event_name == 'push' && github.ref == 'refs/heads/main'`;
        integration, acceptance, stress run when `needs.release-check.result == 'success'` (or a heavy dispatch)
gh pr checks 560: integration, acceptance, stress skipping
```

No run of this verification used a VS Code window or a JAR.

## 17. Proofs that name no SHA: FAIL (1ea4cd7)

`help verifier-description`: the description fails when "a proof does not name its SHA"; the chantier template, which applies where the project template is silent, asks it of "the Test plan items and the screenshot captions (before at the base's SHA, after at the head's)". `grep -nE "SHA|860e942|at (1ea4cd7|ced2f57)" work/pr-body.md` finds no base SHA anywhere, and no SHA on:

- the Impacts intro, table headers and alt texts (the four pictures: before at `860e942`, after at `1ea4cd7`);
- Test plan "New or changed tests" (the head tested and the previous code, `860e942`);
- Test plan "Requirements" and "Changelog" (`1ea4cd7`). The earlier judgment passed over these two.

"Local gates", "Review" and "CI green" name theirs.

## Notes, not failing

- The pictures are `user-attachments` uploads. The project's `pull-request.guidelines.md` ("Screenshots in the PR") asks for raw blobs on an `-assets` branch linked by raw URL, and for captures of the e2e or visual run; the chantier template asks for the forge's upload. The project guideline ranks higher: reported as a conflict.
- Commit check runs also list `github-advanced-security` (success), absent from `gh pr checks`.
- In every comparison run, a card's diagram is drawn only after the page draws diagrams again (a theme switch); `src/page` is unchanged here.
- One command of this pass was refused and dropped, a needless redirect: "refused: a shell write to /tmp/ignore is outside the folders this agent may write in (...); the shell follows the same rule as Write and Edit". The check was then run with no file write.
- Removed after use, all created by this pass: `work/scratch/nv2`, `nv3`, `pr-images-verify2` (harness pages hold local paths), `<V>/harness-nested.cjs`.

## Not run

- No VS Code window and no JAR; the real editor jobs are skipped on the PR.
- `just preflight` as one command was not run at the head (claim 9).

NOT VERIFIED
