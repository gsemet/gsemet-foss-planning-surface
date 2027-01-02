# CR-773 verification

Result: VERIFIED. The flaky failure reproduces on the base and is gone at the head.
Head: 0711d6a9a3e1e2075748fc97c6f9031219d4b2f5
Base: 76eab682b. Probes on Windows 11, worktree `.venv` Python. No images (test-only change).
open: none

## Scripts and scope

- `S` = `work/scratch/verify_773.py` (`python -B S <mode> <worktree>`); it reads the base test file from git.
- Raw outputs: `work/verifier/evidence/`. All judged at 0711d6a, worktree clean before and after.
- The watch tests were run here (claim 4) because the CR changes the helper those checks use.
- The server restarted during the run. The test loop was cut after 2 runs and run again; no process was left, no detached worktree was made.

## 1. The failure reproduces on the base (judged 0711d6a against 76eab682b)

`S repro` runs `work/debugger/repro_window.py` unchanged on both trees (`repro.txt`):

```
base: wait_for_state: PermissionError errno 13 at test_review_skill.py:529: if entry.stat().st_size == len(expected) and entry.read_bytes() == expected:
head: AssertionError: the state entry does not hold b'# Title\n\nSecond.\n'   (exit 1, 20.3 s)
```

The head result is expected: this script holds the rename handle for the whole call, so the helper ends at its deadline, with no PermissionError.

## 2. A refused read is tried again, and the helper still fails by its deadline (0711d6a)

`S retry` (`retry.txt`):

```
base, first 1 read(s) refused: PermissionError errno 13 (reads tried 1)
head, first 1 read(s) refused: returned after 0.1 s (reads tried 2, refused 1)
head, first 5 read(s) refused: returned after 0.2 s (reads tried 6, refused 5)
base, rename handle held, closed at 0.5 s: PermissionError errno 13 after 0.0 s
head, rename handle held, closed at 0.5 s: returned after 0.6 s
```

`S deadline` (`deadline.txt`), each `AssertionError: the state entry does not hold ...`:

```
head, every read refused: after 20.0 s (reads tried 397, refused 397)
head, same size, other content: after 20.1 s (reads tried 391)
head, other size: after 20.0 s (reads tried 0)
head, no entry: after 20.0 s (reads tried 0)
```

## 3. The size check no longer makes the watcher's replace fail (0711d6a)

`S race` (`race.txt`): the real `wait_for_state` of each tree, its pause removed, against the real `write_atomic` of watch.py.
`continuous` never writes the awaited content, so only the size check runs. `rounds` makes one replace to it per round.

```
continuous, base: 15344 writes, writer PermissionError {'winerror 5': 3450}
continuous, head: 14275 writes, writer PermissionError {}
rounds, base: 2329 rounds, helper {'returned': 2020, 'PermissionError': 309}, rounds with a refused replace {'winerror 5': 399}
rounds, head: 4279 rounds, helper {'returned': 4279}, rounds with a refused replace {}
```

`python -B work/debugger/hammer_others.py <worktree> 15` (`hammer-others.txt`):

```
scandir: 110003 reader checks, reader errors {}; 12697 writes, writer PermissionError {}
exists/unlink: 296634 reader checks, reader errors {}; 9675 writes, writer PermissionError {}
```

Stated limit, kept in the helper's comment: this holds while old and new content differ in size (true for both callers).

## 4. The watch tests pass repeatedly (0711d6a)

`S tests <runs>`: `pytest -v -n auto -k watch test/build/test_review_skill.py`.
8 completed runs, each `exit 0, 24 passed; helper tests passed 2/2`
(`watch-tests.txt` 2 runs before the restart, `watch-tests-2.txt` 6 runs).
The two helper tests are `..._reports_each_change_against_the_last_report` and `..._killed_after_a_report_loses_nothing`.

CI at the head (run 53289750592, headSha 0711d6a, success): `check: release-tests passed` in `static-windows` (197.4 s) and `static` (126.1 s); that step includes this file.
`gh pr checks 944`: checks, embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope pass; the others are skipped.

## 5. No file under skills/ and no assertion changed (0711d6a)

`git diff 76eab682b 0711d6a`:

```
M	test/build/test_review_skill.py
skills files changed: 0
assert/raise/marker lines changed: 0
```

The whole diff is `import contextlib` and the body of the loop in `wait_for_state`.

## Gate

`work/gates/just-check.log`, first line `0711d6a9a3e1e2075748fc97c6f9031219d4b2f5`, ends `check: passed`, `EXIT 0`.
`handoff CR-773` note: `before first push at 0711d6a: just check: pass`.
