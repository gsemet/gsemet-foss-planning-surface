# CR-618 before and after

Before: base `cd0e3b2226f0e1dac6cf7b35b2d097935008b084` (detached worktree, since removed).
After: head `af4b81835e824027caef39d64289c1916acded94`.
No image: the change shows only as plain CLI text.

Reproduce: a throwaway external planning surface with its own bare remote, `CHANTIER_CONFIG_HOME` in
the same scratch folder, `CHANTIER_WRITER_TEST_TIMES=1:1:3:2:60`, `CHANTIER_HUB_TEST_TIMES=1:4`
(helpers `../setup.py`, `../init.py`, `../run.py`, `../stop.py`). Each tree is run by
`uvx --from <tree> chantier --skill <tree>/skills/chantier --project <surface>/projects/demo`.

| Pair | Command | Shows | Before | After |
|---|---|---|---|---|
| 1 | `seat`, in a session without the seat, no server, no writer | the new `watch (no seat)` line, absent before | `before-seat-and-watch.log` | `after-seat-and-watch.log` |
| 2 | `watch --no-seat --once`, and `watch --help` | the flag does not exist before (exit 2); the head refuses the pair of flags (exit 1) | `before-seat-and-watch.log` | `after-seat-and-watch.log` |

After only (nothing to run before, the flag being new):

- `after-1-griller-watcher.log`: the seatless watcher starts a server, is told the take-over by a Chief of Staff's watcher and keeps watching.
- `after-2-chief-watcher-takes-over.log`: the seat holder's watcher takes the server over.
- `after-3-griller-watcher-run2.log`: second run; publication problem lines, then the take-over by `serve --seat`.
- `after-4-serve-seat-takes-over.log`: `serve --seat <id> --forge-always` takes the server over (board keys replaced by `<key>`).
- `after-5-git.log`: the scratch surface and its bare remote after both runs (pushes only, no forced update).
