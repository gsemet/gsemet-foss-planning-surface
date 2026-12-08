# CR-562 verification

Head: dc5db8eed702b5f767966bb451b13c5ff5bd6c92

Verdict: NOT VERIFIED. The code claims all hold at that head. The PR description as posted fails
on two points (claims 8 and 9), both fixable by editing the body only.

Where the runs happened: a detached worktree of dc5db8e
(`markdown-okf-schema-studio.worktrees/verify-562-head`, `just dev` exit 0, removed at the end), as
the evidence plan asked, because `just preflight` was using the CR's worktree. Nothing was built or
edited in the CR's worktree. Run lines: `verifier/evidence/variant-runs.txt`; whole logs:
`scratch/verify-*.log`; the temporary patch: `verifier/probe_patch.py` (never committed).

## 1. The replay passes unpatched (spec section 6, item 2): VERIFIED

SHA: dc5db8e. `git status --porcelain` empty, then:

    just compile                      -> exit 0
    $env:STUDIO_REAL_INPUT_SCENARIO = "qa210-replays"; fnm exec -- npm.cmd run test:integration -- --trusted-only

    passed: real-input/qa210-replays (21247 ms)
    Exit code:   0

`QA210_REPLAYS` holds `scenarioToolbarExpandKeepsFirstLinesClear`, so c7-1 ran.

## 2. Font 12 px, font 18 px, theme white, theme dark pass (spec 6 item 1, answers 1 and 2): VERIFIED

SHA: dc5db8e plus the temporary patch (`probe_patch.py`: applies the variant in the preview frame
after the render and logs measures; edits no check of the scenario). Same command with
`STUDIO_VERIFY_VARIANT=<variant>`, one VS Code launch each.

| Variant | Applied, as measured | Toolbar bottom / height / floor | Paragraph top, first line beside | Heading narrowed | Result |
| --- | --- | --- | --- | --- | --- |
| default | p 14px, theme `current`, rgb(18,19,20) | 146 / 134 / 128 | 101, yes | no | passed, exit 0 |
| font12 | p 12px | 146 / 134 / 128 | 93, yes | no | passed, exit 0 |
| font18 | p 18px | 146 / 134 / 128 | 163, no | yes | passed, exit 0 |
| white | theme `white`, rgb(255,255,255) | 146 / 134 / 128 | 101, yes | no | passed, exit 0 |
| dark | theme `dark`, rgb(30,30,30) | 146 / 134 / 128 | 101, yes | no | passed, exit 0 |

The stricter whole-first-line check holds at 14 px (answer 1). At 18 px only the heading branch
holds, and `oldCheckBesideToolbar` is false: the previous check would have failed there although no
line was covered.

## 3. With the clearance float really hidden, the replay fails on the wrap wait: VERIFIED

SHA: dc5db8e plus the patch. Constructed stylesheet
`#sphinx-myst-preview-content::before { display: none !important; }`.

nofloat (14 px):

    PROBE-APPLIED {"variant":"nofloat","beforeDisplay":"none"}
    PROBE-MEASURED nofloat ... "beforeDisplay":"none","beforeSize":"0px x 0px" ... "p":{"hits":["54,102,331,121","54,125,335,144"]...
    failed: real-input/qa210-replays: Timed out waiting for the first heading and paragraph to wrap around the unrolled toolbar.
    Exit code:   1

nofloat18 (18 px):

    PROBE-APPLIED {"variant":"nofloat18","beforeDisplay":"none"}
    PROBE-MEASURED nofloat18 ... "beforeDisplay":"none" ... "h1":{"hits":["54,38,288,86"]...},"p":{"hits":["54,120,345,144"]...
    failed: real-input/qa210-replays: Timed out waiting for the first heading and paragraph to wrap around the unrolled toolbar.
    Exit code:   1

## 4. A layout with no coverable text beside the toolbar fails on the new precondition: VERIFIED

SHA: dc5db8e plus the patch.

nobeside (paragraph pushed 200 px down; float still `block`; heading not narrowed, paragraph first
line not beside, no hits):

    failed: real-input/qa210-replays: Timed out waiting for the first paragraph, or else a first heading the float narrows, to start beside the toolbar, where it could be covered.
    Exit code:   1

allbelow (all text pushed below the toolbar; neither heading nor paragraph beside): same message,
`Exit code:   1`.

## 5. The diff is one test file with no temporary code, markers kept (spec 2, 5, 7): VERIFIED

SHA: dc5db8e, base origin/main 0577cefc (also the remote's `main`; the remote branch is dc5db8e).

    git diff --numstat origin/main...HEAD
    60  10  test/integration/realInput/qa210Replays.ts

    git diff origin/main...HEAD | grep -nE "^\+.*(console\.|debugger|STUDIO_|PROBE|process\.env|\.only|adoptedStyleSheets|TODO|display: none)"
    (no match, exit 1)

    git grep -n "SwRS-MDOKFSTUDIO-LAYOUT-043#" HEAD -- test/integration/realInput/qa210Replays.ts
    579:// @tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S1
    580:// @tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S4

They sit on the JSDoc of `scenarioToolbarExpandKeepsFirstLinesClear`. Read in the diff: the fixture,
the 900 x 900 viewport, the width, `scrollY` and wrap checks and the `finally` restore are
unchanged. One commit, `test: measure the toolbar and line thresholds of replay c7-1`.
`git status --porcelain` of the CR's worktree: empty.

## 6. `just requirements-update` changes no file (spec 5.3): VERIFIED

SHA: dc5db8e, before the patch.

    git status --porcelain            (empty)
    just requirements-update          -> exit 0, "0 indexes updated", "0 requirement OKF projections updated"
    git status --porcelain            (empty); git diff --stat (empty)

## 7. Local gate and CI at the head (spec 6, item 3): observed, not claimed by the PR

`work/gates/preflight-dc5db8e.log`, the Driver's run (outside `chantier gate`: `chantier.yaml`
names none; `handoff CR-562` shows no long gate pass). Its first line is `rm -rf out .artifacts`, so
the SHA is cited from its security line:

    check: passed
    ci-static: passed
    security-scan: passed for commit dc5db8eed702b5f767966bb451b13c5ff5bd6c92 (blocking findings 0, failures 0)
    ci-security: passed
    preflight-exit 0

`gh pr checks 639`: checks, security, static, static-windows, viewer-graph, visual-scope pass; the
real VS Code jobs are skipped on a pull request. The full real-input sequence was not run here.

## 8. PR description as posted renders: NOT VERIFIED

SHA: dc5db8e (body `updatedAt` 2026-12-08T00:37:15Z).

    gh api graphql ... pullRequest(number:639) { bodyHTML }

Under the first Test plan item, the variants table is not a table. It renders as a code block:

    <div class="snippet-clipboard-content ..."><pre class="notranslate"><code class="notranslate">| Variant | Result |
    | --- | --- |
    | default (14 px) | passes |
    ...
    The change makes a test more robust, so no run fails on the previous code for a product bug;
    the float-hidden row shows the guard still catches the bug.

Cause: the table and the closing paragraph are indented 6 spaces under a `- [x]` item, 4 past its
content column. Indent them 2 spaces (or move the table out of the list). Aside, not counted: the
hard-wrapped source lines show as forced `<br>` breaks.

## 9. PR description: each proof names its SHA: NOT VERIFIED

SHA: dc5db8e.

    body matched against \b[0-9a-f]{7,40}\b  -> no match

The checked items "New or changed tests" and "Requirements" name no SHA (the project's template is
silent on it, so the default rule applies; recent merged PRs of this repository write "at <sha7>").
The runs of claims 1 to 4 and 6 above reproduce both at dc5db8e, so "at dc5db8e" can be written.

## 10. The description's statements against the diff and the runs: VERIFIED

SHA: dc5db8e. Content only; form is claims 8 and 9.

- Before and after table, Changes, Impacts, Blast radius: match the diff (claim 5).
- Variant table rows: reproduced (claims 1 to 4).
- "At 18 px the paragraph's top is at 163 px, below the toolbar's bottom at 146 px, and the float
  wraps the heading to a second line": `pTop` 163.39, `bar.bottom` 146, heading height 101.8 with
  the float and 56.8 without it.
- "the load hint shows [the rows] for a moment": read in `src/page/modules/toolbarCollapse.ts`,
  `startHint` sets `rows.hidden = false` while collapsed.
- Known gaps: the 8 px margin is `const margin = 8` in `src/page/modules/firstClearance.ts`
  (`measureFloat`); the two gaps read from the code say they were not reproduced.
- "Local gates", "Review" and "CI green" are unchecked, so claim nothing.
- Autonomous decisions covers the three answers of `02-answers.md`.

NOT VERIFIED
