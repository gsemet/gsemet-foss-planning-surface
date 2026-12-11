# CR-622: before and after

Before: `origin/main` at `7fd0c72` (detached worktree under `work/scratch`, removed after). After: the pushed head `25b2f0a`.
All on the fictional demo, clock fixed at `2026-06-18T10:30:00Z`, laptop 1400x860, light theme.

Reproduce: `just docs-screenshots-pr <out> <checkout> batch-gantt` (add `batch-timeline` for the third image).

| File | SHA | Caption |
| --- | --- | --- |
| `before/batch-gantt-pc.png` | `7fd0c72` | Gantt before: tall cards, bars in state colours |
| `after/batch-gantt-pc.png` | `25b2f0a` | Gantt after (`7fd0c72` to `25b2f0a`): two-line rows, bars in the agent's colour |
| `after/batch-timeline-pc.png` | `25b2f0a` | Timeline, same board: the lane colours the Gantt bars take |

Note: the after image shows the PR numbers in the browser's default blue (a defect, see `verify.md`); retake it after the fix.

## Not captured

- Phone 375x812 (before and after): `scripts/docs_screenshots.py` takes the Gantt tab at laptop size only, and my own probe did not run.
- The tooltip shown (laptop or phone): my own probe did not run. Its scratch project failed on a path too long for Windows (`verify.md`, "The stop").
