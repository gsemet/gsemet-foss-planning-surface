# CR-702 host matrix probe, round 2

Result: all 5 cells hold, on `open` and on a Board's start (committed head, not pushed)
Head: d9fe5f6e19d21d5469a009912e3fada45bb57069
Base: e7160890ed4b6ed36c81595befc79424f4b8c70f (origin/main, the main checkout)
open: none

## How

SHA judged for every cell: d9fe5f6e19d21d5469a009912e3fada45bb57069.

Command (run as a host background task):
`<worktree>/.venv/Scripts/python.exe -I -B <work>/verifier/probe.py <worktree> <main checkout> <work>/scratch`
Raw output, keys redacted: `work/gates/verifier-matrix-r2-open.txt` (exit 0).

For each cell and each side (base, head), on a fresh copy of `docs/demo` (its own git
repository with a bare origin, a made-up code repository for `mobile-app`, its own home and
config folders, inherited host variables removed, only the cell's variables set):

1. `chantier --project <data>/s/projects/mobile-app board --host 127.0.0.1 --port 0 --stop-idle`
2. `chantier --project <data>/s/projects/mobile-app open <ready CR barcode-scan> --default-branch main`, that Board running
3. `POST /api/v1/call/board.stop`, header `X-Chantier-Board-Key: <key>`

`chantier` is each tree's own `.venv/Scripts/chantier.exe`; the probe printed that each side
imports the package from its own tree. The one change to the demo copy: a two-line
`03-change-spec.md` added to the ready CR, without which `open` is refused. A first run
without it (`work/gates/verifier-matrix-r2.txt`) had `open` refused alike on both sides; its
`open` cells are not used.

Comparison: output lines with keys, ports and timestamps masked, data and plugin paths
redacted. The CLI sources of the base and of the CR's parent commit are identical
(`git diff --stat origin/main d9fe5f6e~1 -- skills/chantier/scripts/cli/src`: empty).

## Cell 1: `T3CODE_THREAD_ID` set: the line is printed (holds)

SHA d9fe5f6. Env: `T3CODE_THREAD_ID=mcp:probe-thread`.

Board start, head:
```
read-only: http://127.0.0.1:64006/?k=<read key> (it shows the board and acts on nothing; it can be shared)
On its own line in your thread, write the address below alone and bare: copy it, never retype it, never give one as an example.
progress link: http://127.0.0.1:64006/?k=<read key>&p=mobile-app#t3progress
board: watches the planning files
```
`open`, head (exit 0):
```
opened batch-03 on t3code: 1 CRs, 4 slots, parallel, steering foreman
next: complete the brief ...
On its own line in your thread, write the address below alone and bare: copy it, never retype it, never give one as an example.
progress link: http://127.0.0.1:64006/?k=<read key>&p=mobile-app#t3progress
CR-101 Barcode scan: 3-ready/barcode-scan -> 4-batch/1-pending/101-barcode-scan
watch: not running: ...
```
Both commands: head without the two lines equals base: True; link lines in base 0, in head 2;
`#t3progress` once. Both links: instruction on the line above, address and port equal to the
`read-only:` line's, `k` equal to the read key and not the private key, `p=mobile-app`, query
names `k` and `p` only, ends with `#t3progress`. Exit and stderr equal to base.

## Cell 2: `CHANTIER_HOST=t3code`: the line is printed (holds)

SHA d9fe5f6. Env: `CHANTIER_HOST=t3code`, no `T3CODE_THREAD_ID`.

Board start, head:
```
progress link: http://127.0.0.1:64073/?k=<read key>&p=mobile-app#t3progress
```
`open`, head (exit 0), under the instruction and before the CR line:
```
progress link: http://127.0.0.1:64073/?k=<read key>&p=mobile-app#t3progress
```
Both commands: same checks as cell 1, all True.

## Cell 3: Claude Code: no line, output unchanged (holds)

SHA d9fe5f6. Env: `CLAUDECODE=1`, `CLAUDE_CODE_ENTRYPOINT=cli`.
```
>>> board: head equals base: True; link lines in base: 0; in head: 0; '#t3progress' in head: 0
>>> open: head equals base: True; link lines in base: 0; in head: 0; '#t3progress' in head: 0
>>> open exit base=0 head=0; stderr equal: True
```

## Cell 4: Copilot: no line, output unchanged (holds)

SHA d9fe5f6. Env: `COPILOT_CLI=1`.
```
>>> board: head equals base: True; link lines in base: 0; in head: 0; '#t3progress' in head: 0
>>> open: head equals base: True; link lines in base: 0; in head: 0; '#t3progress' in head: 0
>>> open exit base=0 head=0; stderr equal: True
```

## Cell 5: no host known (bare terminal): no line, unchanged, no new error (holds)

SHA d9fe5f6. Env: no host variable.
```
board start, head: private link, read-only link, "board: watches the planning files", "planning sync: syncing"
>>> board: head equals base: True; link lines in head: 0; '#t3progress' in head: 0
open, base and head: exit=1
  error: cannot tell the host (Claude, Copilot or T3 Code): set CHANTIER_HOST
>>> open: head equals base: True; '#t3progress' in head: 0
>>> open exit base=1 head=1; stderr equal: True
```
`open` needs a host on the base too, so it stops before the link is built: the builder's
silence on an unknown host is exercised by the Board's start.

## Boards and cleanup

Each run started 10 Boards (5 cells, base and head). Every one: `board.stop 200 with <key>;
process exit=0; address silent; no board entry in board.json`. Both background tasks ended.
The scratch data was removed (`work/scratch` keeps only the two inspector patches that were
there before). The worktree is clean at the head; the main checkout's HEAD is unchanged.

No full suite, gate or `verdict` was run.
