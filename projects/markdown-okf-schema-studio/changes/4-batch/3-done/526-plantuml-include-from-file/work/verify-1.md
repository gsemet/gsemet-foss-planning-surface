Head: 1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39

# CR-526 verification

- Base: `860e9424f0c164ab30822a7a6b07d94af8b8b5b9`. PR #560.
- `<wt>`: the CR worktree; `<V>`: `work/verifier/` of the CR folder; `<ws>`: the harness's made-up workspace.
- Every claim is judged at `1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39`. Nothing is carried from an earlier judgment.
- Result: the code does what AC1 to AC8 ask. The PR description holds two false statements (claim 11).

## 1. Head (1ea4cd7)

`git rev-parse HEAD; git status --porcelain | wc -l; git ls-remote origin refs/heads/chantier/batch-11/cr-526-...; gh pr view 560 --json headRefOid,baseRefName,isDraft,state`

```
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39
0
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39  refs/heads/chantier/batch-11/cr-526-fix-include-in-a-plantuml-diagram-read-f
1ea4cd7b0df8840d9a1ebb1bcaffa42e0f729c39 main true OPEN
```

## 2. AC1: refused on the base, drawn at the head, both cases: PASS (1ea4cd7, before state at 860e942)

Command, in each built tree (`npm run compile`, `npm run bundle`: both EXIT=0 in `<V>/base-build.log` and `<V>/head-build.log`):
`fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs <V>/harness.cjs <tree> <empty folder> ac1-uml ac1-included`
(real preview manager, render worker, page bundles and host handlers in headless Chromium; the editor host is a stand-in).

Base, `<V>/run-base-ac1.log`:

```
figure side=null base=<ws>/docs/diagrams/flow.puml state=error message="The built-in PlantUML engine could not render this diagram: PlantUML file participants.puml could not be read." texts=[]
figure side=null base=<ws>/docs/chapters/review.md state=error message="The built-in PlantUML engine could not render this diagram: PlantUML file roles.puml could not be read." texts=[]
== ac1-uml ac1-included: checks=6 not-ok=6      (the six checks state the fixed behaviour)
```

Head, `<V>/run-head-ac1.log`:

```
figure side=null base=<ws>/docs/diagrams/flow.puml state=rendered texts=["Writer","Reviewer","Writer","Reviewer","send the draft","approve"]
include exchanges: [{"path":"participants.puml","from":"<ws>/docs/diagrams/flow.puml","ok":true,"id":"<ws>/docs/diagrams/participants.puml"}]
figure side=null base=<ws>/docs/chapters/review.md state=rendered texts=["Author","Editor","Author","Editor","submit","comment"]
include exchanges: [{"path":"roles.puml","from":"<ws>/docs/chapters/review.md","ok":true,"id":"<ws>/docs/chapters/roles.puml"}]
== ac1-uml ac1-included: checks=6 not-ok=0
```

Pictures: `<V>/evidence/before-after.md` (four pictures, each opened; no account name, no home folder).

## 3. Real flow, host and default matrix, patch and bound: PASS (1ea4cd7)

Same harness command with `patch gate matrix` (`<V>/run-head-flow.log`) and `patch bound sbs` (`<V>/run-head-patch-bound-sbs.log`).

`<V>/run-head-flow.log` (`checks=27 not-ok=1`; the one NOT is the first `patch` scenario, which started with no diagram, so a full reload was due; the scenario was corrected and rerun below):

```
raw HTML element in the page keeps data-plantuml-base: false
[ok ] control: the base the render wrote is served
[ok ] an invented from (a real file no render named) is refused :: {"ok":false,"reason":"PlantUML file participants.puml could not be read."}
[ok ] the data-plantuml-base of raw HTML is no accepted from :: {"ok":false,"reason":"PlantUML file names.puml could not be read."}
[ok ] from an accepted base, a file outside the workspace is refused
[ok ] from an accepted base, an absolute path outside the workspace is refused
[ok ] after the switch the new document's diagram is drawn
[ok ] after the switch a base of the previous document is refused
[ok ] after the switch the new document's base is served
[ok ] back, before the render is applied, the dropped base is refused
[ok ] back, the base of the document left is refused
[ok ] after the new render the base is served again
matrix builtin-trusted: drawn; include next to the base served; a file inside the workspace above the document's folder served
matrix builtin-restricted: drawn; include next to the base served; a file above the document's folder refused ("... outside the folders the preview reads ...")
matrix usejar-trusted: from a base and from null: {"ok":false,"reason":"The built-in PlantUML engine is not in use."}   (figure in error: the probe starts no process)
matrix usejar-no-processes: engine=builtin; drawn; both includes served
```

`<V>/run-head-patch-bound-sbs.log` (`checks=9 not-ok=0`; its `sbs` part drew no card diagram and is superseded by claim 11):

```
[ok ] the update was a content patch, no reload :: {"loadsBefore":4,"loads":4,"types":["previewContentPatch",...,"previewPlantUmlIncludeResult"]}
[ok ] the new diagram is drawn with the included participants
[ok ] a request from the base of an earlier applied render of this document is served (decision 4)
bases of the render the host holds: 1030
[ok ] base 6 of 1030 is refused (only the last 1024 are kept)
[ok ] base 7 of 1030 is served
[ok ] base 1030 is served
[ok ] after the render is applied again, base 7 is accepted again
```

Matrix row "useJar on, trusted: unchanged": `git diff 860e9424..HEAD --stat` lists no `plantUmlRenderer.ts` (JAR code unchanged). No JAR was run.

Raw HTML, `node --import ./scripts/register-myst-patches.mjs <V>/raw-probe.cjs <wt> <folder>` (`<V>/raw-html-render.log`): `plantUmlBases: ["<ws>\\docs\\diagrams\\flow.puml"]`; only the `{uml}` figure carries the attribute; each raw block is an `okf-html-block` with escaped text, the raw span loses the attribute.

## 4. AC2: the new tests guard the fix: PASS (1ea4cd7)

Test names of the specification's tests 1, 3 and 4 pass at the head in `just check` (`<V>/head-just-check.log` lines 2054-2055 and 5267-5270):
`a render lists the include bases it wrote ...`, `raw HTML of the document adds no include base`, `the include watch is emptied when the preview follows another document`, `the includes of a {uml} file and of an included document's fence are served from the bases of the render`, `a show accepts the include bases of its render before it gives the page the content`, `a render the preview drops, after a switch during the show, leaves no include base`.

Head tests copied into a detached base tree (`git checkout 1ea4cd7 -- test/`, `npm run compile`, `node --import ./scripts/register-myst-patches.mjs --test` on the five changed files), `<V>/ac2-base-with-head-tests.log`:

```
compile EXIT=2   (TS2339: 'plantUmlBases' / 'rememberRenderBases' do not exist)
tests 43 | pass 35 | fail 8
failed: the six tests above, "renders in a worker thread, with the output of the in-process render",
        "the host's source renderer gets plain data and the signal, ..."
```

Control, head `src/` and `test/` in the same tree (`<V>/ac2-head-src-in-base-tree.log`): `compile EXIT=0`, `bundle EXIT=0`, `tests 43 | pass 43 | fail 0`.

Mutations of the compiled head code, `python -I <V>/mutate.py <tree>` (`<V>/ac2-mutations.log`), each CAUGHT, then restored (43/43):

| Mutation | A failing test |
| --- | --- |
| M1 no `rememberRenderBases` call | a show accepts the include bases ... |
| M2 remembered after `assignWebviewHtml` | a show accepts the include bases ... |
| M3 remembered before the second `isShowable` | a render the preview drops ... |
| M4 remembered before the first await | a render the preview drops ... |
| M5 empty method | 3 tests |
| M6 normalizer lists no base | 5 tests |
| M7 stage never takes the bases | 4 tests |
| M8 source render drops the bases | 5 tests |
| M9 a document switch keeps the ids | the include watch is emptied ... |

Note, not failing: the order on the content-patch path has no test of its own (the single call precedes both paths).

## 5. AC3: invented `from` refused, switch clears, dropped base refused until re-render: PASS (1ea4cd7)

Test 3 (control, invented, bound, applied again), the switch test and the dropped-render test pass at the head (claim 4); the same behaviour on the real flow, `gate` and `bound` (claim 3).

## 6. AC4: read rules unchanged: PASS (1ea4cd7)

```
git diff 860e9424..HEAD -- src/core/render/plantUmlIncludes.ts src/core/security/ | wc -c                       -> 0
git diff --stat 860e9424..HEAD -- test/core/render/plantUmlIncludes.test.ts test/page/modules/plantumlDiagram.test.ts | wc -l   -> 0
```

Those two files (DIAG-054 to DIAG-061 tests) are unchanged and run in `just check`: 0 failures (claim 9).

## 7. AC5: no regression, no assertion removed or weakened: PASS (1ea4cd7)

`git diff 860e9424..HEAD -- test/ | grep -E "^-[^-]"` (and `--numstat`: 1+0+3+2+1 deletions): seven removed lines, 0 of them with `assert`: one import line, the `part.md` fixture line, an `output: { html: ... }` stub line, the `inProcessStub` line, two header comment lines, a `renderSource` stub line; each is replaced by an extended one. `just check` at the head: 0 failures (claim 9).

## 8. AC6 requirements and AC7 docs: PASS (1ea4cd7)

`<V>/head-requirements.log` (head SHA on its first line):

```
okfreq validate ... : 1231 requirements, 0 errors, 26 warnings      lint EXIT=0
update-coverage ... : 0 files updated, 0 indexes updated, 0 requirement OKF projections updated      update EXIT=0
git status --porcelain after update: (empty)
uv run --no-sync python scripts/release_notes.py --check : release-notes: ... ok      release-notes EXIT=0
```

`git diff 860e9424 -- requirements/tiers/strs/ | wc -c` -> `0`.
`git diff 860e9424..HEAD -- docs/user/plantuml.md requirements/`: DIAG-053 S3 ("neither an id the host gave ... nor an include base written by a render of this document that the preview applied, since the preview last followed another document"), rows for a dropped base, the switch and the applied-again render, the Known issue on 1024 bases, the new verification notes; DIAG-068 S8 "The host serves the top-level `!include` lines of such a diagram from that base"; `requirements/tiers/log.md` entry of 2026-12-01 (CR-526); `docs/user/plantuml.md` "relative to the document, to the `.puml` file of a `{uml}` diagram, or to the included document a diagram sits in (`{include}`)".
CHANGELOG, one line under `## Unreleased`: "A PlantUML diagram read from a `.puml` file, or written in a document pulled in by `{include}`, draws its `!include` files with the built-in engine, where it showed `could not be read` (CR-526 include-fix, PR #560, issue #557)".
Writing skill: `grep "!include" skills/writing-for-markdown-okf-schema-studio` finds only SKILL.md lines 149 and 151, on URL and library includes: nothing to change.

## 9. AC8 gates and CI: PASS (1ea4cd7)

- `handoff CR-526`: `[ ] long gate passed (... none in chantier.yaml: ask the steering session) ...`: there is no named long gate to run with `gate`.
- Earlier pass, cited: `work/gates/prepush-preflight.log`, first line `ced2f570a278eb3156ffa29f60b585be2b6784b8`; line 6115 `ci-static: passed`; tests 56/56; 5589 with 5581 pass, 0 fail, 8 skipped; 116/116; "visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows". `git diff ced2f570 1ea4cd7b --stat`: `CHANGELOG.md | 2 +-` only.
- `just check` at the head (`<V>/head-just-check.log`): `check-boundaries: passed (414 modules)`, `check-limits: passed (1407 files, 0 on the size baseline)`, tests 56/56; 5589 with 5582 pass, 0 fail, 7 skipped; 116/116; `EXIT=0`.
- The rest of `ci-static` at the head (`<V>/head-ci-static-rest.log`): `check-no-merge-commits: passed (2 commits since origin/main, no merge commit)`, `just --unstable --fmt --check` `fmt EXIT=0`, `found 0 vulnerabilities` `audit EXIT=0`, sphinx `4 passed` `sphinx EXIT=0`, requirements report `"errors": 0` `report EXIT=0`.
- `gh pr checks 560`, read once at 2026-12-01T18:14:35Z (run 46705042232, head 1ea4cd7, completed, success): pass: checks, report, static, static-windows, viewer-graph, visual, visual-2 (7); skipping: acceptance, gallery, integration, pages, perf-547, release, release-check, stress, tag-release, toc-loop (10).

## 10. PR description: what holds (1ea4cd7)

- Posted body equals `work/pr-body.md` (`diff <(gh pr view 560 --json body -q .body) work/pr-body.md`: only the trailing newline of the CLI output).
- Renders (`node <V>/pr-render.cjs`, `<V>/pr-description.log`): `mermaid blocks: 1 images in the body: 0 STALE marks: 0`, nine sections, the diagram drawn with its five messages in order. No image yet (the launch prompt: attached after this run). No role name as the doer of the work.
- Summary: claim 2. "Part of #557" with no closing keyword: `grep -ciE "(close[sd]?|fix(es|ed)?|resolve[sd]?) +#[0-9]+"` on the body and on both commit messages -> `0`, `0`.
- Changes: one writer of the attribute feeds the list (`mystNormalize.ts` lines 217-221); raw HTML refused (claim 3); remembered after the second `isShowable` and before the content (`rendering.ts` diff; M2 to M4); read rules unchanged and other `from` refused (claims 3, 6); docs and requirements (claim 8).
- Impacts, Before column: at the base `handleInclude` refuses a `from` it did not issue whatever the trust or process capability (`git show 860e9424:src/session/features/plantUml.ts`, lines 134-141, after the engine check), seen live in claim 2; After column and the `useJar` row: claim 3.
- Blast radius: one list and one call (`git diff` of `src/`); the two commits sit directly on the base, so a revert gives the base code. Wording note, not failing: "the render of the shown document" is any applied render, as "Autonomous decisions" says.
- Test plan: "New or changed tests" is open; claim 4 shows they fail on the previous code. Requirements: markers present (`git grep "@implements_req|@tests_req" ... DIAG-053/068`: `plantUml.ts:57`, `rendering.ts:278`, `mystRenderer.ts:540`, `mystNormalize.ts:185`, `plantUmlFile.test.ts:131-132`, `diagReq.plantuml.requirements.test.ts:185-186`) and claim 8. Changelog: claim 8. Local gates: claim 9. Review box: `log CR-526`: 17:35:44Z "r2 inspector approved at ced2f570...", 17:35:45Z "r2 approved at ced2f570..., committed as 1ea4cd7b...". "CI green" is open; claim 9 lists the checks.
- Autonomous decisions: earlier applied render served (claim 3); the include message is gated on the document only (`pageMessages.ts`, `previewPlantUmlInclude: "document"`, "the render may be one behind"); 1024 bound and clear on switch (claim 3, M9); data, not HTML (claim 3); after the last check (M3, M4).
- Known gaps, first bullet: claim 3, `bound`.

## 11. PR description: two false statements: FAIL (1ea4cd7)

### 11a. Deliverables: "Before this change the second and third steps did not exist"

The diagram's third message is "HTML (data-plantuml-base on the diagram)". It existed on the base.
`git show 860e9424:src/core/render/mystNormalize.ts | grep -n data-plantuml-base`:

```
216:        diagramProperties["data-plantuml-base"] = node.data.plantUmlBase;
```

`<V>/run-base-ac1.log`: the base page's figure has `base=<ws>/docs/diagrams/flow.puml` and asks the include with that `from`.
What did not exist: the list of bases of the first message (`plantUmlBases`) and the second message (`rememberRenderBases`).
The rest of the sentence (only an id from an earlier include answer was accepted) is true: base `plantUml.ts` lines 138 and 151.

### 11b. Known gaps, second bullet

"In the side-by-side comparison with the last commit, a diagram of the old text whose including file the current render no longer names (for example a removed `{include}`) still has its includes refused, as before this change."

Command: the harness with `sbs` at the head (`<V>/run-head-sbs.log`).

Removed `{include}`: the comparison shows no diagram of the old text at all, so none has its includes refused:

```
cards: []
last-commit text the host sent: {... "diagrams":[{"hasBase":true,"inIncludedContent":true},{"hasBase":false,"inIncludedContent":false}]}
include exchanges: []
```

(`src/page/modules/sideBySide.ts` line 10 excludes `[data-sphinx-preview-included]` from the cards; `git diff 860e9424..HEAD -- src/page` is empty.) With the preview open before the removal, a request from the old including file is even served:
`a request from the old text's including file: {"ok":true,"id":"<ws>/docs/chapters/roles.puml",...}`.

Removed `{uml}`: the current render no longer names the file in both runs, yet the outcome differs:

```
preview opened after the removal:
  figure side=base base=<ws>/docs/diagrams/flow.puml state=error message="... PlantUML file participants.puml could not be read."
preview open before the removal:
  figure side=base base=<ws>/docs/diagrams/flow.puml state=rendered texts=["Writer","Reviewer","Writer","Reviewer","send the draft","approve"]
  include exchanges: [{"path":"participants.puml","from":"<ws>/docs/diagrams/flow.puml","ok":true,...}]
```

So the includes are refused only when no applied render of this document has named the file since the preview last followed another document (the behaviour DIAG-053 S3 states). The base refuses both (`<V>/run-base-sbs.log`). This is a fault of the description, not of the code.

## Not run

- No VS Code window and no JAR run; the CI jobs on the real editor are skipped on pull requests.
- `just preflight` as one command was not run at the head: its static stage ran as `just check` plus the other `ci-static` steps (claim 9). `clean` was not run; the tree stayed unchanged after the run (claim 1).

NOT VERIFIED
