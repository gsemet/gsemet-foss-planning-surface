# The two surface-board failures at 716d79d are not this stack's (debugger, 2026-12-04)

## 1. seat take check, same failure, same detail, at 4e5c55ff (a main commit, under the stack's base)

From 4-batch/3-done/570-close-cannot-end-a-batch-whose-claude-fo/work/gates/scenario.log (line 1) and scenario-report-1.md:
```
4e5c55ffeb7202136933147a34b50a6f94ca02ee
       FAIL  surface-board (github): 394/395 checks, 656.6 s
- [ ] another session's `seat take` ends A's watcher with the seat line — ['watch: forge check not made: the server at 127.0.0.1:64529 did not answer: <urlopen error [WinError 10061] Aucune connexion n’a pu être établie car l’ordinateur cible l’a expressément refusée>', "watch: the seat of demo is another session's now; ended"]
```

At 716d79d (scenario/results/20261204-064629-15164/surface-board-github.md:812):
```
- [ ] another session's `seat take` ends A's watcher with the seat line — ['watch: forge check not made: the server at 127.0.0.1:61899 did not answer: <urlopen error [WinError 10061] Aucune connexion n’a pu être établie car l’ordinateur cible l’a expressément refusée>', "watch: the seat of demo is another session's now; ended"]
```

Earlier occurrences of the same check failing: CR-401 (batch-29, 7977684), CR-456 (batch-29), CR-561 (a4fdd58, batch-33, before this stack).

## 2. one process serves the surface: the scenario's server.json read misses during a replace

work/debugger/probe_server_json_read.py, run on this machine:
```
platform win32, 20 s of reads against one writer process
scenario surface_entry: {'seen': 42264, 'server pid': 42124, 'no server pid': 499}
  its failures by type: {'PermissionError winerror=None': 359}
chantier hub.state.read: {'server pid': 42623}
```
