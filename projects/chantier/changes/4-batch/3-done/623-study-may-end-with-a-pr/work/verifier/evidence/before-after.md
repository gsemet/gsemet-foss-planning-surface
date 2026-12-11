# CR-623: before and after

Before: base `origin/main`, `7fd0c72`. After: the pushed head, `7510f12`.

One throwaway record (made-up titles and instants): CR-101 a study with a PR, CR-102 a normal
change, one round and one Inspector phase each. The base's board and then the head's serve that same
record, at `--clock 2026-06-18T10:30:00Z`, laptop viewport 1400x860, light theme, English.

| View | Before (`7fd0c72`) | After (`7510f12`) | What changes |
| --- | --- | --- | --- |
| Batch timeline, zoom 1, scrolled to its start | timeline-before-7fd0c72.png | timeline-after-7510f12.png | CR-101's first block reads `Coder r1`, then `Study r1`; CR-102's stays `Coder r1` |
| Time cards | cards-before-7fd0c72.png | cards-after-7510f12.png | CR-101's round reads `coder`, then `study`; CR-102's stays `coder` |

Reproduce, from `work/scratch/` with a detached worktree of the base at `work/scratch/base`:
`python shot_setup.py`, then `uv run --script shots2.py` (it stops each board with `server.stop`).

Each image was opened and looked at: no user name, no home folder, no path.
