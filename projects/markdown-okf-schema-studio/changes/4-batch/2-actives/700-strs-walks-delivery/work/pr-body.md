## Summary

The published requirements site showed no test under "Tested by" for any path of the seven delivery use cases, and several "Accepted by" tests skipped steps of their path. This adds walks that go through every step of those paths, so the site tells the truth about what is proven.

## Deliverables

| Use case path | Walk | Where it runs |
| --- | --- | --- |
| Install the writing skill and write Markdown | on the walk bench, and in real VS Code | `visual-3`, `acceptance (rendering-core)` (new shard) |
| Ship a version | scratch repository with a bare remote | `static`, `static-windows` |
| Find a use case and read it | on the built site | `viewer-graph` |
| Read an example and take the page's Markdown | social card step added | `viewer-graph` |
| Copilot canvas, five paths | the built plugin, loaded from a copy | `embed` |

One path is not marked yet: see Known gaps.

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

- New walks: `test/walks/delivery.test.ts`, `test/integration/acceptance/rendering-core.acceptance.ts`, `test/build/test_release_walk.py`, `test/embed/copilotCanvasWalks.test.ts`, and steps added to the two site browser tests.
- Shared helpers: the writing skill examples under `test/shared/`, a Copilot SDK stand-in under `test/embed/`; the walk bench takes binary files and records diagnostics.
- CI: `rendering-core` joins the acceptance matrix, `test:embed` builds the installable plugin, and the `embed` report artifact leaves that folder out.
- Requirements: missing SwRS scenario tests added, six markers that named the wrong scenario corrected, verification notes and testing documentation updated.

## Impacts

No visual change: only tests, CI and documentation change.

## Blast radius

Grade: 2. CI gains one acceptance shard and longer jobs; a plain revert restores the previous pipeline.

## Known gaps

- **UNVERIFIED:** The path "no notification by default, no loop" of the Copilot canvas is not marked as tested or accepted: the product accepts a reply to a thread the writer closed, which the path says it refuses. Its walk runs every other step and skips that one.
- The new `rendering-core` acceptance shard runs on pushes to `main` or on demand, not on pull requests.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green
