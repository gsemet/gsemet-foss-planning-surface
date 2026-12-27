## Summary

The published requirements site showed no test under "Tested by" for any path of the ten workspace use cases, and almost none under "Accepted by". This adds walks that go through every step of those paths, so the site tells the truth about what is proven. It also gives a test to every workspace scenario that no test marked. The product does not change.

## Deliverables

| Column | Where the walks run |
| --- | --- |
| "Tested by", 20 paths | the real host code of the Studio over an in-memory VS Code window, with the built page in Chromium (`visual-3`) |
| "Tested by", finding a Studio setting | a test reading the manifest of the packaged VSIX (`static`, `static-windows`) |
| "Accepted by" | real VS Code, in a new `lifecycle-sync` acceptance shard and in completed integration tests |

```mermaid
flowchart LR
  T[walk] -->|acts as a user| W[VS Code window in memory]
  W --> H[real extension, host and session code]
  H --> P[built page in Chromium]
```

## Changes

- New walk bench window `test/walks/vscodeWindow.ts`, the page server it shares with the existing bench, and `test/walks/workspace.test.ts`.
- New `test/integration/acceptance/lifecycle-sync.acceptance.ts`; existing integration tests completed.
- A test of the packaged manifest's settings in `test/security/installAndPackage.test.ts`.
- Scenario tests added or marked, and markers that named the wrong scenario corrected.
- CI: `lifecycle-sync` joins the acceptance matrix; the visual scope now holds `src/extension.ts`, `src/host-vscode/` and `test/host/`.

## Impacts

No visual change and no behaviour change. A pull request that changes only the extension host now also runs the visual and equality jobs.

## Blast radius

Grade: 2. Tests, CI wiring and requirement notes; a plain revert restores the previous pipeline.

## Human decisions

- Finding a Studio setting is "Tested by" a test that reads the packaged manifest, an exception limited to that path.
- A walk may run over a simulated VS Code window; only VS Code is simulated.

## Known gaps

- Bringing a preview back after a window reload has no "Accepted by" yet.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: no user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green
