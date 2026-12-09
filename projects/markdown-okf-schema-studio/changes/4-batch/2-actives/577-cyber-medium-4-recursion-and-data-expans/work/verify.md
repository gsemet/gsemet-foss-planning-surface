# Verification of CR-577, first round

Head: dec000d7867e85d11efb913cdf3044130bd49735
Base: 0269b5f0cf3ebc67e7bfa0f1f4d08aade4942fbd (origin/main), a detached worktree of mine, removed after the run (its `node_modules` was a junction to the CR worktree's, removed first).
Scripts and raw output: `work/verifier/` (`render-compare.mjs`, `chart-draw.mjs`, `defects.mjs`, `perf.mjs`) and `work/verifier/evidence/`. Home folder name scrubbed from the evidence. The CR worktree was not touched (`git status` clean at the head).

Every claim below is judged at dec000d7 unless it says base.

## 1. New tests exist, pass at the head, fail at the base (spec Evidence 1)

- Files changed by the branch under `test/`: chartData.test.ts, contextTagDepth.test.ts (new), svgSanitizer.test.ts, trustReq.pageBuild.requirements.test.ts (`git diff --name-only origin/main...HEAD -- test`).
- Head (`tsc -p .` then `node --import ./scripts/register-myst-patches.mjs --test` on the four compiled files): 46 tests, 46 pass, 0 fail (`evidence/new-tests-at-head.txt`).
- Base with the head's four test files copied in: `chartData.test.js` hangs (killed at my 500 s timeout: the `{ timeout: 10_000 }` option cannot interrupt a synchronous loop), `contextTagDepth.test.js` fails, `a picture of 20,000 nested groups returns a tree cut at 256 levels` fails, `trustReq.pageBuild.requirements.test.js` fails (4 failures, 28 pass among the 32 that reported; `evidence/new-tests-at-base.txt`).
- Not a spec gap but a remark: because a hung chartData test cannot time out in-process, a regression there blocks the suite instead of failing it, in spite of the `{ timeout }` the spec asked for.
- `just check` / `just preflight` are not mine: the Driver's `before push at dec000d7: just check: pass` note, and `gh pr checks 656` at the head: checks, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; acceptance, integration, perf, stress, gallery, pages, release, release-check, tag-release skipping (a PR runs only the simulated jobs). I did not run `just check`.

## 2. Same page before and after (Evidence 2): PROVEN on the documents below

Real flow `renderPreviewDocument` then `buildPreviewWebviewHtml` (`render-compare.mjs`, esbuild bundle of each commit's `src/`, the MyST patch plugin, trusted workspace, builtin PlantUML), page nonce replaced by `NONCE`, the commit's root path replaced by `<ROOT>`, diagnostics of both steps compared as well. Files rendered from each commit, not copied. Base and head outputs byte-identical (html and diagnostics) for:

- SVG fences nested 10, 254, 255, 300 deep (and 2,000 / 20,000 deep at the head only, see 4).
- Context tags `<ctx-x>` nested 3, 50, 254, 255, 256 deep in one block (warnings included: two `truncated-depth` at 254 to 256, as at the base).
- YAML chart with a non-looping anchor (`base: &b {mark: bar}` / `layer: [*b, *b]`), a JSON chart with a CSV, a JSON and a `{values}` file, a YAML chart with two data urls, a chart with inline `values` holding `data: {url}`, a chart whose file is missing (same warning "Chart data file not found: nope.csv."), a `vega` chart, `![](x.vl.json)` images (output, bars, broken).
- Repository fixtures: `docs/user/charts.md`, `README.md` (identical once the two worktree names are equal: the only byte difference was the worktree folder name in `file:` paths), and nine repository SVG files as `svg` fences (harbour-light, release-steps, test-levels, logo, favicon, depot-graph, fleet-loop, markdown-logo, trust-security diagram).
- A raw `<table>` block (plain, nested in `<div>`, and in `<ctx-x>`) plus a table-free nested `<div>` block: identical (this covers the change to `normalizeRawHtmlTable`, `containsRawTable`, `countRawTables`, see the PR body remark in section 7).
- An svg with a `<script>` and an `id`/`url(#…)` reference at depth 150: identical page and identical warning "The preview removed from the SVG: <script>."

Gap: the chart data of a page is inlined and drawn in the webview, so the host page compared above does not exercise `inlineChartFiles`; see 3 and `rows-output.txt` for the direct calls.

## 3. The single-loop chart, recorded (Evidence 3)

Host page (`render-compare.mjs`, `evidence/{base,head}-loop-*`) and page code (`chart-draw.mjs`: `parseChartSource`, `chartDataUrls`, then `drawChart("vega-lite", …)` with `d.csv` supplied as the host would at the base; `evidence/chart-draw-output.txt`).

| Spec | Base 0269b5f0 | Head dec000d7 |
| --- | --- | --- |
| `a: &a\n  b: *a\n` (single loop, nothing else) | `parseChartSource` ok:true; the figure draw rejects with `Converting circular structure to JSON`; host page renders | `parseChartSource` ok:false: "A chart specification cannot contain itself: a YAML alias points back into its own anchor."; no data url read; the page shows it with the Chart source section (the message is thrown by `chartRuntime`, `src/page/modules/vegaView.ts`) |
| `a: &a {b: *a}` (flow form) | same as above (`Converting circular structure to JSON`) | the same message |
| `a: &a\n  b: *a\ndata: {url: d.csv}\nmark: bar\n` | ok:true, `chartDataUrls` = `["d.csv"]`, the host reads `d.csv` (page 72 chars longer), and `drawChart` DRAWS A CHART (svg of 699 chars) | the same message, host page without the data file, no chart |
| `a: &a {b: *a}` with `data: {url: d.csv}` and `mark: bar` | same: draws a chart | the same message |
| `a: &a {b: *a, c: *a}` (several aliases) | `chartDataUrls` and the render do not return within 15 s / 20 s | the same message, returns at once |

So at the base a single loop beside a valid chart (the loop sitting in an unused key) DRAWS a correct chart; the head now refuses it. That is the change the owner accepted in cyber-medium-4-Q5, but it is a chart that drew correctly today, which the PR body's Impacts item 1 and Deliverables row do not say (see section 7).

Direct check of "Data stays data" (Q3), `inlineChartFiles`, `evidence/rows-output.txt`:
- Rows file with `data: {url: "other.json"}` the chart did not read: base throws `Chart data file other.json was not read by the preview.`; head returns the rows as written.
- Rows file with `data: {url: "o.json"}` that the chart also read: base rewrites the row field with `o.json`'s contents; head keeps `{"url":"o.json"}`.
- Author-written inline `values` holding `data: {url: "o.json"}`: identical at base and head (still inlined).

## 4. No hang or crash (Evidence 4): PROVEN

`defects.mjs`, one case per process, `timeout 10` (`evidence/defects-output.txt`, `extra-base-output.txt`, `extra-output.txt` head half).

| Case | Base | Head |
| --- | --- | --- |
| `parseChartSource("a: &a\n  b: *a\n  c: *a\n")` | ok:true, `spec.a.b === spec.a` | ok:false, the new message (7 ms) |
| `chartDataUrls` on a cyclic spec (hand built; with 2 and 4 back references) | no return in 10 s | `["x.csv"]` in 0 to 1 ms |
| `inlineChartFiles` with the self-naming `a.json` | no return in 10 s | returns in 1 ms |
| `sanitizeSvg` 1,000 / 2,000 / 20,000 nested `<g>` | returns / `RangeError` / `RangeError` | returns / returns / returns (14, 19, 73 ms) |
| `repairGroupedContextTagHtml` 10 / 1,000 / 2,000 / 4,000 / 20,000 | 10 parses 50 ms / 1,000 parses 1.6 s / 2,000 parses 3.4 s / `RangeError` after 8.8 s / no return in 10 s | 10 / 256 / 256 / 256 / 256 parses; 0.05 s, 0.5 s, 0.9 s, 1.5 s, 8.0 s |
| Real flow, 2,000 and 20,000 nested svg | `Maximum call stack size exceeded` (document fails) | renders, 2741-char page, one `truncated-depth` warning (identical for both depths) |
| Real flow, 4,000 nested context tags | `Maximum call stack size exceeded` after 7.2 s | renders in 2.5 s, page with the depth marker and two `truncated-depth` warnings |

All head cases for the spec's defects (4,000-deep tags 1.5 s, others under 0.1 s) return well inside 10 s together. The 20,000-deep tag block takes 8.0 s at the head (outside the spec's list; the spec says the worst case is 257 parses, a 20,000-level block of 2 lines each is about 280 KB).

Host side of the self-naming `a.json`: the host page itself returned at the base too (inlining is done in the webview), so the hang is the page's, as the spec says ("the page hangs").

## 5. No performance cost (Evidence 5): NOT SHOWN AS A STRICT 10 % BOUND, no regression seen

`perf.mjs`: `parseChartSource`, median of 20 runs after 3 warm-ups, base then head, 3 rounds (`evidence/perf-output.txt`). The machine was loaded by other worktrees: medians swing by 2x between rounds for the same code.

| Input | Base medians (ms), 3 rounds | Head medians (ms), 3 rounds |
| --- | --- | --- |
| largest chart fixture in the repo (422 B, `output.vl.json`; no larger chart fixture exists) | 0.665, 0.591, 0.687 | 0.731, 0.708, 0.600 |
| synthetic 1 MiB JSON spec (`data.values`) | 1783, 788, 762 | 1320, 842, 562 |
| 441 KB JSON spec, 4,000 layers | 471, 250, 182 | 445, 250, 240 |
| 1 MiB YAML spec with anchor/alias and rows | 2046, 1083, 769 | 1186, 1078, 975 |

No consistent slowdown larger than the noise (head faster in 6 of 12 pairs, slower in 6; the tiny fixture is 0.65 ms against 0.68 ms on average, +5 % of a sub-millisecond figure). I cannot certify "at most 10 %" on this host; the claim is the walk is linear, as in the code. `just perf-kpi` was not run (real VS Code windows) and the CI `perf` job is skipped for a PR: GAP, no KPI figure claimed.

## 6. Other spec items seen in the diff

- `git diff --name-only origin/main...HEAD` lists, besides spec files, `src/core/render/mystNode.ts` and `src/core/render/mystTables.ts`: `containsRawTable` and `countRawTables` made iterative and `normalizeRawHtmlTable` returns early when the value has no `<table` (case-insensitive). The spec did not list them; the Driver's note says a pre-push failure required it. Page output unchanged on my raw-table cases (section 2).
- `MAX_SANITIZER_DEPTH` is exported once from `svgSanitizer.ts` and imported by `html-sanitizer.ts` (diff of `html-sanitizer.ts`).
- CHANGELOG line present with `PR #656`; `requirements/tiers/log.md` entry present (one heading, no duplicate); SwRS DIAG-121 S6, DIAG-122 S5, DIAG-125 S4, MYST-013 S8 present (`git diff --stat`: 4 SwRS files, 14 to 17 lines each).
- Long gate: none run by me; the facts say none is configured in chantier.yaml (steering session decides).

## 7. PR body claims (https://github.com/gsemet/markdown-okf-schema-studio/pull/656, `work/pr-body.md`)

- Summary: PROVEN (section 4: the RangeError at about 2,000 `<g>`, the hanging alias spec, the self-naming file, the quadratic then overflowing context tags).
- Deliverables, rows 1, 3, 4: PROVEN (4 and 3). Row 3 "rows are given to the chart as written": proven by direct `inlineChartFiles` calls.
- Deliverables, row 2 "(or, for a single loop, whatever the walk reached at depth 64)": too vague, proven reading is in section 3.
  Wording: "accepted, then the host hangs; for a single loop, the figure either failed with `Converting circular structure to JSON` or, when the loop sat beside an otherwise valid chart, was drawn".
- Changes bullets for chartData, chartInline, svgSanitizer, mystContextTags: PROVEN against the diff. The list omits `mystNode.ts` and `mystTables.ts`.
  Wording: add "`src/core/render/mystNode.ts`, `mystTables.ts`: the raw-table helpers walk iteratively, and a raw block without `<table` skips the table parse (no output change on the cases I rendered)."
- Impacts "Same page before and after for every document that renders today": PROVEN on the documents of section 2, not on every document. Wording: "Same page for the documents compared byte for byte (nesting, charts with data files, the repository's fixtures), with three owner-accepted changes". Change 1 is understated: "A chart spec with a single alias into its own anchor now shows the message" must add "including a chart that drew correctly before when the loop sat beside a valid spec" (section 3). Changes 2 and 3 are PROVEN in sections 3 (rows) and by the head's tests of Markdown below level 256 (contextTagDepth.test.ts passes; I did not render the outline/label/include case at the base).
- "No screenshot: no visual change for a document that renders today": UNVERIFIED for the single-loop chart that drew at the base (it now shows a message). No image was captured by me.
- Test plan: "New or changed tests (they fail on the previous code)": PROVEN (section 1). "CI green": PROVEN at the head for the jobs a PR runs. "Local gates: `just check` passes at 3d45b56": the head is dec000d7, whose own note says `before push at dec000d7: just check: pass`; the line is stale, not wrong.
- Blast radius grade 2 and "revert is a plain git revert": not examined (judgment of the Driver).

## Verdict

The five defects are fixed and every document I compared renders the same, and no check failed. NOT VERIFIED is not warranted by a behaviour defect. The unproven or inexact points are the PR body's wording (Impacts item 1 and the Deliverables single-loop cell) and the performance bound (noisy host, KPI jobs skipped); neither is a failure of the code to meet its spec. Recorded as gaps, not failures.

VERIFIED
