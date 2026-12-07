## Summary

The real-window test of the settings migration (the one that moves the retired "open Markdown files
in Studio" setting to VS Code's `workbench.editorAssociations`) once failed on CI with no code
change behind it. This PR makes such a failure explain itself and lets the test's window be launched
many times in a row on demand, so a fix can be proved by repetition.

## Deliverables

The stress job can now repeat the migration window, each round a fresh VS Code launch with freshly
seeded settings files:

```bash
gh workflow run ci.yml --ref <branch> -f heavy=true \
  -f stress_scenarios=reverse-migration -f stress_repeat=30
# stress (1) logs "reverse-migration round k/30" and stops at the first red round
```

| Run | Migration window |
|---|---|
| Default stress run | not repeated (unchanged) |
| `stress_scenarios=reverse-migration` | `stress_repeat` fresh launches in `stress (1)` |

## Changes

- On-demand `reverse-migration` stress rounds, in shard 1 (the shard with the most headroom: 7 min 23 s
  against 9 min 15 s on a recent default run; one launch takes under 10 s on CI).
- Each round keeps the launch deadline of the integration job; no timeout or threshold is raised.
- A failed wait or assertion of the migration test prints both settings files, the values VS Code
  holds, and whether the expected state arrives shortly after.
- No change in `src/`.

## Impacts

No visual change: tests, CI and documentation only.

## Blast radius

Grade: 1. Test and CI code only; a plain revert restores the previous behaviour.

## Test plan

- [ ] New or changed tests: build tests for the stress plan, the runner launches and the deadline
- [ ] Requirements: verification note of the migration requirement, `just requirements-update`
- [ ] Changelog: no user-facing change
- [ ] Local gates: `just check` pass
- [ ] Review
- [ ] CI green

## Autonomous decisions

- The failure was reproduced locally on Windows with the old wait (round 29 of 30); it was not also
  reproduced on Linux CI before the fix.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
