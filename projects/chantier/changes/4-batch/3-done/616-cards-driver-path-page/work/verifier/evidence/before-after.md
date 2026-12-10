# CR-616: before and after

Before: base `14b78cd278c3b979413e6509f45c44d9589efc4f` (CR-615's branch, a detached worktree, removed after).
After: pushed head `4090cdf424d1e50d29bd5a90c405d04e4f71fa33`.
Nothing here can be seen (card text), so there is no screenshot. Sizes are LF bytes.

| pair | before | after | how to reproduce |
|---|---:|---:|---|
| the path's pages as printed, each once | 14,912 | 10,974 | `help <topic> --host claude`: base `cr-workers`, `cr-rounds`, `cr-review-step`, `cr-ship`, `cr-handback`, `closing`; head `cr-path` |
| the CR Driver's start brief | 8,452 | 8,174 | `pytest -s test_brief_bytes.py -k within_its_figure`, line `brief-bytes role=cr-driver` |
| Stack Driver, Release Driver briefs | 7,982 / 7,734 | 7,982 / 7,734 | same run |

Logs, in `../r3/`: `old-sizes-base.log`, `help-cr-path.log`, `brief-bytes-base.log`, `tests-head.log`.
