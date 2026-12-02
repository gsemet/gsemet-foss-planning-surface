# The surface-board STATUS-bytes check, red on Linux only (29a5794)

Probe `work/debugger/probe_summary_bytes.py` (the scenario's `cr_summary` section alone, Windows,
35/35 pass). The STATUS files that name a path of the world, in both copies:

```
== proj:  4-batch/1-pending/101-summary-alpha/STATUS.json
    "worktree": "C:\\Users\\...\\cs-probe-9u28upee\\summary\\proj.worktrees\\batch-01-CR-101",
== proj:  4-batch/1-pending/101-summary-alpha/STATUS.md
    - Worktree: `C:\Users\...\cs-probe-9u28upee\summary\proj.worktrees\batch-01-CR-101`
== proj:  STATUS.json
    "project_path": "C:/Users/.../cs-probe-9u28upee/summary/proj",
== proj2: 4-batch/1-pending/101-summary-alpha/STATUS.json
    "worktree": "C:\\Users\\...\\cs-probe-9u28upee\\summary\\proj.worktrees\\batch-01-CR-101",
== proj2: 4-batch/1-pending/101-summary-alpha/STATUS.md
    - Worktree: `C:\Users\...\cs-probe-9u28upee\summary\proj.worktrees\batch-01-CR-101`
== proj2: STATUS.json
    "project_path": "C:/Users/.../cs-probe-9u28upee/summary/proj2",
```

Simulation `work/debugger/simulate_linux_read.py` (the helper of 29a5794 on the Linux spelling):

```
current, proj : "worktree": "<project>.worktrees/batch-01-CR-101",
current, proj2: "worktree": "/tmp/cs-surface-board-abc/summary/proj.worktrees/batch-01-CR-101",
current equal : False
fixed equal   : True
```
