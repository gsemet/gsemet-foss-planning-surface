## Summary

A study measured where the extension is slow or heavy on very complex documents, but its report and its tools lived outside the repository. A later fix could not be measured before and after in the same way. This change keeps the dated report under `docs/performance/` and adds a manual command, `just perf-campaign`, that generates the same documents and replays the campaign.

## Deliverables

- The report of the campaign: `docs/performance/2026-12-11-performance-analysis.md`. It is not a page of the published site and is not in the extension package.
- A deterministic generator of very complex documents (many diagrams, nested blocks, length, many saved comments).
- `just perf-campaign`: real VS Code windows, manual, never in CI, and a figure over its threshold never fails it.

```mermaid
flowchart LR
  recipe["just perf-campaign"] --> orchestrator["perfCampaign.ts"]
  orchestrator --> launch["run-tests.js --campaign-only (real window)"]
  launch --> scenario["perfComplex.ts"]
  scenario --> generator["perfComplexDocument.ts"]
  orchestrator --> report["out/reports/perf-campaign/ (JSON, Markdown)"]
```

```sh
just perf-campaign                                      # the whole campaign, about one hour
just perf-campaign --document 500k --journey comment    # one subset, to compare before and after
just perf-campaign --document 500k --journey comment --profile  # adds CPU profile summaries
```

## Changes

- `test/probe/perfComplexDocument.ts` and `perfComplexMeasure.ts`: the generator and the measures of the study. The generator writes the same bytes as the study's.
- `test/integration/perfComplex.ts` (the real-window journeys), `perfCampaign.ts` (launches, choice of variants, exit code) and `perfCampaignReport.ts` (figures, thresholds, Markdown).
- A launch mode of the test runner that keeps its reports under `out/reports/perf-campaign/`, apart from those of the end-to-end and CI performance runs.
- The site builder renders no page from `docs/performance/` (new requirement SwRS-MDOKFSTUDIO-CORE-101).
- `.vscodeignore` keeps `docs/performance/` out of the VSIX, checked by the package contract test (SwRS-MDOKFSTUDIO-TRUST-092).
- `.secrets.baseline` marks five pinned test values (one stub commit SHA, four shortened SHA-256 digests of generated documents) as audited non-secrets for the security scan.
- Documentation: "Performance campaign" in `CONTRIBUTING.md`, a line in `AGENTS.md`, a row and a section in `docs/how-we-test.md`, a line in `CHANGELOG.md`.

The report is the study's text. Its only edits:

1. A line under the title with the campaign date, the full commit measured (`c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa`), the machine, versions, PlantUML engine and load.
2. The path of the document generator now points to `test/probe/perfComplexDocument.ts`.
3. The replay and aggregation instructions now point to `just perf-campaign` and `test/integration/perfCampaignReport.ts`.
4. The way to make the CPU profiles again is now `just perf-campaign --profile`.

## Impacts

No visual change: this adds test tooling and a document that the published site and the extension package leave out. The extension's code and behaviour do not change.

`just perf-campaign --document 500k --journey comment` on `c09fbf1`, three launches, exit 0 with two figures over their threshold. Its Markdown summary:

<details>
<summary>Summary written by the command</summary>

# Performance campaign

Commit `c09fbf1fa6d6c79b376f358b43f037a11214cc54`, started 2026-12-11T15:05:13.424Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 117.5 | 191.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1687.9 | 2735.2 | 15 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 379 | 106.7 | 48.7 | 15728 | 46160 | 916.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 30.1, renderer 17.7, gpu 2.4, main 1.6, code other 0.9, utility 0.7 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 56 | 204 | 9 | 21 |
| 500k-2 | 0 | 49 | 131 | 12 | 9 |
| 500k-3 | 0 | 51 | 21 | 31 | 10 |

</details>

## Blast radius

Grade: 1. Test tooling and documentation, plus a small exclusion in the site builder and one in the package; no change in `src/` or `.github/`. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The report is also left out of the extension package; the specification asked only for the site.
- One launch per document runs every journey. The study ran the editing journeys on the 2 MB document apart, so a comparison with its 2 MB editing figures is approximate.
- The command reads the machine load from Node and waits for a quiet machine, with a cap set by `--max-wait-minutes`.
- `--session-minutes` and `--rest-seconds` shorten the work session, to prove it in a short run.

## Known gaps

- The contributing guide links to the report, and the site's Contributing page therefore links to the report file on GitHub. The site renders no page from it.
- The command is proven on Windows only; Linux and macOS are untested.
- The whole one-hour campaign has not been replayed with this command. The choice of the single-kind documents (diagrams only, nesting only, comments only) is proven by unit tests only.
- The CPU profile option records hot-spot summaries, not raw traces.
- The report's row "admonition stacks" counts admonitions (36, and 144 at 2 MB), that is 12 and 48 stacks of three. The report text is left as it was.
- A search of the lines this change adds, for home paths, user names and email addresses, finds one kind of new hit: the owner field that the requirements tool writes into every requirement file, the new one included. The search:

```sh
git diff -U0 origin/main...HEAD | grep -E '^\+' | grep -nE '[A-Za-z]:[\\/]Users[\\/]|/home/[^/ ]+|/Users/[^/ ]+|[A-Za-z0-9]@[A-Za-z0-9-]+\.[A-Za-z]{2,}' | grep -v 'noreply@'
```

## Test plan

- [x] New or changed tests; the site and package exclusion tests fail without their change (at `c09fbf1`)
- [x] Requirements: SwRS-MDOKFSTUDIO-CORE-101 added, SwRS-MDOKFSTUDIO-TRUST-092 updated, markers in code and tests, `just requirements-update` leaves no diff at `c09fbf1`
- [x] Changelog: one line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `c09fbf1`: `just preflight` passed (on Windows: the static and security stages)
- [x] Review: approved at `c09fbf1`
- [x] CI green at `c09fbf1`
- [x] Verified at `c09fbf1`

## Internal references

- CR-593 performance-report-and-tools, from the study CR-592 performance-analysis.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
