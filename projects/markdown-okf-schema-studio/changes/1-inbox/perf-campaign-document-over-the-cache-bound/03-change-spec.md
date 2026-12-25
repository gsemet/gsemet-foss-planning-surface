# Performance campaign: a document larger than the render cache bound

machine: a Windows machine with an unlocked screen, left idle, for real VS Code windows

Short name: `campaign-400`. Destination: running batch batch-16.

## Goal

`just perf-campaign` shows the time of a keystroke in a document of about 400 render chunks, so that a return of the slowdown on very large documents is seen in a real VS Code window.

The render caches had a fixed bound of 256 entries. Past it, each keystroke rendered the whole document: 2.2 to 4.0 s at 400 chunks, against 14 to 27 ms up to 200 chunks (measured on 2026-12-23, without a VS Code window). CR-687 (`render-caches-hold-beyond-256-chunks`) fixes this and proves it with tests and a one-time measure. The campaign cannot see it come back: its largest documents have 160 chunks.

Nothing changes for the user of the extension.

## Decisions

From `02-answers.md`:

1. One generated document of about 400 render chunks joins `just perf-campaign`, which reports the time of a keystroke on it.
2. It joins only if `just perf-campaign` and `just perf-kpi`, with no argument, still end in 45 minutes together, every launch finished and every KPI with a sample. Otherwise nothing is committed (see "If it does not fit"), once the fallback of decision 7 has been tried where it applies.
3. The new figure is a detailed figure of the campaign, not a KPI. A KPI needs a repeat margin measured by two campaigns.
4. The campaign never fails on a threshold, as today.
5. "Performance campaign" in `CONTRIBUTING.md` describes the new document.
6. The work starts after CR-687 is merged (`depends.json`). Before that, the figure would only show the known slowdown.
7. If the timed run shows that three launches of `chunks` do not fit in the 45 minutes but one does, `chunks` runs with one launch by default, and the two commands are timed again with that. The report and `CONTRIBUTING.md` then say that its figure comes from one launch. This fallback is used only on that measure, never chosen first. The other documents keep their three launches. If one launch does not fit either, "If it does not fit" applies as written.

The owner put this item in batch-16 (2026-12-25) and had no other question to answer. No spec critic is due.

## State on 2026-12-25 (`main` at `ac9561e8`)

Chunks of today's campaign documents, counted with `splitIntoRenderChunks` (`src/core/render/incrementalRender.ts`) on the main file without its frontmatter:

| Document | Chunks |
| --- | --- |
| `500k` | 40 |
| `diagrams` | 146 |
| `2m`, `nesting`, `comments` | 160 |
| `references` | not cut: rendered whole |

- With no argument, the campaign makes three launches of `2m` with the journeys `open`, `comment`, `type`, `live` and `thread`, in a budget of 38 minutes.
- On 2026-12-23, `just perf-campaign` took 24 min 36 s and 24 min 44 s, and each pair with `just perf-kpi` under 30 minutes. About 13 minutes of the 38 are left, waits for a quiet machine included.
- `runPerfCampaign` (`test/integration/perfCampaign.ts`) gives every document of a run the same journeys.

## What changes

### The document (`test/probe/perfComplexDocument.ts`)

- A new entry in `PERF_COMPLEX_DOCUMENTS`, named `chunks`, with a variant of its own.
- The renderer cuts it into about 400 chunks (380 to 420). It therefore has nothing that sends a whole document to the full render: no footnote, no table of contents marker, no reference the splitter cannot place.
- Its size stays near 2 MB, like the other large documents, so that the number of chunks is what sets it apart. A cut at a heading needs at least 60 lines since the last cut, and a chunk cannot end with a list, so its sections need more and shorter lines than those of the 2 MB mix.
- It has no diagram, include, image or comment thread.
- It keeps the "Livemarker paragraph." and "Commitmarker" lines and the "Probe" paragraphs, so that every journey still runs on it when it is named.
- The bytes are the same on every call, and the six existing documents keep theirs.
- The table and the text of the file's header describe it. The other comments that list the variants are updated (`test/integration/perfComplex.ts`).

### The default run (`test/integration/perfCampaign.ts`)

- With neither `--document` nor `--journey`, the campaign runs the `2m` launches as today, then the launches of `chunks` with the `live` journey only: the keystroke in the source editor, up to the change shown in the preview.
- `chunks` always comes last. The KPIs are measured as before, and if time runs short it is `chunks` that is cut or not run.
- It has the same number of launches as the other documents (`--launches`, 3 by default). One launch by default is a fallback, under the condition of "If three launches do not fit" only.
- The budget stays at 38 minutes. It is not raised to make room.
- `--document chunks` runs it by name, with every journey unless `--journey` is given. `--journey` alone still runs `500k` and `2m` only.
- The comments that say the default run measures the KPIs only are corrected.

### The report (`test/integration/perfCampaignReport.ts`)

- `summary.md` gets a "Document chunks" section, and `report.json` an entry under `documents`, through the code that writes the other documents.
- The figure is the existing "keystroke in source editor to preview" row. It shows today's 100 ms threshold for that figure, as information.
- `KPIS`, its limits and margins do not change, and neither does `schema`.

### Documentation

- `CONTRIBUTING.md`, "Performance campaign": the document and why it exists, the default run, the `--document` row of the argument table, and the default of `--journey`.
- `docs/how-we-test.md`, "Performance campaign", and the comment above `perf-campaign` in the `justfile`: corrected where they no longer describe the default run.
- `CHANGELOG.md`: one "Test-only:" line under `## Unreleased`, as for the first version of the campaign.

The commit type is `test`. No requirement changes: the campaign proves none and carries no okfreq marker.

### If three launches do not fit

The first timed run always uses three launches of `chunks`. The fallback applies only if that run shows a lack of time: the two commands exceed 45 minutes together, or the budget cuts a launch of `chunks` or leaves it no room. A launch that fails for another reason is not a lack of time, and does not lead to it. Then:

- `chunks` gets a default of one launch in `test/integration/perfCampaign.ts`. The other documents keep three, and a `--launches` given on the command line still sets the number for every document of the run;
- the two commands are timed again, with no argument, under the same conditions as the first time;
- if they fit, the document joins the campaign with one launch. The "Document chunks" section of `summary.md` shows it through its existing "1 launch(es)" text. `CONTRIBUTING.md` says that the figure comes from one launch and why, and its `--launches` row gives both defaults;
- if they do not fit, "If it does not fit" applies.

### If it does not fit

The measure decides, not an estimate. This section applies when the fallback above does not, or when its own timed run does not fit either. If the two commands exceed 45 minutes together, or a launch is cut, not run or failed, or a KPI has no sample:

- nothing is committed and no pull request is opened;
- the times and the missing launches of every timed run are written in this CR's folder;
- the item closes with that reason, and the one-time measure in the pull request of CR-687 stays the answer.

A run spoiled by something else, such as a locked screen, is made again and does not count.

### CR-685 shares the same time

CR-685 (`edit-mode-click-and-keys-without-page-sc`), also in batch-16, may add two figures to the campaign under the same 45-minute condition. It touches `perfComplex.ts`, `perfCampaignReport.ts` and the same section of `CONTRIBUTING.md`. If it is merged first, this change is rebased on it before the timed runs, so that the 45 minutes include its figures.

## Out of scope

- A new KPI, limit or repeat margin, and any change to the budget.
- `just perf-kpi`, `just ci-perf` and the CI jobs.
- The product code. The one exception is an export of the cache bound for the unit test below, if it is not exported after CR-687.
- The highlight cache (its bound is 400 code blocks): the document targets the render chunks. The tests of CR-687 cover that cache.
- Linux and macOS: the campaign is proven on Windows only.
- A new report in `docs/performance/`.

## Evidence

C1 to C8 apply if the document joins the campaign, and C10 too if it joins with one launch; C9 applies if it does not join.

- **C1**: a unit test in `test/build/perfComplexDocument.test.ts` cuts the generated `chunks` document with the product's `splitIntoRenderChunks` and finds 380 to 420 chunks, more than the bound read from the source and not a copied number. The test fails if the document is rendered whole.
- **C2**: the same file pins the bytes, counts and SHA-256 of `chunks`. The pinned values of the six existing documents do not change in the diff.
- **C3**: unit tests in `test/build/perfCampaign.test.ts` show that, with no argument, the launches are the three of `2m` with today's journeys, then the three of `chunks` (one under the fallback, see C10) with `live` only; that the KPIs are the same six, all on `2m`; and that a `chunks` figure over 100 ms leaves exit code 0. They fail on the code before this change.
- **C4**: unit tests show that `--document chunks` runs it alone, that `--journey` alone does not run it, and that a budget that ends during or before the `chunks` launches gives exit code 0, with those launches reported as cut or not run.
- **C5**: existing assertions change only where the default run now has more launches. The pull request names each one and says why.
- **C6**: real run. `just perf-campaign` then `just perf-kpi`, with no argument, on one commit and an idle machine. The pull request gives the commit, the start and end of each command, and their total: 45 minutes at most, compilation and waits included. Every launch finished, none was cut or left out, and every KPI has a sample. If the generator, the runner or the scenario changes afterwards, or the change is rebased on CR-685, the two commands run again.
- **C7**: the pull request gives the keystroke figure of `chunks` from that run (median, p95, samples) next to the one of `2m`. It also gives one launch of `just perf-campaign --document chunks --journey live --launches 1` with the product code from before CR-687, to show that the campaign sees the slowdown. That older code is used for the measure only and is not committed.
- **C8**: `CONTRIBUTING.md` describes the document, `just check` passes on the rebased head, and the CI of the pull request is green at that head.
- **C9**: this CR's folder holds, for each timed run, the start and end of the two commands, the launches cut, not run or failed, and the KPIs without a sample. No commit and no pull request exist for this item.
- **C10**: only if `chunks` has one launch by default. The pull request gives the timed run with three launches that did not fit (start and end of each command, total, launches cut or not run), then the run of C6 made with one. A unit test shows that, with no argument, the launches are the three of `2m` then one of `chunks`, and that `--launches 2` gives two of each. `summary.md` of the C6 run and `CONTRIBUTING.md` both say that the figure comes from one launch.

## Questions for the Chief of Staff

None.
