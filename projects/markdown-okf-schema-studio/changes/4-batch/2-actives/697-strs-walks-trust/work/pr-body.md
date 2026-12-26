## Summary

The published requirements site shows, for each path of a use case, which test walks it in a simulated environment ("Tested by") and which walks it on the real product ("Accepted by"). The trust use cases had no "Tested by" at all, and four of their paths had no "Accepted by". This change gives all nine paths both, and adds the walk bench that the other product areas will reuse. Nothing in the product changes.

## Deliverables

A walk goes through every step of a use case path. On the walk bench it runs against the Studio's real host logic and page in Chromium, with only the host's ports held in memory:

```mermaid
flowchart LR
  W[test/walks/trust.test.ts] -->|clicks, keys, edits| B[walk bench]
  B --> S[real session, render, sanitizer, page, policy]
  B --> M[files, clipboard, notices in memory]
  S --> C[built page in Chromium]
```

| Trust paths | Before | After |
| --- | --- | --- |
| With a "Tested by" test | 0 of 9 | 9 of 9 |
| With an "Accepted by" test | 5 of 9 | 9 of 9 |

The next areas add one walk file each; the `test:walks` script and the scope guards pick it up:

```text
npm run test:walks   ->  out/test/walks/*.test.js
```

## Changes

- Walk bench and the trust walks in `test/walks/`, run by a new `test:walks` script in the third part of the visual checks (`just ci-visual 3`). A pull request that changes only a walk or an acceptance fixture runs the visual jobs.
- The real VS Code window for the packaged extension now installs the VSIX with `--install-extension` instead of running it unpacked, and walks three more paths: the Studio's own texts, its entry in the Extensions view, and a document read with no network connection.
- A security test copies the tracked files, installs the pinned dependencies, packages the extension and reads the VSIX. Its helpers are shared with the existing built-package test.
- One requirement marker in the chart security policy test named the wrong scenario and now names the right one.
- Requirements, test documentation and the glossary describe the walk bench.

## Impacts

No visual change: tests, test infrastructure, requirements and documentation only. `just security`, part of `just check`, now also installs dependencies in a temporary copy and packages the extension, which takes under two minutes more on a developer machine.

## Blast radius

Grade: 2. No product code changes, but CI scripts and the shared real-window runner do, and the static jobs get slower. A plain `git revert` restores the previous checks.

## Test plan

- [ ] New or changed tests (they fail on the previous code): each walk on the bench failed under a temporary break of the product code, since reverted
- [ ] Requirements: no behaviour change; one delivery requirement, the markers and the requirements guidelines are updated
- [ ] Changelog: no user-facing change
- [ ] Local gates: `just check` passed
- [ ] Review
- [ ] CI green

## Autonomous decisions

- On the walk bench, the save key is handled by the bench itself, which reads the key binding the extension declares: in VS Code the binding, not the page, triggers the save.
- The bench maps Windows paths itself, so the product's in-memory host stays unchanged.

## Known gaps

- The last full run of the real VS Code jobs was at the commit before the final one; the final commit changes only a requirement marker comment in the installed-window test.
- The bench copies the wiring of the extension's activation, so a fault in that wiring does not fail a bench walk.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
