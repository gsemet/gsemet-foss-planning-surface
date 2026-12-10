# CR-616: before and after

Before: base `ad127fddb9c5d0ccb96f10e82a14fac4d4d45bc3` (`origin/main`, a detached worktree, removed after).
After: pushed head `0e425aee65e587ec359cf0c493b921993238e714`.
Nothing here can be seen (card text), so there is no screenshot. Sizes are LF bytes.

| pair | before | after | how to reproduce |
|---|---:|---:|---|
| the path's pages as printed, each once | 14,865 | 10,833 | `help <topic> --host claude`: base `cr-workers`, `cr-rounds`, `cr-review-step`, `cr-ship`, `cr-handback`, `closing`; head `cr-path` |
| the CR Driver's start brief | 8,373 | 8,095 | `pytest -s test_brief_bytes.py -k within_its_figure`, line `brief-bytes role=cr-driver` |
| Stack Driver, Release Driver briefs | 7,926 / 7,734 | 7,926 / 7,734 | same run |

Logs, one folder up: `old-sizes-base.log`, `help-cr-path.log`, `brief-bytes-base.log`, `brief-bytes-head.log`.
