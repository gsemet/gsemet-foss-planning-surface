## Summary

Two tests of the review skill's file watcher could fail at random on Windows with a `PermissionError`, which made a local check run red for no reason. The test helper that waits for the watcher's saved state could open that file while the watcher still held it.

## Deliverables

The test helper now looks at the file's size without opening it, and tries again when Windows refuses the read:

```python
with os.scandir(state) as listing:
    size = next((item.stat().st_size for item in listing if item.name == entry.name), None)
if size == len(expected):
    with contextlib.suppress(OSError):
        if entry.read_bytes() == expected:
            return
```

## Changes

- `wait_for_state` in `test/build/test_review_skill.py`, used by both affected tests. No assertion changes.
- The shipped watcher script is unchanged.

## Impacts

No visual change: only a test changes.

## Blast radius

Grade: 1. One test helper; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests: no new test; the changed helper was exercised by the existing watcher tests
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at 0711d6a
- [x] Review: approved, committed as 0711d6a
- [x] CI green at 0711d6a

## Known gaps

- No regression test guards the helper itself. The failure was reproduced with a script that holds the file open as the watcher does, not as a test of the suite.
- The original failed run cannot be replayed, so another program holding the file, such as an antivirus, is not excluded as its cause.
- The shipped watcher does not retry a refused file replacement, and it treats a busy state file as missing; both are left unchanged here.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
