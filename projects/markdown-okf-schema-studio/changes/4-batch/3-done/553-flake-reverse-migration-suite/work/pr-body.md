## Summary

The real-window test of the settings migration (the one that moves the retired "open Markdown files
in Studio" setting to VS Code's `workbench.editorAssociations`) once failed on CI with no code
change behind it. The cause, reproduced locally, is in the test: it watched the file text, and could
read the `.code-workspace` file while VS Code was saving it. An empty file holds no retired key, so
the test went on too early. The extension did not lose any setting.

## Deliverables

The test now waits for the state VS Code reports, then checks the parsed files:

```mermaid
sequenceDiagram
  participant T as Test
  participant V as VS Code
  participant F as Settings files
  T->>V: activate the extension (migration runs on its own)
  Note over T,F: before: poll the file text until the retired key is gone (an empty file passed)
  V->>F: save (the workspace file is truncated, then written)
  V-->>T: configuration changed
  T->>V: inspect both scopes: association present, retired settings gone
  T->>F: read each file whole and parse it: same end state
```

The stress job can also repeat this window on demand, each round a fresh VS Code launch:

| Run | Migration window |
|---|---|
| Default stress run | not repeated (unchanged) |
| `stress_scenarios=reverse-migration` | `stress_repeat` fresh launches in `stress (1)`, stopping at the first red round |

## Changes

- The readiness wait listens to configuration changes and ends only on the full end state in both the
  user and the workspace scope; the files on disk must then parse and hold the same state, within the
  same 30 second bound.
- On-demand `reverse-migration` stress rounds. Each round keeps the launch deadline of the
  integration job; no timeout or threshold is raised.
- A failed wait or assertion prints both settings files, the values VS Code holds and whether the
  expected state arrives shortly after.
- The CI guidelines state that these launches are an exception to the stress job's one-window and
  computed-deadline rules. This edits a project rule and takes effect with the merge of this PR.
- No change in `src/`.

## Impacts

No visual change: tests, CI and contributor documentation only.

## Blast radius

Grade: 1. Test and CI code only; a plain revert restores the previous behaviour.

## Test plan

The runs below that name 080168c are from before this change was stacked on two other test
changes. That rebase had no conflict and left the patch unchanged; the pull request checks are
green at 0cbf126, its head after the rebase. The real VS Code window runs were not repeated there.

- [x] New or changed tests: build tests for the stress plan, the runner launches, the launch deadline
      and the parsed-file check; the migration test itself (run by the gates and CI below, at 080168c)
- [x] Requirements: verification note of the migration requirement; `just requirements-update` before
      the rebase onto the current `main`, `just requirements-lint` at 080168c
- [x] Changelog: no user-facing change
- [x] Local gates: at 080168c, `just preflight` (static and security stages on Windows; unit 6044
      passed, 4 skipped; security 116; release tests 622). On Windows, before the rebase: 60 of 60
      fresh launches of the migration window. Before the fix: the old wait failed at round 29 of 30
- [x] Review: the change approved before the rebase onto the current `main`; the conflict resolution
      of that rebase approved at 080168c
- [x] CI green at 080168c:
      - pull request checks (run 47953068411);
      - heavy run with `stress_scenarios=reverse-migration`, `stress_repeat=30` (run 47953100897):
        `stress (1)` passed rounds 1 to 30 of 30; in all 30 the files already held the end state
        when VS Code reported it;
      - heavy run with default inputs (run 47953114833): `integration (3)`, which launches the
        migration window, is green, and no migration round ran in the stress shards

## Autonomous decisions

- All on-demand rounds run in `stress (1)`, not split over the two shards: it had the most headroom
  (7 min 23 s against 9 min 15 s on a recent default run, and one launch takes under 10 seconds).
- The repetition is on demand only, never part of the default stress run.
- The failure was reproduced locally on Windows with the old wait; it was not also reproduced on
  Linux CI before the fix.
- The disk check may wait (inside the same bound): files saved before VS Code reports the change is
  what was observed, on Windows and in Linux CI, not something VS Code guarantees.
- The CI guidelines record the two exceptions the new launches make to the stress job's rules; this
  was added after review and was not part of the original request.

## Known gaps

- The one CI failure on record holds no file text: that it had the same cause as the local failure is
  inferred from the identical message and state, not proved.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
