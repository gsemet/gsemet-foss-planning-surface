# Change Specification: make comment actions not render the document

Priority P1. In the backlog. **Runs after part A** (`make-every-edit-cost-follow-the-changed-`), on a `main` that holds it.

This is part B of three. Part A holds the measures, the equality tests and the cost of an edit. Part C (`edit-mode-and-diagrams-near-viewport`) holds edit mode and diagrams, and is independent of this one.

## 1. Goal

A reviewer who saves a comment, replies, resolves, reopens or deletes on a large document sees the result at once, without waiting for a render of the document.

- At 500 kB, each of these five actions shows its result in 500 ms or less.
- At 2 MB, Save takes at most 2853 ms, half the study's figure, and the four others 500 ms or less.
- The page after the action is the page a full render gives.

## 2. Decisions

| Source | Decision |
| --- | --- |
| Owner, 2026-12-12 | P1. Each step is checkable by a command, with no judgment left to the coder. An ordered series of change requests is accepted. |
| Owner, 2026-12-15 (mee-Q1) | It takes only what #706 (CR-613) leaves, on a `main` that holds it, measured before and after. |
| Owner, 2026-12-15 (mee-Q2) | The usual models. |
| Owner, 2026-12-15 | A spec critic, decided for the whole change. |
| Chief of Staff, 2026-12-15 | This part is its own change request, after part A. |
| Chief of Staff, 2026-12-15 | Target at 2 MB: half the study's figure, or the limit when that is higher. |
| Chief of Staff, 2026-12-15 | Stop rule: margins of 20 to 50 % by step, launches that do not overlap, margins adjusted once, after the baseline. |
| Chief of Staff, 2026-12-15 | Machine time is the owner's to give: the Driver asks through the Chief of Staff. |
| Chief of Staff, 2026-12-15 | Limit for reply, resolve, reopen and delete: 500 ms, as for Save. |

## 3. What is done and what remains

Read at `ad9405e4` (head of #706, before CR-613 and part A merge). The first task of the Driver is to check these lines on the `main` that holds part A.

- **Done, by CR-602.** Create, reply, resolve, reopen and delete send only the thread data, documents with included files too. The request's statement that included files block this path is out of date.
- **Remains 1.** A creation renders the document when a `conf.py` enables MyST extensions: the check `enabledMystExtensionsFor` in `send()` of `src/session/features/threadChanges.ts`. This repository is in that case (`sphinx/conf.py`). CR-602 measured 4111 ms at 2 MB with that `conf.py` and 1578 ms without it.
- **Remains 2.** A diagnostic on or below the first changed line forces a render (`diagnosticsStay`, same file).

## 4. Figures and targets

| Journey (key in `report.json`) | Limit | Study 500 kB | Study 2 MB | Target 500 kB | Target 2 MB |
| --- | --- | --- | --- | --- | --- |
| Save to highlight (`saveToHighlight`) | 500 | 1605 | 5707 | 500 | 2853 |
| Reply, resolve, reopen, delete (journey `thread`) | 500 | not measured | not measured | 500 | 500 |

Values are medians in milliseconds. The journey `thread` is added to the campaign by lot 0 of part A.

**Measure.** `just perf-campaign` opens real VS Code windows on the owner's Windows machine, unlocked and idle. It waits for a machine load under 20 % before each launch; `--no-quiet-wait` is never used. The Driver asks for the machine time through the Chief of Staff, before each campaign. The request counts every run: 9 launches for "before" and 9 for "after" (three documents, three launches each), 9 more for each "after" run repeated after another round, and one launch for each document over a limit with `--profile`. Reports are kept in `evidence/` (`summary.md`, `report.json`, `launches/`), with their commit. "Before" and "after" use the same machine, arguments, campaign code and three launches.

**Before and after.** The same command runs twice: on the `main` that holds part A, before any change (the baseline, which is the "before"), and on the last commit of the branch that changes `src/` (the "after", which is also the final full run):

```text
just perf-campaign --document 500k,2m,comments
```

With no `--journey`, it measures every journey, so that the rule on slower journeys below has its figures.

**Whether the change runs.** Section 5 runs when `saveToHighlight` misses its target at 500 kB or at 2 MB in the baseline. Otherwise only the tests of section 5 that pass on the current code are added, and the report gives the figures that justify it. The code of reply, resolve, reopen and delete changes only if its own figure misses its limit.

**Stop rule.** The change is done when both conditions hold for `saveToHighlight` on `2m`:

1. The pooled median drops by at least **40 %**.
2. The slowest of the three "after" launch medians is below the fastest of the three "before" launch medians.

The Chief of Staff may adjust the margin once, after the baseline and before the first round. The report then gives both values. If the margin is missed after the rounds, the change is **reported, not merged as done**: the report gives the figure, its profile (`--profile`) and what would move it. If the margin is met but a target is still missed, the report says so with the figure.

The change also fails when another journey gets slower: its pooled median rises by more than 10 % and the launches do not overlap.

## 5. What changes

Files: `src/session/features/threadChanges.ts`, `src/core/comments/inFilePlacement.ts`, and the callers of `planNewThread` (`src/session/features/comments.ts`, `imageComments.ts`, `src/core/comments/inFileMove.ts`).

- The placement check of a new comment renders with what the shown page was rendered with: the MyST extensions of the `conf.py`, the included files and the source path. The check `enabledMystExtensionsFor` in `send()` is then removed, and a creation under such a `conf.py` is applied in place.
- The placement check no longer renders the whole document twice: both renders use the chunk cache of #706.
- `diagnosticsStay` no longer refuses a diagnostic on or below the first changed line. Its line is shifted with the text, in the status region of the page and in the Problems panel. A diagnostic **inside** the lines the action writes still renders.

These cases keep the render: a whole-list selection, a raw HTML table, the move of an orphan, a delete next to a list, quote or code block, a marker that touches list text, undo and redo, inline thread chips, a hidden panel, a refusal of the page.

### Tests

- **Counter**, in `test/session/threadChangeSession.test.ts`: renders per action are **0** for the five actions, with and without a `conf.py` that enables extensions, with a diagnostic above and below.
- **Equality**: `test/page/threadChangeInChromium.test.ts` gains the creation with extensions on and the shifted diagnostic. The document "Comments" of `test/page/editEqualityCorpus.ts` (part A) gains the five actions, so that `test/page/editEqualityInChromium.test.ts` and `test/host-web/editEqualityInChromium.test.ts` prove the same page as a full render in both hosts. Each case fails when the action rendered the document.
- **The Problems panel**: a session test checks that the line of a diagnostic below the new comment is the line a full render gives.

## 6. Rules

- **Requirements.** Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` first. The behaviour that changes is in `SwRS-MDOKFSTUDIO-REVIEW-257` (thread-only changes). It is read against the new code and corrected where it differs; the two removed cases become scenarios. New tests get `@tests_req` markers. Then `just requirements-update` and an entry in `requirements/tiers/log.md`. If CR-101 (`restructure-requirements-pure-gfm-scope`) merged first, the identifier is looked up in its renumbering.
- **Tests.** The counter test fails on the code before the change; the red output is kept in `evidence/`. No existing test is weakened.
- **Limits.** No maximum of `PERF_KPIS` (`test/shared/perfKpi.ts`) is raised. No dependency is added. Files stay at 800 lines in `src/` and 1500 in `test/`.
- **Changelog.** One `perf:` line, with the before and after figures of `just perf-campaign`, never those of a test.
- **Writing skill.** No rendered syntax changes, so `skills/` is not touched.

## 7. Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | Baseline | Campaign report on the `main` that holds part A |
| 2 | Gain | Before and after reports, with the two conditions of the stop rule computed from `launches/*.json` |
| 3 | Goal | The table of section 4 with a column "after" |
| 4 | No render | The counter test, red before and green after |
| 5 | Same page as a full render | The equality tests of section 5, green, with the red output of one deliberate defect, not committed |
| 6 | Nothing else moved | `just check`, `just requirements-lint`, `just security-scan`, `just preflight`. No visual reference image changed |
| 7 | Real VS Code | `gh workflow run ci.yml --ref <branch> -f heavy=true` at the final head: integration, acceptance, stress and perf green, with the URL of the run |

### Hosts and settings

Each line is proven, not deduced from another.

| Case | VS Code | Web host |
| --- | --- | --- |
| Comment actions, no `conf.py` | `threadChangeInChromium`, session test | `test/host-web/` equality test |
| Comment actions, `conf.py` with extensions | session test, campaign in this repository | `test/host-web/` equality test if this host reads a `conf.py`; otherwise the report says so, with the code that shows it |
| Comment actions, diagnostic below | `threadChangeInChromium`, session test | `test/host-web/` equality test |

**What cannot be proven before a run.** The campaign figures need the owner's machine: no CI job measures these documents. The campaign does not measure the web host, which gets the equality only. The heavy jobs run only on dispatch.

## 8. Out of scope

- The cases listed as "keep the render" in section 5.
- The cost of an edit (part A), edit mode and diagrams (part C).
- The time to open the compose box (`buttonToBox`), which is in part C.
- Storage of the threads in the file.
- A new CI job, or a change to the `perf` gate.
- The release and its notes.

No inbox item is folded into this part.
