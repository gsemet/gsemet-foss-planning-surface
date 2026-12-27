## Summary

The published requirements site showed no test under "Tested by" for any path of the seven delivery use cases, and several "Accepted by" tests skipped steps of their path. This adds walks that go through every step of those paths, so the site tells the truth about what is proven.

One of those walks found a bug, fixed here: in the Copilot canvas, Copilot could still add a reply to a comment thread you had resolved. Such a reply is now refused with a message and the file is left as it was.

## Deliverables

| Use case path | Walk | Where it runs |
| --- | --- | --- |
| Install the writing skill and write Markdown | on the walk bench, and in real VS Code | `visual-3`, `acceptance (rendering-core)` (new shard) |
| Ship a version | scratch repository with a bare remote | `static`, `static-windows` |
| Find a use case and read it | on the built site | `viewer-graph` |
| Read an example and take the page's Markdown | social card step added | `viewer-graph` |
| Copilot canvas, six paths | the built plugin, loaded from a copy | `embed` |

```mermaid
flowchart LR
  P[packaged Copilot plugin] -->|copied, as an install does| E[extension.mjs]
  S[stand-in for Copilot's SDK] --> E
  E --> H[loopback server and page in Chromium]
```

What the walks put in place of GitHub, an agent host or Copilot App:

- the results of the GitHub jobs, and a bare repository as the remote (release walk);
- copying the plugin's files for the install (writing skill and canvas walks);
- a stand-in for Copilot's SDK (canvas walks).

## Changes

- Fix: the canvas `reply` action refuses a resolved thread (`src/node-services/copilotCanvas/document.ts`), with a unit test and a changelog line.
- New walks: `test/walks/delivery.test.ts`, `test/integration/acceptance/rendering-core.acceptance.ts`, `test/build/test_release_walk.py`, `test/embed/copilotCanvasWalks.test.ts`, and steps added to the two site browser tests.
- Shared helpers: the writing skill examples under `test/shared/`, a Copilot SDK stand-in under `test/embed/`; the shared walk harness (a page in Chromium over files in memory) takes binary files and records diagnostics.
- CI: `rendering-core` joins the acceptance matrix, `test:embed` builds the installable plugin, and the `embed` report artifact leaves that folder out.
- Requirements: missing tests of requirement scenarios added, six markers that named the wrong scenario corrected, verification notes and testing documentation updated.

## Impacts

No visual change. Copilot's reply to a resolved thread is now refused in the canvas; everything else is tests, CI and documentation.

## Blast radius

Grade: 2. One refusal added to the canvas, one CI acceptance shard and more tests in existing jobs; a plain revert restores the previous behaviour and pipeline.

## Human decisions

- The bug in the canvas reply is fixed in this pull request, although it was planned to change tests only.
- One test counts as both "Tested by" and "Accepted by" for the release, the published site, the specification page and the canvas, because it runs on the product itself.
- The release test supplies the results of the GitHub jobs; the shipped workflow conditions and scripts decide whether to tag.
- Copying the plugin's files stands for the install, and a stand-in replaces Copilot's SDK, for the writing skill and canvas paths only.

## Autonomous decisions

- Asking again for a reply already saved on a thread you have since resolved returns that reply and writes nothing, rather than refusing.

## Known gaps

- The new `rendering-core` acceptance shard runs on pushes to `main` or on demand, not on pull requests.
- A program that resolves a thread in the milliseconds between Copilot's read and write of the file could still get the reply merged into it. Saves made through the canvas are serialized. Not tested.

<details>
<summary>Every step of every path, and the assertion that proves it</summary>

| Path | Step | Assertion |
| --- | --- | --- |
| Writing skill | install the plugin | the marketplace lists it; its `skills/` is copied to a temporary folder |
| Writing skill | read the skill | complete examples are read from the installed copy only, more than none |
| Writing skill | write Markdown the Studio renders | each example (28 today) is shown with no failure, something on the page and no problem listed |
| Release | set a version | the manifests carry it; missing or mismatched notes are refused |
| Release | green heavy run | each red job runs the refusal step only and leaves no tag; all green tags the version commit on the remote |
| Release | release notes | the tag is verified and the notes are prepared with picture links and assets; a tag without notes fails |
| Published site | open it | the header link leads to the chain drawing and four figures |
| Published site | pick an area | the listed use cases equal the requirement files; search finds the use case |
| Published site | read a use case | its map is drawn and its states equal the numbered steps |
| Published site | read a behaviour | rule, scenarios and test files are shown; retired ones are hidden, then shown |
| Collaborative Flavored Markdown (CFM) specification | open it | four addresses; the Markdown twin is equal byte for byte; the earlier version is kept |
| CFM specification | read an example | the example beside its rendering, its own link, pictures loaded |
| CFM specification | share the page | copy raw text, download the Markdown, social card title and picture |
| Canvas, open a file | the plugin ships the canvas | the installed folder loads its own `host.cjs`; the VSIX list holds none of its files |
| Canvas, open a file | the agent opens a file | image, include, diagram, properties with a schema error, theme; a block edit reaches the file |
| Canvas, refusals | unsafe path or panel in use | five refusals, nothing written |
| Canvas, refusals | the runtime fails to start | startup error shown; the status action says it failed |
| Canvas, edit | the writer edits | the file is written and a recovery copy kept |
| Canvas, edit | another program saves | the page shows the new text and diagram |
| Canvas, competing save | a competing save lands | saving pauses, the other version stays on disk, the draft can be downloaded |
| Canvas, competing save | reload | the version on disk is shown |
| Canvas, notify | turn notifications on and comment | one message, identifiers only |
| Canvas, notify | the agent reads and replies | the reply shows in the same open thread, signed Copilot; a repeat adds nothing |
| Canvas, silence | notifications off, reload | nothing is sent while off; one message when on; reload, save and reply send no other |
| Canvas, silence | refused replies | an unknown thread is refused; after the writer resolves a thread, a reply to it is refused, the file is unchanged and nothing is sent |

</details>

<details>
<summary>Each walk fails when its path is broken (temporary breaks, not committed)</summary>

| Walk | Break | What failed |
| --- | --- | --- |
| Writing skill | a broken Mermaid example added to the installed copy | the page shows a failure |
| Release | the tag condition ignores the performance job | a red performance run took the tag step |
| Published site | the path map's class renamed | "the map of the use case is drawn" |
| CFM specification | the social card title tag renamed | waiting for that tag times out |
| Canvas, open a file | the server reads another file for the include | the included paragraph never appears |
| Canvas, refusals | the panel reuse check disabled | the expected refusal is missing |
| Canvas, edit | the recovery folder renamed | the folder is not found |
| Canvas, competing save | the competing save overwritten | "Automatic saving is paused" never appears |
| Canvas, notify | the reply author renamed | no reply signed Copilot |
| Canvas, silence | the notification switch ignored | a message is sent while notifications are off |
| Canvas, silence | the refusal of a resolved thread removed | the expected refusal is missing |

</details>

<details>
<summary>Test markers corrected</summary>

Six markers named a scenario their test does not prove:

| Test | Correction |
| --- | --- |
| `checkUseCaseDiagrams.test.ts`, "a state named state is reported" | moved to the scenario it proves |
| same file, "every failure is reported" | removed: no passing bundle in the test |
| same file, "boundary: no section, no fence" | removed: no broken fence in the test |
| same file, "the reported line skips the comment and directive lines" | removed: no case without a diagram |
| `siteTheme.test.ts`, "the main page stylesheet uses the site tokens" | moved to the scenario it proves |
| `requirementsSite/chunks.test.ts`, "the stylesheet the pages load has the cream tokens" | moved to the scenario it proves |

</details>

<details>
<summary>Where the former canvas assertions are now</summary>

| Former test | Assertions now in |
| --- | --- |
| Edits a workspace file, Copilot replies | open-a-file walk (frame, notifications, image, theme, block edit, screenshot), edit walk (stale poll), notify walk (comment, message, reply, no loop) |
| Refreshes external changes, keeps conflicting ones | edit walk (external saves) and competing-save walk (pause, draft, reload) |
| Missing preview runtime | refusals walk (startup failure) |

The behaviour-level tests stay in `test/embed/copilotCanvas.test.ts`.

</details>

<details>
<summary>CI time and artifact size, before and after</summary>

Before: `main` at 9bdf633 ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52079187726)). After: this pull request at 788afd9 ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52094090274)). Times in seconds, one run each.

| Job | Before | After |
| --- | --- | --- |
| `visual` | 387 | 376 |
| `visual-3` | 291 | 280 |
| `static` | 331 | 242 |
| `static-windows` | 401 | 298 |
| `viewer-graph` | 338 | 370 |
| `embed` | 155 | 157 |
| `embed` report artifact (bytes) | 11,853,707 | 11,867,548 |

The new `acceptance (rendering-core)` shard took 105 s in the [full run on this branch](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52094088039) at 788afd9, which passed with the integration, acceptance, stress and performance jobs.

The release walk prints, in both `static` jobs' reports, the refused tag for each of the four red heavy jobs, then the tag on the version commit.

</details>

## Test plan

- [x] New or changed tests: each walk fails when its path is broken (table above), and the new unit test of the reply failed before the fix
- [x] Requirements: markers in code and tests, verification notes of the requirements updated, `just requirements-update`
- [x] Changelog: one `fix:` line under `## Unreleased` for the canvas reply
- [x] Local gates: `just check` passed on the content of 788afd9
- [x] Review: passed at 788afd9
- [x] CI green at 788afd9, full run included
