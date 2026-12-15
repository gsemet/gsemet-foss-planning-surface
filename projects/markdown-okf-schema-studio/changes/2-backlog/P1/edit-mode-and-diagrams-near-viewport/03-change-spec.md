# Change Specification: edit mode and diagrams cost what is near the view

Priority P1. In the backlog. **Runs after part A** (`make-every-edit-cost-follow-the-changed-`), on a `main` that holds it.

This is part C of three. Part A holds the measures, the equality tests and the cost of an edit. Part B (`comment-actions-do-not-render`) holds comment actions, and is independent of this one. Steps keep the numbers of the original request: 7 is edit mode, 6 is diagrams. Step 7 comes first.

## 1. Goal

On a large document, a writer turns edit mode on or off and opens a block without waiting for every block of the page, and a reader's action is not delayed by diagrams they cannot see.

- At 500 kB, the edit-mode toggle, the opening of a block and the compose box take 100 ms or less.
- At 2 MB, each of them takes at most half the study's figure.
- Turning edit mode off after several commits never takes more than one second, or its cause is known and fixed.
- The page, the handles and their keyboard order are the ones of today. Every diagram is still drawn in the end.

## 2. Decisions

| Source | Decision |
| --- | --- |
| Owner, 2026-12-12 | P1. Each step is checkable by a command, with no judgment left to the coder. An ordered series of change requests is accepted. It takes what CR-603 and CR-604 leave. |
| Owner, 2026-12-15 (mee-Q1) | It takes only what #706 (CR-613) leaves, on a `main` that holds it, each step measured before and after. |
| Owner, 2026-12-15 (mee-Q2) | The usual models. |
| Owner, 2026-12-15 (mee-Q3) | The related inbox items are folded in and closed when it ships (section 9). |
| Owner, 2026-12-15 | A spec critic, decided for the whole change. |
| Chief of Staff, 2026-12-15 | This part is its own change request, after part A. |
| Chief of Staff, 2026-12-15 | Target at 2 MB: half the study's figure, or the limit when that is higher. |
| Chief of Staff, 2026-12-15 | Stop rule: margins of 20 to 50 % by step, launches that do not overlap, margins adjusted once, after the baseline. |
| Chief of Staff, 2026-12-15 | Machine time is the owner's to give: the Driver asks through the Chief of Staff. |

## 3. What is done and what remains

Read at `ad9405e4` (head of #706, before CR-613 and part A merge). The first task of the Driver is to check this table on the `main` that holds part A.

| Subject | Already done | Remains |
| --- | --- | --- |
| Edit mode | CR-604: the hover restyle and the rebuild of table handles. The restyle named in the request is therefore done. | The toggle and the opening of a block still refresh every handle of the page. The toggles of 14 to 32 s are not explained. |
| Diagrams | #706: `src/page/modules/diagramQueue.ts` draws near the viewport first, then the others in short slices. | Nothing to write unless the figures say so (step 6). |
| Measured blocks | CR-603: `src/page/features/blockLayout.ts` measures only the blocks near the viewport. | Nothing to write. Step 7.2 reuses its zone. |

## 4. Figures and targets

| Journey (key in `report.json`) | Moved by | Limit | Study 500 kB | Study 2 MB | Target 500 kB | Target 2 MB |
| --- | --- | --- | --- | --- | --- | --- |
| Edit-mode toggle (`editModeToggle`) | step 7.2 | 100 | 176 | 695 | 100 | 347 |
| Block open (`blockOpen`) | step 7.2 | 100 | 230 | 1281 | 100 | 640 |
| Comment button to compose box (`buttonToBox`) | step 6 | 100 | 106 | 420 | 100 | 210 |
| First readable content (`firstContent`) | step 6 | 2000 | 1149 | 2003 | 2000 | 2000 |

Values are medians in milliseconds. `editModeLeave`, the toggle that leaves edit mode after three commits, is reported apart: no launch over 1000 ms. "Complete with every diagram" (`complete`: 2603 and 11122) has no limit: it is reported, with no target. `editModeLeave` and the option `--profile-commits` are added to the campaign by lot 0 of part A.

**Measure.** `just perf-campaign` opens real VS Code windows on the owner's Windows machine, unlocked and idle. It waits for a machine load under 20 % before each launch; `--no-quiet-wait` is never used. The Driver asks for the machine time through the Chief of Staff, before each campaign. The request counts every run: 9 launches for the baseline (three documents, three launches each), 9 after each step that changes the code, 9 more for each run repeated after another round, the 5 launches of step 7.1 when they are needed, and one launch for each document over a limit with `--profile`. Reports are kept in `evidence/` (`summary.md`, `report.json`, `launches/`), with their commit. "Before" and "after" use the same machine, arguments, campaign code and three launches.

**One command for the baseline and for every step.** It runs on the `main` that holds part A, before any change (the baseline), then on the commit of each step that changes the code:

```text
just perf-campaign --document 500k,2m,diagrams
```

With no `--journey`, it measures every journey, so that the rule on slower journeys below has its figures. The "before" of a step is this command at the commit before it: the baseline for the first step that changes the code, the "after" of the previous step for the next one. The run at the last commit of the branch that changes `src/` is the final full run, compared with the baseline.

**Whether a step runs.** Step 7.1 always runs. Step 7.2 runs when `editModeToggle` or `blockOpen` misses its target at 500 kB or at 2 MB. Step 6 runs when `buttonToBox` or `firstContent` misses its target on `2m` or on `diagrams`; the 2 MB targets apply to `diagrams`. A skipped step is reported with the figures that justify it.

**Stop rule.** A step is done when both conditions hold on the document and journeys named in the step:

1. The pooled median drops by at least the margin of the step.
2. The slowest of the three "after" launch medians is below the fastest of the three "before" launch medians.

The Chief of Staff may adjust the margins once, after the baseline and before the first step. The report then gives both values. A step that misses its margin after its rounds is **reported, not merged as done**: its commits leave the branch, and the report gives the figure, its profile (`--profile`) and what would move it. If the margin is met but a target is still missed, the report says so with the figure.

A step also fails when another journey gets slower: its pooled median rises by more than 10 % and the launches do not overlap.

## 5. What changes

One pull request, one commit per step, so that a step can be measured and withdrawn alone.

### Step 7.1. Explain the long toggle, before any change

The toggles of 13.9 and 32.2 s were measured before CR-600, which removed a page reload after a commit. They may be gone.

1. Read `editModeLeave` in the baseline: three launches on `2m`.
2. If no launch exceeds 1000 ms, run once more with `--launches 5 --document 2m --journey type`. If none exceeds it, the point is closed as not reproduced, with the eight figures.
3. Otherwise run `--profile --profile-commits 3` and name, from the profile, the function that holds the time. A test that fails on the current code reproduces the cause; the fix comes after it.

### Step 7.2. Toggle and block open

Files: `src/page/features/editMode.ts` (`applyEditMode`, `openMappedEditor`), `tableRowMove.ts`, `listItemMove.ts`, `insertPoints.ts`, `blankLines.ts`, `blockEditor.ts`.

- Entering or leaving edit mode writes the mode attribute and shows or hides the handles by CSS. The handles of a block are built when the block comes near the viewport (the zone of `blockLayout.ts`), and stay until the block changes.
- A keyboard user reaches the same handles in the same order as today. If a handle must exist for this, it is built for its block when the focus reaches it.
- Opening a block prepares the editor of that block only.

Counter, in Chromium: elements added or changed by a toggle and by a block open, in a document of 250 blocks and in one of 1,000 blocks: equal within 10 %.
Keyboard, in Chromium: the list of handles reached by the Tab key across a document longer than three viewports equals the list recorded on the code before this step.
Margins on `2m`: `editModeToggle` and `blockOpen`, at least **30 %** each. Command: the one of section 4, before and after.
Last condition: no `editModeLeave` over 1000 ms in the "after" launches.

### Step 6. Diagrams

#706 still draws every diagram in the end, so that an export, a print or a search is complete. This change keeps that.

File: `src/page/modules/diagramQueue.ts`. The only change is that the drawing of far diagrams pauses while the reader acts (pointer, key, open compose box or editor) and resumes after. `studio:flush-diagrams` and `beforeprint` still draw everything at once.

Counter: no far diagram starts between a click on Comment and the compose box, and every diagram is drawn once the reader stops (`test/page/modules/diagramQueue.test.ts`).
Margin: `buttonToBox` on `diagrams`, at least **30 %**. Command: the one of section 4, before and after.

## 6. Rules

- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. The behaviour that changes is in `SwRS-MDOKFSTUDIO-BLOCK-290` (block actions bar), `TABLE-127` (move handles kept by a patch), `LIFE-119` (measured zone) and, if step 6 runs, `DIAG-009` (drawing of diagrams). Each is read against the new code and corrected where it differs. New requirements are made with `okfreq new`, `proposed`. New files get `@implements_req` and `@tests_req` markers at the code concerned. Then `just requirements-update` and an entry in `requirements/tiers/log.md`. If CR-101 (`restructure-requirements-pure-gfm-scope`) merged first, these identifiers are looked up in its renumbering.
- **Tests.** Each counter test fails on the code before its step; the red output is kept in `evidence/`. No existing test is weakened.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. Files stay at 800 lines in `src/` and 1500 in `test/`: `tableRowMove.ts` (739) and `blockEditor.ts` (693) have little room.
- **Changelog.** One `perf:` line, with the before and after figures of `just perf-campaign`, never those of a test.
- **Writing skill.** No rendered syntax changes, so `skills/` is not touched.

## 7. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | Baseline and choice of the steps | Campaign report on the `main` that holds part A, with a table "runs / skipped" |
| 2 | The long toggle | The eight figures of step 7.1, or the profile, the function it names and the test that reproduces it |
| 3 | Gain of each step | Before and after reports, with the two conditions of the stop rule computed from `launches/*.json` |
| 4 | Goal | The table of section 4 with a column "after" |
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
