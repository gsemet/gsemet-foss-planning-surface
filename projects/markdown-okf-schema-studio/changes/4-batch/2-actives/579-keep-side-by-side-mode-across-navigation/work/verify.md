# CR-579 verification

Head: 5e18bc1210e49f1039e3a5af1848b2126cf74ddf

Base: `3c7d21cae8a864e0cb7a1e14c469e831be159b2a` (origin/main). `git fetch` then
`git rev-parse origin/main` gives that SHA and `git log HEAD..origin/main` is empty: the head is rebased.
`git status --short` is empty. Paths below are relative to this `work/` folder or to the worktree.

## The behaviour

The feature holds. The only failures are in the PR description.

### 1. The choice is kept per panel, on and off, across link, Back and Next

Judged SHA: 5e18bc1.
Command: `verifier/probe.cjs <worktree> verifier/evidence after light` (and `dark`).
Output (`verifier/evidence/run-after-light.log`; dark is identical):

    2 side-by-side on: "First document", pressed true, card Alpha
    3 link to b.md:    "Second document", pressed true, card Beta
    4 Back:            "First document", pressed true, card Alpha
    5 Next:            "Second document", pressed true, card Beta
    6 Back:            "First document", pressed true, card Alpha
    9 side-by-side off: pressed false, no card
    10 link, 11 Back, 12 Next: pressed false, no card
    page loads: 40; page errors: []

Another root and another panel: `head-tests.log`, "the side-by-side choice belongs to the panel and a
new session of it starts with it" and "a new session of the same panel boots on, another panel boots
off": pass. Kept in memory only, so not across a restart: `grep` of `src/session/features/incomingChanges.ts` gives
line 48 `private readonly sideBySideChoices = new WeakMap<PreviewPanel, boolean>();` and no
`globalState` or `workspaceState`.

### 2. The page starts in the kept state and never turns it off

Judged SHA: 5e18bc1. Command: the head test run below. Output: "showPreview hands the panel's
side-by-side choice to the page, on and off, and a move to another document keeps it" and "a page
booted with the panel's choice on starts pressed and never tells the host it is off": pass.

### 3. Each document shows its own last commit

Judged SHA: 5e18bc1. Command and output: claim 1 (Alpha cards on `a.md`, Beta cards on `b.md`); head
test "the HEAD rendering is kept per document: two documents with one HEAD text each get their own":
pass.

### 4. Nothing to compare: the mode stays on and a message says so

Judged SHA: 5e18bc1. Command: the probe above. Output:

    7 link to untracked.md: pressed true, mode on, cards [], "status: No comparison with the last commit is available for this document."
    8 Back from untracked:  pressed true, card Alpha, no message

Head tests, all pass: unrenderable HEAD, untrusted workspace (reads nothing), non-file document, a
document equal to HEAD is available, no message with `preview.showIncomingChanges` off, the message
goes with mode off / edit mode / an available baseline / replaced content, no copy or export carries
it, a baseline without a boolean `available` is dropped.

### 5. The behaviour is new: it fails on the base

Judged SHA: 3c7d21c (before), 5e18bc1 (after).
Command: the same probe in a detached worktree of 3c7d21c (`before`). Output
(`run-before-light.log`): after `link to b.md` the page is `pressed false`, no card; Back and Next
stay off; the untracked document says nothing.
Command: `tsc -p .` then `node scripts/node-test.mjs` on the head's `test/` over the base's `src/`.
Output (`base-tsc.log`: type errors for the missing `available` and `sideBySideChoice`;
`base-tests.log`): tests 137, pass 113, fail 24 (22 CR579 tests and 2 updated CR147 tests).

Head command: `fnm exec -- node scripts/node-test.mjs verify579` on `out/test/page/sideBySideCards`,
`page/runtimePageControls`, `session/reviewReqIncoming.requirements`,
`session/sideBySideBootContext.requirements`, `core/protocol/hostToPage`,
`core/protocol/hostToPage.holes`, `core/preview/contentPatch`, `core/preview/commentStyles`,
`site/e2eGroups` (`.test.js`).
Output (`head-tests.log`): tests 142, pass 142, fail 0.

### 6. Edit mode is unchanged, the message is hidden in it

Judged SHA: 5e18bc1. Proof: the page test of claim 4 (edit mode) and the visual check
`check_unavailable_message` of `test/visual/capture_sbs_checks.py`, run by the CI visual jobs (claim 8). The existing edit-mode tests are part of `just check`, which passed
at 5e18bc1 (preflight log, claim 8).

### 7. Requirements

Judged SHA: 5e18bc1.
`just requirements-ids-check`: "check-requirement-ids: passed (1 ids added, 28 refs compared)", exit 0.
`just requirements-lint`: "main paths: 101 StRS checked, 674 SwRS citations, all valid", "use case
diagrams: 99 StRS checked, all parse".
`git diff --stat 3c7d21c..HEAD -- requirements`: 7 files (log.md, StRS REVIEW-018 path S2, SwRS
REVIEW-006, 008, 009, new SwRS REVIEW-236, index). StRS REVIEW-018 was already `proposed` on the base.

### 8. CI, visual captures, real window, preflight

CI, `gh pr checks 660` at 5e18bc1 (run 48405248955): static, static-windows, security, checks, report,
viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; integration, acceptance, perf,
stress skipping. The visual jobs include the new scenarios `review-annotations/v38` and `v39` (the
message, light and dark).

Real window, not at this head: heavy run 48377165374, head `e39bd77ae6dbfbdbbe051d66922b1e606642e48a`:
every job passed but security and checks; integration (2) log "passed: real-input/incoming-changes
(5580 ms)", which includes the navigation steps. Carried to 5e18bc1:
`git diff --stat e39bd77 HEAD -- test/integration/realWindowGaps.ts test/integration/fixtures` is
empty, and `git range-diff 61ad844b..e39bd77 3c7d21c..HEAD` shows the same feature commit (CHANGELOG
context aside) plus 5e18bc1 (secrets baseline and a test stub). No new heavy run (decision A-20).

Preflight at 5e18bc1: `preflight-5e18bc1.log`, first line `rm -rf out .artifacts`; "check: passed",
"ci-static: passed", "security-scan: passed for commit 5e18bc1210e49f1039e3a5af1848b2126cf74ddf
(blocking findings 0, failures 0)", "ci-security: passed". `chantier handoff CR-579` records "before
ready: just preflight at 5e18bc1: pass (Windows: static and security stages; CI covers the others)";
no long gate is set in `chantier.yaml`.

## The PR description (PR 660, draft, updated 2026-12-09T21:06:11Z, head 5e18bc1)

It renders (`gh pr view 660 --json body`; its one mermaid block parses as a sequence diagram). Summary,
Deliverables, Changes and Blast radius match the diff and claims 1 to 7. The Review box is unchecked.

### Failed: Impacts has no evidence

`## Impacts` holds two sentences and "Screenshots: to be added by the verification step.": no
screenshot and no "No visual change" line. `.agents/guidelines/pull-request.guidelines.md`: "Impacts
never stays at the template's comment; the Verifier fails a body whose Impacts has neither."
To fix: push the pairs of `verifier/evidence/` (suggested: `2-second-after-link-light` before and
after, `5-untracked-light` and `5-untracked-dark`) and show them in Impacts, each captioned
3c7d21c / 5e18bc1; remove the "to be added" sentence.

### Failed: a decision is dropped from "Autonomous decisions"

`03-change-spec.md`, "Decided by the Chief of Staff (2026-12-09)", settles four points. The section
lists the new user case, the reload and the setting off, not the first: the message's wording, its
place at the top of the content and its card-label style. Deliverables quotes the text but does not say
an agent chose it.
To fix: add under Autonomous decisions "The message's wording ('No comparison with the last commit is
available for this document.'), its place at the top of the content and its card-label style were
decided without the owner."

### Wording

Wording: Autonomous decisions: "The new StRS user case (REVIEW-018) is `proposed`: listed here for the owner's review." -> "The side-by-side user story gains a case (keeping the comparison while moving between documents); the story is still `proposed`, for the owner's review."
Wording: Known gaps: "The real-window navigation scenario is written but could not run locally; it runs in the on-demand real-window CI job." -> "The real-window navigation scenario could not run locally; it passed in the on-demand CI run 48377165374 at e39bd77, before the last rebase, and was not run again at 5e18bc1."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code: 24 of 137 on 3c7d21c, 142 of 142 pass at 5e18bc1)"
Wording: Test plan: "- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (lint and id check pass at 5e18bc1)"
Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (at 5e18bc1)"
Wording: Test plan: "- [ ] Local gates: `just check`" -> "- [x] Local gates: `just check` (within `just preflight` at 5e18bc1)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green (at 5e18bc1, after one rerun of static-windows)"

NOT VERIFIED
