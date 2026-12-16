# Change Specification: edit mode and diagrams cost what is near the view

Priority P1. In the backlog. **Runs after part A** (`make-every-edit-cost-follow-the-changed-`), on a `main` that holds it.

This is part C of three. Part A holds the measures, the equality tests and the cost of an edit. Part B (`comment-actions-do-not-render`) holds comment actions, and is independent of this one. Steps keep the numbers of the original request: 7 is edit mode, 6 is diagrams. Step 7 comes first.

## 1. Goal

On a large document, a writer turns edit mode on or off and opens a block without waiting for every block of the page, and a reader's action is not delayed by diagrams they cannot see.

- At 500 kB, the edit-mode toggle, the opening of a block and the compose box take 100 ms or less.
- At 2 MB, each of them takes at most half the study's figure.
- The cause of the 14 to 32 s taken to turn edit mode off after several commits is named, or the delay is shown not to come back. Its fix is a change request of its own, `fix-edit-mode-toggle-14-to-32-s`.
- The page, the handles and their keyboard order are the ones of today. With edit mode off, no handle is visible, focusable or exported. Every diagram is still drawn in the end.

## 2. Decisions

| Source | Decision |
| --- | --- |
| Owner, 2026-12-12 | P1. Each step is checkable by a command, with no judgment left to the coder. An ordered series of change requests is accepted. It takes what CR-603 and CR-604 leave. |
| Owner, 2026-12-15 (mee-Q1) | It takes only what #706 (CR-613) leaves, on a `main` that holds it, each step measured before and after. |
| Owner, 2026-12-15 (mee-Q2) | The usual models. |
| Owner, 2026-12-15 (mee-Q3) | The related inbox items are folded in and closed when it ships (section 9). |
| Owner, 2026-12-15 | A spec critic, decided for the whole change. |
| Owner, recorded from #706 (CR-613) | Draw every diagram in the end. |
| Chief of Staff, 2026-12-15 | This part is its own change request, after part A. |
| Chief of Staff, 2026-12-15 | This part delivers the diagnosis of the 14 to 32 s toggle and the failing test. The fix is its own change request, `fix-edit-mode-toggle-14-to-32-s`. |
| Chief of Staff, 2026-12-15 | Target at 2 MB: half the study's figure, or the limit when that is higher. |
| Chief of Staff, 2026-12-15 | Stop rule: margins of 20 to 50 % by step, launches that do not overlap, margins adjusted once, after the baseline. |
| Chief of Staff, 2026-12-15 | Machine time is the owner's to give: the Driver asks through the Chief of Staff. |
| Chief of Staff, 2026-12-15 | When step 6 runs only because `firstContent` misses its target, the Driver only reports the figure and files the follow-up change request. `open` is not profiled. |
| Chief of Staff, 2026-12-15 | The change and the margin (20 to 50 %) that the Driver proposes for step 6 are confirmed by the Chief of Staff, not by the owner, unless the change touches behaviour the owner can see. |
| Chief of Staff, 2026-12-15 | The `type` profile of step 7.1 may be repeated, up to 3 launches, while the toggle stays at 1000 ms or less. After 3 launches the result is "seen, not explained", and the follow-up change request keeps the profile as its first step. |

## 3. What is done and what remains

Read at `ad9405e4` (head of #706, before CR-613 and part A merge). The first task of the Driver is to check this table on the `main` that holds part A.

| Subject | Already done | Remains |
| --- | --- | --- |
| Edit mode | CR-604: the hover restyle and the rebuild of table handles. The restyle named in the request is therefore done. | The toggle still refreshes every handle of the page. The opening of a block calls none of these four refreshes: its cause is to be named (step 7.2). The toggles of 14 to 32 s are not explained. |
| Diagrams | #706: `src/page/modules/diagramQueue.ts` draws near the viewport first, then the others in short slices. | Nothing to write unless the figures say so (step 6). |
| Measured blocks | CR-603: `src/page/features/blockLayout.ts` measures only the blocks near the viewport. | Nothing to write. Step 7.2 reuses its zone. |

## 4. Figures and targets

| Journey (key in `report.json`) | Moved by | Limit | Study 500 kB | Study 2 MB | Target 500 kB | Target 2 MB |
| --- | --- | --- | --- | --- | --- | --- |
| Edit-mode toggle (`editModeToggle`) | step 7.2 | 100 | 176 | 695 | 100 | 347 |
| Block open (`blockOpen`) | step 7.2 | 100 | 230 | 1281 | 100 | 640 |
| Comment button to compose box (`buttonToBox`) | step 6 | 100 | 106 | 420 | 100 | 210 |
| First readable content (`firstContent`) | step 6 | 2000 | 1149 | 2003 | 2000 | 2000 |
| `diagrams`: Comment button to compose box (`buttonToBox`) | step 6 | 100 | not measured | 325 | none | 163 |
| `diagrams`: first readable content (`firstContent`) | step 6 | 2000 | not measured | 1631 | none | 2000 |

Values are medians in milliseconds. The last two rows are the document `diagrams`, which exists at 2 MB only; the others are `500k` and `2m`. `editModeLeave`, the toggle that leaves edit mode after three commits, is reported apart, with no target in this part: 1000 ms is the line step 7.1 uses to say that the long toggle came back. "Complete with every diagram" (`complete`: 2603 and 11122) has no limit and no target: it is reported, and step 6 must not raise it by more than 10 %. `editModeLeave` and the option `--profile-commits` are added to the campaign by lot 0 of part A.

**Measure.** `just perf-campaign` opens real VS Code windows on the owner's Windows machine, unlocked and idle. It waits for a machine load under 20 % before each launch; `--no-quiet-wait` is never used. The Driver asks for the machine time through the Chief of Staff, before each campaign. The request counts every run: 9 launches for the baseline (three documents, three launches each), 9 after each step that changes the code, 9 more for each run repeated after another round, the 5 launches of step 7.1 when they are needed, 2 for each run of a profile command of steps 7.1 (up to three runs), 7.2 and 6, one launch for each document over a limit with `--profile`, and each launch repeated because of the load. Reports are kept in `evidence/` (`summary.md`, `report.json`, `launches/`), with their commit. "Before" and "after" use the same machine, arguments, campaign code and three launches.

**Load.** After `--max-wait-minutes` (30) the campaign launches even on a busy machine. A launch whose `loadBefore` in `report.json` is 20 % or more does not count and is repeated, with the same arguments, its document alone and `--launches 1`. The medians and the stop rule are then computed from the `launches/*.json` of the launches that count.

**One command for the baseline and for every step.** It runs on the `main` that holds part A, before any change (the baseline), then on the commit of each step that changes the code:

```text
just perf-campaign --document 500k,2m,diagrams
```

With no `--journey`, it measures every journey, so that the rule on slower journeys below has its figures. The "before" of a step is this command at the commit before it: the baseline for the first step that changes the code, the "after" of the previous step for the next one. The run at the last commit of the branch that changes `src/` is the final full run, compared with the baseline.

**Whether a step runs.** Step 7.1 always runs. Step 7.2 runs when `editModeToggle` or `blockOpen` misses its target at 500 kB or at 2 MB. Step 6 runs when `buttonToBox` or `firstContent` misses its target on `2m` or on `diagrams`, each with its own rows of the table. When only `firstContent` misses its target, step 6 is limited to reporting the figure and filing the follow-up change request: no profile, of `comment` or of `open`, and no code change. A skipped step is reported with the figures that justify it.

**Stop rule.** A step is done when both conditions hold on the document and journeys named in the step:

1. The pooled median drops by at least the margin of the step.
2. The slowest of the three "after" launch medians is below the fastest of the three "before" launch medians.

The Chief of Staff may adjust the margins once, after the baseline and before the first step. The report then gives both values. A step that misses its margin after its rounds is **reported, not merged as done**: its commits leave the branch, and the report gives the figure, its profile (`--profile`) and what would move it. If the margin is met but a target is still missed, the report says so with the figure. A follow-up change request is filed for each target of this part still missed.

A step also fails when another journey gets slower: its pooled median rises by more than 10 % and the launches do not overlap.

## 5. What changes

One pull request, one commit per step that changes the code, so that a step can be measured and withdrawn alone. Step 7.1 changes no code.

### Step 7.1. Explain the long toggle, before any change

The toggles of 13.9 and 32.2 s were measured before CR-600, which removed a page reload after a commit. They may be gone.

1. Read `editModeLeave` in the baseline: three launches on `2m`.
2. If no launch exceeds 1000 ms, run once more with `--launches 5 --document 2m --journey type`. If none exceeds it, the point is closed as not reproduced, with the eight figures.
3. Otherwise run this command, which makes 2 launches, one measured and one profiled:

   ```text
   just perf-campaign --document 2m --journey type --launches 1 --profile --profile-commits 3
   ```

   The campaign profiles `type` only when the measured launch puts one of that journey's medians over its limit: `editModeToggle`, `blockOpen` or `keyToCharacter` over 100 ms, or `commitToRender` over 500 ms. `editModeLeave` does not count for this.
   - **The profiled launch leaves edit mode in more than 1000 ms** (last value of `editModeToggle` in `launches/profile-2m.json`): name, from the profile, the function that holds the time, and write a test that fails on the current code for that cause.
   - **It stays at 1000 ms or less**: run the same command again, up to 3 profiled launches in all, and stop at the first one over 1000 ms.
   - **The third profiled launch still stays at 1000 ms or less, or `type` is not profiled**: the point is reported as "seen, not explained", with every `editModeLeave` measured, and `fix-edit-mode-toggle-14-to-32-s` keeps the profile as its first step. No cause is named and no test is written from a profile that does not show the delay.

This step ends there: the fix is not in this part. The profile, the name of the function, the test and its red output are kept in `evidence/`, and the Chief of Staff adds them to `fix-edit-mode-toggle-14-to-32-s`. The test is not committed on this branch, where it would keep `just check` red; the fix commits it.

### Step 7.2. Toggle and block open

Files: `src/page/features/editMode.ts` (`applyEditMode`, `openMappedEditor`), `tableRowMove.ts`, `listItemMove.ts`, `insertPoints.ts`, `blankLines.ts`, `blockEditor.ts`.

**Cause of `blockOpen`, before any change.** `openMappedEditor` and `openBlockEditor` call none of the four page-wide refreshes of `applyEditMode` (`tableRowMove.refresh`, `listItemMove.refresh`, `refreshInsertPoints`, `blankLines.refresh`). When `blockOpen` misses its target, the Driver first names its cause, in one of two ways: from a profile of `type` on the baseline commit, or by citing the code (file and line) that does the page-wide work. The profile command makes 2 launches; `500k` replaces `2m` when only the 500 kB target is missed:

```text
just perf-campaign --document 2m --journey type --launches 1 --profile
```

What changes:

- Entering or leaving edit mode writes the mode attribute and shows or hides the handles by CSS. With edit mode off, no handle is visible, focusable or exported.
- The handles that take no room (table handles, list handles, insert points) are built when their block comes near the viewport (the zone of `blockLayout.ts`), and stay until the block changes.
- Blank-line blocks take room: they are placed for the whole page at the toggle, as today, so that nothing moves while the reader scrolls.
- A keyboard user reaches the same handles in the same order as today. If a handle must exist for this, it is built for its block when the focus reaches it.
- Opening a block no longer does the page-wide work named above: it prepares the editor of that block only.

Counter, in Chromium: elements added or changed by a toggle and by a block open, in a document of 250 blocks and in one of 1,000 blocks: equal within 10 %. Blank-line blocks are left out of the count.
Keyboard, in Chromium: the list of handles reached by the Tab key across a document longer than three viewports equals the list recorded on the code before this step.
Margin on `2m`: at least **30 %** for each of `editModeToggle` and `blockOpen` that missed its target in the "before" run. One that met its target falls under the 10 % rule of section 4. Command: the one of section 4, before and after.
`editModeLeave` is reported for the "after" launches; it is not a condition of this step, because its fix is another change request.

### Step 6. Diagrams

#706 still draws every diagram in the end, so that an export, a print or a search is complete. This is the owner's decision (section 2), and this change keeps it. `studio:flush-diagrams` and `beforeprint` still draw everything at once.

**When only `firstContent` misses its target** (the study has 2003 ms on `2m`, for 2000), the Driver reports the figure and files the follow-up change request. The rest of this step, which is for `buttonToBox`, does not run.

**Profile first, before any change.** The campaign waits until every diagram is drawn before it clicks Comment. A pause in the drawing therefore cannot show in `buttonToBox` as it is measured today, and the cause of the slow compose box is not known. The step starts with this command on the baseline commit, which makes 2 launches:

```text
just perf-campaign --document diagrams --journey comment --launches 1 --profile
```

`comment` is profiled when `buttonToBox` is over 100 ms or `saveToHighlight` over 500 ms. The Driver names, from the profile, the function that holds the time between the click and the compose box.

**The change and its margin follow what the profile names.** The Driver reports the cause, the files to change and a margin for `buttonToBox` on `diagrams` (20 to 50 %, section 2). The Chief of Staff confirms them before any code is written. The owner is asked only if the change touches behaviour they can see. Command of the measure: the one of section 4, before and after.

If the change is a pause in the drawing of far diagrams (`src/page/modules/diagramQueue.ts`), it pauses while the reader uses the pointer or the keyboard and resumes after. An open editor or compose box alone does not hold the pause.

Whatever the change:

- Counter: a test that fails on the code before the step, for the cause the profile names. For a pause, in `test/page/modules/diagramQueue.test.ts`: no far diagram starts while the reader acts, and every diagram is drawn once the reader stops, with an editor or a compose box still open.
- `complete` does not rise by more than 10 %, on `500k`, `2m` and `diagrams`.

## 6. Rules

- **Order.** This part starts on a `main` that holds part A. It never runs at the same time as `restructure-requirements-pure-gfm-scope` (CR-101), which renumbers about 1,260 files, nor as one of the four `rewrite-requirement-texts-*` items chained after it: `rewrite-requirement-texts-under-the-new-` (part 1), `rewrite-requirement-texts-part-2-frontma`, `rewrite-requirement-texts-part-3-editing` and `rewrite-requirement-texts-part-4-workspa`.
- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. The requirements concerned are every requirement marked (`@implements_req`) in the six files of step 7.2, `SwRS-MDOKFSTUDIO-LIFE-119` (measured zone) and, if step 6 runs, `DIAG-009` (drawing of diagrams). Each is read against the new code and corrected where it differs. New requirements are made with `okfreq new`, `proposed`. New files get `@implements_req` and `@tests_req` markers at the code concerned. Then `just requirements-update` and an entry in `requirements/tiers/log.md`. If CR-101 (`restructure-requirements-pure-gfm-scope`) merged first, these identifiers are looked up in its renumbering.
- **Tests.** Each counter test fails on the code before its step; the red output is kept in `evidence/`. No existing test is weakened.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. Files stay at 800 lines in `src/` and 1500 in `test/`: `tableRowMove.ts` (739) and `blockEditor.ts` (693) have little room.
- **Changelog.** One `perf:` line, with the before and after figures of `just perf-campaign`, never those of a test.
- **Writing skill.** No rendered syntax changes, so `skills/` is not touched.

## 7. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | Baseline and choice of the steps | Campaign report on the `main` that holds part A, with a table "runs / skipped" |
| 2 | The long toggle | The eight figures of step 7.1; or the profile, the function it names and the test with its red output; or the figures of "seen, not explained" |
| 3 | Gain of each step | The cause named before the change (`blockOpen` in step 7.2, `buttonToBox` in step 6), with its profile or the code cited. Before and after reports, with the two conditions of the stop rule computed from `launches/*.json`, and the `loadBefore` of each launch that counts |
| 4 | Goal | The table of section 4 with a column "after", and the follow-up change request of each target still missed. A test in Chromium: with edit mode off, no handle is visible, focusable or exported |
| 5 | Same page as a full render, edit handles included | `test/page/editEqualityInChromium.test.ts` and `test/host-web/editEqualityInChromium.test.ts` (part A), green with edit mode on. They compare the handles after each block has been brought near the viewport, with the red output of one deliberate defect per step, not committed |
| 6 | Cost follows the view | The counter tests, red before and green after, and the keyboard test |
| 7 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan`, `just preflight`. No visual reference image changed |
| 8 | Real VS Code | `gh workflow run ci.yml --ref <branch> -f heavy=true` at the final head: integration, acceptance, stress and perf green, with the URL of the run |

### Hosts and settings

Each line is proven, not deduced from another.

| Case | VS Code | Web host |
| --- | --- | --- |
| Toggle and block open | counter and keyboard tests, equality test, campaign | `test/host-web/` equality test |
| Diagrams, built-in PlantUML engine (default) | `diagramQueue` test, equality test, campaign | `test/host-web/` equality test |
| Diagrams, PlantUML JAR engine | existing integration tests | not available in this host |

**What cannot be proven before a run.** The campaign figures need the owner's machine: no CI job measures these documents. The campaign does not measure the web host, which gets the equality only. The heavy jobs run only on dispatch.

## 8. Out of scope

- Leaving diagrams undrawn.
- The fix of the 14 to 32 s toggle (`fix-edit-mode-toggle-14-to-32-s`).
- The cost of an edit (part A) and comment actions (part B).
- A new CI job, or a change to the `perf` gate.
- The release and its notes.

## 9. Inbox items folded in

They are closed when this part ships, with a link to its pull request. If their step is skipped or misses its margin, they are closed with the figure that says why.

| Inbox item | Step |
| --- | --- |
| `open-a-block-and-toggle-edit-mode-under-` | 7.2 |
| `find-why-leaving-edit-mode-can-take-14-t` | 7.1 |
| `draw-diagrams-when-they-come-near-the-vi` | 6, mostly done by #706 |

## 10. Open questions

None.
