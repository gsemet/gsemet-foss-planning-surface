# CR-753 verification: NOT VERIFIED

Head: b6c4dc6a8565c2cb22968617a2f7aaf6c02dc9ba

FAILED C8: PR CI is not green at this head (`embed` and `security` on CR-751 files under this branch, `static` on an audit advisory).
UNVERIFIED C9, C10: the clip is out of scope until the owner approves the storyboard.
Closed since 38900e5: C2, C3, C13 (order), C4 (reason contrast), C8 (the CR's page test in CI).

## Scope of the run

- Second pass. PR 914, draft, head `b6c4dc6a8565c2cb22968617a2f7aaf6c02dc9ba`; base of the PR `origin/main`
  at `9108e58b3a675fb83e4dfc76a06ff21500816541`. Under this CR: `de0b0ca43`, `5b61255ae` (CR-751, the
  stack base). This CR: `4365cb058` (the feature; differs from 38900e54a by one CHANGELOG context line)
  and `b6c4dc6a8` (the four fixes).
- `just check` at this head: `work/check.log`, `check: passed`. Not run again here.
- Targeted tests, one at a time, `STUDIO_REQUIRE_CHROMIUM=1`: core `diagramTextEdit` 9/9, session
  `diagramTextEdit` 6/6, page `diagramTextInChromium` 1/1, page `diagramTextEditInChromium` 8/8.
- Web host bundle rebuilt at this head (`npm run bundle:web-host`); probes drive it in headless Chromium.
  No local VS Code window. `git status` of the worktree stayed clean.
- Probes and logs: `work/scratch/verifier2/`. Before and after: `verifier/evidence/before-after.md`.

## Claims

C1 VERIFIED (b6c4dc6). Core `diagramTextEdit` 9/9, with the "every written form" tests.
`verifier2/types.cjs` through the page, exit 0: flowchart, graph, flowchart-elk, sequence, class (and v2),
state (and v2), ER and line breaks, all `drawn=true`, the source diff the label only or one declaration line.

C2 VERIFIED (b6c4dc6). `verifier2/adversarial.cjs`, 92 texts (9 new with quotes and backticks) at 25
positions: `drawn 2277`, `WRONG 0`, 23 refused (all `direction LR`). The quote with backtick of the first
pass is drawn as typed. `<br/>` is a line break (page test `diagramTextInChromium` 1/1).

C3 VERIFIED (b6c4dc6). `verifier2/order.cjs`, the source that failed: drawn before `Client | Server`,
Enter writes `+7: participant Server as Backend`, drawn after `Client | Backend`
(`order-3-fixed-before-edit.png`, `order-4-fixed-after-edit.png`). `verifier2/edges2.cjs`, 16 sequence
sources (activate, destroy, `+`/`-`, note, create, box, par, link, properties, rect): every one
`order-same`, only the edited element's drawn text changes. A participant named by `activate Z` alone plus
a self message is not offered (Mermaid draws none).

C4 VERIFIED (b6c4dc6). Page `diagramTextEditInChromium` 8/8. `verifier2/pairs.cjs`: field focused with the
bare label (`Request`, `Review`, `sends`); empty text and Enter keeps the field and "The text cannot be
empty."; 0 changes after the refusal and Escape. Reason contrast, `verifier2/contrast.cjs` (2 host themes x
4 page modes): 10.15 to 14.85:1 (was 1.11 at worst); field text 7.44 to 16.48:1. Right after a save,
`verifier2/aftersave.cjs`, 9 rounds without and 9 with a 900 ms render delay: every save taken, `refused 0`
(a double-click before the new picture opens no field, the next one does); an unchanged save writes 0 and
the field opens again. Web host, not real VS Code. Known limit (`work/coder/r4.md`, not reproduced here): after
a change typed in the source editor, a field can open on the old picture; the save is refused, nothing wrong
is written.

C5 VERIFIED (b6c4dc6). The `CR 753 C5` page tests pass in the 8/8 run (group, unlabelled arrow, class
member, entity attribute, `.mmd`, pie, edit mode, cannot write). `diagramPickInChromium` (Comment still
works; test file untouched by the CR) not run again here: in the `just check` unit pass of `check.log`.

C6 VERIFIED (b6c4dc6). Session `diagramTextEdit` 6/6: each refusal answers its reason and leaves the
document as it is; list item, quote, indent and CRLF kept; a save with no change answers `unchanged`.

C7 VERIFIED (b6c4dc6). Run 52945413127, job `integration (2)` (163921670091), success. Log:
`passed: real-input/diagram-text-edit (4125 ms)` (real double-click on a box and on an arrow, source and
picture redrawn, each undone).

C8 FAILED (b6c4dc6). `requirements-lint` and `check: passed` in `work/check.log`. The CR's own page tests,
red in CI at 38900e5, now pass: job `visual` (163921552690), 235 pass, 0 fail. The real VS Code jobs ran on
the branch. But the PR CI is not green (run 52945337417):
- `embed` (163921402553) and `security` (163921402724): `eval(` outside the allowlist, and plugin-scanner
  `DANGEROUS_DYNAMIC_EXECUTION`, on `src/core/render/plantUmlNamedReads.ts`,
  `test/core/render/plantUmlFileReads.test.ts` and `plantUmlFileReadCases.ts`; `security` also fails the
  embed package checks that follow. These files come from `de0b0ca43` and `5b61255ae` (CR-751), not from
  this CR's commits. `embed` stops there: the sample application never ran at this head.
- `static` (163921402738): `just audit`, js-yaml GHSA-2xrw-5p2q-h55j, red on main at 9108e58 too
  (run 52829795227). Not this CR's.
- `checks` fails with them. All other PR jobs and `report` passed.

So C8 cannot pass until the CR-751 files are fixed, this branch restacked and CI run again.

Heavy run 52945413127 (at 10:26 UTC only `report` still running): all jobs succeeded except `embed`,
`security`, `static` (as above; `release-check`, `toc-loop` skipped) and two acceptance groups:
- `acceptance (frontmatter-schema)` (163921670096), `fm-001-s2-changed-value`, "the table changed after the
  document was rendered again", `'3' !== '2'`. Red on this branch at both heads judged (also job
  163662915865 at 38900e5), green in 9 other recent runs (main and the CR-733 branch). The page was already
  at render 2 before the test's edit. No cause found in the diff, none ruled out: look at it before calling
  it flaky.
- `acceptance (layout-width)` (163921670225), `preview-004-s1-wide-table`, timed out waiting for the rendered
  webview. Passed at 38900e5. Cause not established.

C9 UNVERIFIED. Clip out of scope: the storyboard waits for the owner's approval.

C10 UNVERIFIED. Same reason; no clip exists to look at.

C11 VERIFIED (b6c4dc6). Page test `CR 753 C11 C12` passes (8/8 run and CI `visual`). `pairs.cjs`: with the
field open, comment button 0, popover 0.

C12 VERIFIED (b6c4dc6). Same test; `pairs.cjs` counts 0 "Edit text" button; `grep -rn "Edit text" src`
finds nothing.

C13 VERIFIED (b6c4dc6). Order kept (see C3, `order.cjs`, `edges2.cjs`); ids, arrows and new text on the nine
diagram types (`types.cjs`), participant named only by messages included; page test `CR 753 C2 C13`.

C14 VERIFIED (b6c4dc6). Core tests `CR 753 C14` and session test `the text and its threads are one write,
its own undo step, with comments shown or off` pass. `pairs.cjs` source diff: the label and the thread target
only (`end="2:41"`, `[Security check]`). The real undo ran in C7, without a thread.

## Images

Opened at this head: `fixed-refusal-*` (2), `order-3`, `order-4`, and the `after-{light,dark}-*` captured
again (10). The other images of `verifier/evidence/` and `evidence/diagram-text-field.png` are unchanged
and were opened in the first pass. All show only the test documents ("Release flow", "Order", "Review"): no
user name, no home folder. The reason is readable in the new refusal images.

## Security

No security finding in this CR's change. The `security` job's blocking findings name CR-751 files (above).
