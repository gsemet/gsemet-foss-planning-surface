## Summary

The surface writer is the background thread that commits and pushes the planning folder. When git could not reapply the edits it had set aside during an integration, or when a hand `git stash pop` conflicted, the writer later committed the unmerged file and pushed it, conflict markers (`<<<<<<<`) included, then reported `synced`. The scripted scenario case for the writer also failed at random, because it raced the live writer to create its conflict.

## Deliverables

The writer now refuses to commit anything while git holds a file unmerged, and says how to get out.

| | Before | After |
|---|---|---|
| Cycle where git cannot reapply the set-aside edits | `blocked (git-error)` | unchanged; the way out now also says to resolve and add the file |
| Next cycle | `pending`, journal says resumed | `blocked (unmerged)`, no new journal line |
| Cycle after | commits and pushes the markers, `synced` | nothing added, committed, fetched or pushed until the file is resolved |
| Journal for the episode | blocked, resumed one cycle later | one blocked line, one resumed line once a cycle completes |

```mermaid
flowchart LR
  A[cycle] --> B{rebase or merge in progress?}
  B -- yes --> C[blocked, as before]
  B -- no --> D{any unmerged path?}
  D -- yes --> E[blocked: unmerged]
  D -- no --> F[commit, fetch, integrate, push]
```

How to leave `blocked (unmerged)`:

- a file the writer publishes: resolve it, then `git add` it;
- any other file of the surface: resolve it, `git add` it, then `git restore --staged` it, so the edit stays in the working tree and is not committed.

Shown on Windows with git 2.56, on throwaway planning folders, before the restack onto CR-570 (the same two patches):

| Check | Before | After |
|---|---|---|
| Edit before the merge or the rebase, or a conflicting `git stash pop` | markers reach the remote | blocked, nothing published |
| Scenario case with a 6 s delay forced into its setup | `fatal: no rebase in progress` | passes |
| Scenario case repeated: 20 runs one at a time, 48 six at a time | 0 of 60 failed (rare by nature) | 0 of 68 failed |

## Blast radius

The writer publishes every project's planning folder. The change only adds cases where it stops instead of committing, and a plain `git revert` restores the previous behaviour; no data or format changes.

Grade: 2

## Autonomous decisions

- Only this intermittent failure is handled, not other flaky scenario cases: the scope asked for.
- The writer is changed as well as the test, because the late-edit ordering publishes markers in a real surface.
- The window in which an edit can land during an integration is not narrowed: the new guard already ends it blocked, with nothing lost and nothing published.
- The cycle that makes the stash conflict stays `blocked (git-error)`; its way out now also says how to resolve the file, because that is the episode's only journal line.
- A resolved file the writer does not publish leaves by `git add` then `git restore --staged`, so the edit stays with its owner and the writer does not turn `blocked (staged)`.
- Files already published are not checked or repaired by this change.
- The stash is never popped, applied or dropped.
- The new tests live in a new file, because the existing writer cycle test file would pass the repository's line limit.

## Known gaps

- An edit made while git is integrating can still leave a file unmerged: the writer now blocks on it and publishes nothing, but does not prevent it.
- If a new unmerged file appears during the very cycle that completes after a first one was resolved, the first episode can be told resumed in that cycle although a path is unmerged again; the writer still commits and publishes nothing unmerged. Found by reading the code, not reproduced.
- A writer restarted in the middle of such an episode can write a second blocked line, or leave one without its resumed line: the writer keeps its episodes in memory only, as it already does for a failed step.

<details>
<summary>Details</summary>

## Changes

- `writer/blocking.py`: a new blocked reason `unmerged`, checked right after "a rebase or merge is in progress"; its text names at most three paths.
- `writer/git_ops.py`: the list of unmerged paths is read NUL-separated; a failed read is a failed step, never "nothing unmerged".
- `writer/cycle.py`: the commit step does nothing while a path is unmerged; a failed read during a rebase conflict still aborts the rebase; an unmerged path never counts as a staged one.
- `writer/episode.py` (new, the episode lines moved out of `cycle.py`): the stash conflict's own failed step and the `unmerged` state that follows it are one journal episode, and an `unmerged` episode is told resumed only once a cycle completes. The other blocked reasons keep today's lines.
- `hub/sync_text.py`: the way out for `unmerged`, and an added sentence for `git-error`.
- `docs/planning-modes.md`: one sentence in the writer section.
- `scenario/run_scenario.py`: the writer case blocks the push (`remote.origin.pushurl` set to a missing path) until the writer has committed its side, so the conflict no longer depends on timing; a rebase that does not stop is reported as a failed check holding git's exit code and text.
- Tests: three ways to an unmerged file, a push refused right after one, the journal lines around a hand `git stash pop`, the failed read during a rebase conflict, and the existing stash test carried through to resolution.

## Impacts

A writer that meets an unmerged file now stays blocked until someone resolves it. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): 8 fail on `96d1a29` and passed with this change before the restack onto CR-570
- [x] Local gates before that restack, not run again since: `just check` (3711 passed, 39 skipped), `just eval-dry-run` (34 of 34 cases)
- [x] Evidence: before at `96d1a29`, after with this change before the restack; the repeated-run count before was taken at `4e5c55f` and alone does not prove the fix
- [x] Review: approved, carried to `b0ee214` (clean restack, patches unchanged)
- [x] Verified before the restack, carried to `b0ee214`; the local long gate is carried too
- [x] CI green at `b0ee214`

## Internal references

CR-571 `surface-writer-s-conflict-path-fails-at`.

</details>
