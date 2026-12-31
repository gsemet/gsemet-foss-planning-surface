# CR-753 verification: NOT VERIFIED

Head: 38900e54a8346183fa69d09c758d3e18a20279a4

FAILED C3 / C13: renaming a sequence participant after `activate` moves it; the edit is not refused.
FAILED C4: the refusal reason cannot be read (1.11:1) on the default page theme with a dark VS Code theme.
FAILED C8: PR CI is red at this head on the CR's own page test.
FAILED C2 (minor): a text wrapped in quote and backtick is drawn without them.
UNVERIFIED C9, C10: the clip is out of scope until the storyboard is approved.

## Scope of the run

- Judged SHA for every claim: `38900e54a8346183fa69d09c758d3e18a20279a4` (PR 914 head, draft, one commit).
  Base: `9108e58b3a675fb83e4dfc76a06ff21500816541` (origin/main and merge base).
- `$CHANTIER handoff CR-753`: `just check: pass` before the first push at this head.
- The CR adds the checks of its own behaviour, so its new test files and the existing pick tests were run
  here, one at a time, with `STUDIO_REQUIRE_CHROMIUM=1`. No suite, gate, lint or `just check`.
- Builds: `npm run compile`, `bundle`, `bundle:web-host`. Probes drive the built web host in headless
  Chromium. No local VS Code window. No file of the worktree changed.
- Probes: `work/scratch/probe/`. Logs: `work/scratch/verifier-logs/`.
  Before and after: `verifier/evidence/before-after.md`.

Targeted tests (all pass): core `diagramTextEdit` 9/9, session `diagramTextEdit` 6/6, page
`diagramTextInChromium` 1/1, page `diagramTextEditInChromium` 6/6, page `diagramPickInChromium` 19/19,
session `diagramCreate` 11/11, page `diagramTypesInChromium` 5/5.

## Claims

C1 VERIFIED. Core `diagramTextEdit` 9/9, with the three "every written form" tests (flowchart, sequence,
class/state/ER). `probe/types.cjs` through the page, for flowchart, graph, flowchart-elk,
sequenceDiagram, classDiagram, classDiagram-v2, stateDiagram, stateDiagram-v2 and erDiagram: a box and a
labelled arrow each edited, the source diff is that label only (or one declaration line). PASS.

C2 FAILED (minor). `probe/adversarial.cjs`: `positions 25 texts 83 written 2052 refused 23`, all 2052
drawn by the locked Mermaid, `WRONG 3`:
`typed "\"`md`\"" drawn "md"` in a sequence participant alias, a sequence message and a class relation.
The quote and the backtick are read as a Markdown string instead of being written or refused. The other
2049 drawings show the typed text; `<br/>` is drawn as a line break. All 23 refusals are the typed text
`direction LR` outside sequence diagrams.

C3 FAILED. An edit that changes the order of the elements is accepted. `probe/order.cjs`, real page flow,
on `sequenceDiagram` / `activate Server` / `Client->>Server: request` / `Server-->>Client: reply` /
`deactivate Server`: double-click `Server`, type `Backend`, Enter writes
`+6: participant Server as Backend`. Drawn before: `Client | Server`. Drawn after: `Backend | Client`.
The participants swap and both arrows flip (`verifier/evidence/order-1-before-edit.png`,
`order-2-after-edit.png`). `probe/edges2.cjs` shows it on three more sources:
`ORDER A,B,C -> A,C,B`, `ORDER Alice,Bob,Dan,Carol -> Alice,Bob,Carol,Dan`, `ORDER A,B -> B,A`
(activate inside `rect`). The structure check compares the lister's model, which counts `activate X`
as naming X (`src/core/comments/sequenceSource.ts`, `case "activate"`); Mermaid creates no participant
there. SwRS EDIT-142 S6 and S8 promise the refusal.

C4 FAILED. Behaviour passes (`probe/pairs.cjs` PASS: field focused with the bare label, `<br/>` shown as
written in page test line 311, Enter saves, empty text keeps the field and "The text cannot be empty.",
0 changes after refusal and Escape; page test C4: Escape and a press outside write nothing). But the
reason is unreadable. `probe/contrast.cjs`, computed colours of the reason, host theme x page mode:

| host theme | cream (default) | current | dark | white |
| --- | --- | --- | --- | --- |
| light | 11.13 | 8.68 | **1.15** | 12.78 |
| dark | **1.11** | 8.03 | 8.70 | **1.28** |

Default page mode with a dark host theme gives text rgb(43,42,39) on rgb(90,29,29). The forced page modes
override the foreground, not `--studio-inputValidation-errorBackground`
(`src/core/preview/styles/diagramStyles.ts`, `[data-okf-diagram-text-reason]`). The CR's page tests
check only the text content. Measured in the web host, not in real VS Code.
Image: `verifier/evidence/after-refusal-host-dark-page-cream.png`.

C5 VERIFIED. Page `diagramTextEditInChromium`, the four `CR 753 C5` tests pass (group, unlabelled arrow,
class member, entity attribute, `.mmd`, pie, edit mode, cannot write, element changed under the field).
Page `diagramPickInChromium` 19/19; `git diff origin/main...HEAD` does not touch that test file.

C6 VERIFIED. Session `diagramTextEdit` 6/6: each refusal answers its reason and leaves the document as it
is; changed document and open Markdown edit refused; list item, quote, indent and CRLF kept.

C7 VERIFIED. CI run 52867074802, job `integration (2)` (163662915808), head 38900e5, success. Log:
`2026-12-31T00:44:51Z passed: real-input/diagram-text-edit (4103 ms)`. The scenario
(`test/integration/realInput/diagramTextEdit.ts`) double-clicks for real, types, sees the redrawn source
and picture load, and undoes each of the two edits back to the first document.

C8 FAILED. `requirements-lint passed (362.0 s)` and `check: passed` in `work/check.log`. The PR CI is not
green at this head:
- run 52867007295, job `visual` (163673643161), the CR's own test failed:
  `CR 753 C4 C13: a double-click opens the field, Enter writes, Escape and a press outside write nothing`,
  `no change: ... The preview is out of date. Try again once it has refreshed.` It is the box edit right
  after the arrow edit (test line about 295). The test passes here; the cause (test timing or product)
  is not established. `checks` fails with it.
- `static` is red on an `npm audit` advisory (js-yaml GHSA-2xrw-5p2q-h55j) that fails the same on main at
  9108e58 (job 163536309841). No lock file change: not the CR's.
- Real VS Code jobs ran on the branch (run 52867074802, finished, failure). Also red there:
  `integration (1)` (163662915838), network ETIMEDOUT downloading VS Code;
  `acceptance (frontmatter-schema)` (163662915865), `fm-001-s2-changed-value`, `'3' !== '2'`;
  `acceptance (lifecycle-sync)` (163662915872), `work-002-s2-refresh`, timed out waiting for the editor to
  hold the keyboard. Both pass on the last 8 main runs. Neither is shown to come from this diff, nor
  cleared of it. All other jobs that ran passed, except `report`, which follows the failures.

C9 UNVERIFIED. Clip out of scope: the storyboard waits for the owner's approval.

C10 UNVERIFIED. Same reason; no clip exists to look at.

C11 VERIFIED. Page test `CR 753 C11 C12: a thread, a popover that covers the element, comments hidden and
comments off` passes here and in CI job 163673643161. `probe/pairs.cjs`: with the field open, comment
button 0, popover 0.

C12 VERIFIED. Same test passes; `probe/pairs.cjs` counts 0 "Edit text" button; `grep -rn "Edit text" src`
finds nothing.

C13 FAILED. The order of the elements changes for a sequence participant first named by `activate`
(see C3). The other cases pass: `probe/types.cjs` on the nine types (ids, arrows and order kept, new text
drawn, participant named only by messages included) and the page test `CR 753 C2 C13`.

C14 VERIFIED. Core tests `CR 753 C14` (threads stay on the element, box given a label on a new line) and
session test `the text and its threads are one write, its own undo step, with comments shown or off` pass.
Page diff (`probe/pairs.cjs`): label and thread target only. The real undo ran in C7, without a thread.

## Images

All 21 images of `verifier/evidence/` and `evidence/diagram-text-field.png` of the CR folder were opened.
They show only the test documents ("Release flow", "Order", "Review"): no user name, no home folder.
`before-dark-*` and `after-dark-*` are a dark host theme on the default cream page, so they look light.

## Security

No security finding.
