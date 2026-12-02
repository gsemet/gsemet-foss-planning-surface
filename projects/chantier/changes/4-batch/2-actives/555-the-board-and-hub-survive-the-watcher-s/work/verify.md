# CR-555 verification

Head: 7753422a51e83442b28c6ca6486c626f3e787a57

Judged on Windows 11, in the CR's worktree at that head (`git rev-parse HEAD` = the SHA above,
`git status --short` empty), base `ee292cad`. Scripts and outputs: `verifier/real_flow.py`,
`verifier/evidence/`.

Scope as judged: the proved cause is a tree kill by parent PID (notes, Part 1), not the job, so
the specification's `CREATE_BREAKAWAY_FROM_JOB` is deliberately not added (decision Q1); Parts 2
to 5 are judged as "the board has no live parent".

## 1. The real board outlives a tree kill of its starter (real flow) - at 7753422

Command (throwaway git repos with an empty `.agents/changes/`, outside the CR folder and the
planning surface; the stand-in watcher is a python process of the head's venv that imports
`chantier.hub.feed` from the head and starts `uv run --no-sync --project <head worktree> chantier
serve` in the repo):

    .venv/Scripts/python.exe work/verifier/real_flow.py spawn <throwaway>/v555-spawn <worktree>
    .venv/Scripts/python.exe work/verifier/real_flow.py popen <throwaway>/v555-popen <worktree>

Output, `feed.spawn` (`evidence/real-flow-spawn.txt`):

    way=spawn stand-in pid=27040 spawn returned (uv wrapper) pid=27400
    server.json board pid=34960 alive=True
    stand-in tree before kill: [(35524, 'python.exe')]
    tree kill of stand-in 27040: killed [35524, 27040]
    after tree kill: board 34960 alive=True; uv wrapper 27400 alive=True
    chantier webui exit=0:
    board already running at http://127.0.0.1:8766/?k=<key redacted>
    stopped by recorded pid 34960
    stopped by recorded pid 27400
    end: {34960: False, 27400: False}

The board's chain was not in the stand-in's tree (its only child is the venv launcher's real
interpreter): the launcher had exited. A first run before the key redaction gave the same result
(board 21960 alive, `board already running`, stopped by PID).

Output, control, direct `Popen` with the same argv and `CREATE_NEW_PROCESS_GROUP |
CREATE_NO_WINDOW` (`evidence/real-flow-popen.txt`):

    stand-in tree before kill: [(22092, 'python.exe'), (26292, 'uv.exe'), (26248, 'conhost.exe'), (27676, 'uv.exe'), (35056, 'chantier.exe'), (35532, 'python.exe'), (31672, 'python.exe')]
    after tree kill: board 31672 alive=False; uv wrapper 26292 alive=False
    chantier webui exit=0:
    board on http://127.0.0.1:8766/?k=<key redacted> over .../v555-popen/.agents/changes
    stopped by recorded pid 7512

The webui then started a board of its own (none ran), stopped by its recorded PID 7512. The real
board of the planning surface (PID 15260 in its `server.json`) was alive before and after
(`psutil.pid_exists(15260)` True); no process was stopped by name or pattern; a scan of process
command lines afterwards showed none left from the throwaway repos.

Result: pass.

## 2. The `run-watcher` row - at 7753422

    uv run --no-sync --project <worktree> chantier --project <surface>/projects/chantier host run-watcher --batch batch-33

(`evidence/host-run-watcher.txt`) prints `host: t3code (batch-33)`, `run-watcher: Run the watcher
(untested)`, `way: Monitor (untested)` with the line
"The board outlives the expiry: the watcher run again links to it from the cursor in that command,
so no event is lost; never arm it before the expiry.", 4 means in the way, and `way: a background
command (untested)`. A read of `t3code.json`: row mark `untested`, ways `['untested',
'untested']`, every means line at most 158 characters and none holding `proved` or `untested`.
`git diff --stat ee292cad..7753422a -- skills/chantier/references/hosts/` changes only
`t3code.json` (1 insertion). Result: pass.

## 3. AGENTS.md, the proofs file, macOS/Linux unchanged - at 7753422

- `git diff ee292cad..7753422a -- AGENTS.md`: the hub paragraph's "detached" gains the clause
  "(on Windows through a launcher that exits at once, in a new process group with no console
  window, so it has no live parent when a host's Monitor ends the watcher's process tree, a tree
  kill by parent PID that a breakaway from the host's job does not stop; on macOS and Linux in a
  new session)"; nothing else changes. Pass.
- `git diff ... -- docs/proofs/t3code.md`: under `## run-watcher`, the job's flags 0x3000, the
  throwaway children (both died with a live parent, the orphans lived), the 30-minute real-board
  runs (base board dead, `5d8fb4e` board alive and `board already running`), the webui run that
  showed nothing, "Not seen: the real watcher itself across an expiry", and "turn proved only by an
  eval's report". Pass.
- `git diff ee292cad..7753422a -- .../hub/feed.py` (`evidence/feed-diff.txt`): every changed line
  is in the `win32` branch and the module-level `LAUNCHER`; the `else:` branch appears only as
  context (`return subprocess.Popen(argv, ...)`, `start_new_session=True`). Pass.

## 4. Tests - at 7753422

    uv run --locked --group dev pytest -q -p no:randomly skills/chantier/scripts/cli/tests/test_spawn_windows.py "skills/chantier/scripts/cli/tests/test_watch_board.py::test_the_start_is_detached_on_each_system" skills/chantier/scripts/cli/tests/test_host_rows.py
    32 passed in 2.47s

    uv run --no-sync pytest -q skills/chantier/scripts/cli/tests/test_brief_bytes.py skills/chantier/scripts/cli/tests/test_watch_board.py
    47 passed in 24.11s

`test_spawn_windows.py` is parametrized `("spawn", True), ("popen", False)`: the `popen` case
asserts `_gone(child)` ("the control child outlived its starter: the test proves nothing") after
the tree kill, and passed, so the direct start really died. The test builds no job object; it
reproduces the proved cause (tree kill by parent PID), not the specification's job test, as the
Q1 decision allows. Pass.

## 5. CI and the PR's description - at 7753422

    gh run view 46960300858 --json headSha,conclusion  ->  7753422a51e83442b28c6ca6486c626f3e787a57 success
    gh pr checks 539  ->  just check (macos, ubuntu, windows) pass; just eval-dry-run (ubuntu) pass; just scenario (ubuntu-latest) pass

(`evidence/pr-checks.txt`.) The PR (draft, base the cr-553 branch, head 7753422) says the
breakaway is not added and why, and its Known gaps say the row stays `untested` until an eval's
report and that the real watcher was not run across an expiry. Pass.

Not judged here: the local Windows long gate `gate CR-555 scenario` at this head; its log
`gates/20261202-211044.log` (first line `gate CR-555 branch chantier/batch-33/cr-555-... head
7753422a51e83442b28c6ca6486c626f3e787a57`) was still running, queued behind CR-556's, when this
was written; it is the Driver's run, not cited as a pass.

## 6. The posted description (short pass) - at 7753422

    gh pr view 539 --json body,headRefOid  ->  headRefOid 7753422a51e83442b28c6ca6486c626f3e787a57

Checked against the diff (`git diff ee292cad 7753422`), `log CR-555`, the gate logs and sections
1 to 5: the Summary, Deliverables (table, sequence diagram, `LAUNCHER`/`LAUNCH_S`, `python -I -c`),
Changes (7 files), Human decisions (02-answers Q1 to Q6), Known gaps and the SHAs `ee292ca`,
`5d8fb4e` (just check 3500 passed 39 skipped, eval-dry-run 31 of 31), `7753422` (CI: run
46960300858 success; local Windows long gate `gates/20261202-211044.log`, first line `gate CR-555
branch chantier/batch-33/cr-555-... head 7753422a51e83442b28c6ca6486c626f3e787a57`, last line
`result: pass at 7753422a51e83442b28c6ca6486c626f3e787a57`; log `driver gate result=pass
head=7753422...`) all hold. Sections in order, fold in place, nothing after `</details>`, no
Issues References (no `issue:` line in the spec).

    gh pr view 539 --json body -q .body | grep -n -i -E "round|batch|CR-|driver|coder|inspector|verifier|foreman|chief"
    78:- [x] Review: approved at `5d8fb4e` (round 2; round 1 approved at `ee292ca`, the base it was judged on, uncommitted), carried to `7753422` (no change since the review but the committed doc edit)
    84:CR-555 the-board-and-hub-survive-the-watcher-s (batch-33). Proof notes: the CR's notes; the Coder's `work/coder/r1.md`.

Line 84 is Internal references (allowed). Line 78, Test plan: "round 2; round 1" is an internal
reference outside Internal references (pr-template.md, audit 3: "no batch, round or order").
Fail: reword e.g. "approved at `5d8fb4e` (an earlier pass approved the same patch uncommitted on
`ee292ca`), carried to `7753422` (...)".

## 7. The re-posted description (second short pass) - at 7753422

Sections 1 to 5 carried from 7753422: same head, judged in this file; section 6's checks of
every other part of the body carried from 7753422: only the Review item changed (below).

    gh pr view 539 --json body,headRefOid  ->  headRefOid 7753422a51e83442b28c6ca6486c626f3e787a57
    (body saved as `verifier/evidence/pr-body-7753422-pass2.md`; `diff work/pr-body.md` it: only a trailing newline)

    grep -n -i -E "round|batch|CR-|driver|coder|inspector|verifier|foreman|chief|order" pr-body-7753422-pass2.md
    84:CR-555 the-board-and-hub-survive-the-watcher-s (batch-33). Proof notes: the CR's notes; the Coder's `work/coder/r1.md`.

The only hit is in Internal references (allowed, pr-template.md audit 3). The Test plan's Review
item now reads "approved at `5d8fb4e` (an earlier pass approved the same patch uncommitted, on
`ee292ca`), carried to `7753422` (no change since the review but the committed doc edit)",
matching `log CR-555` (r1 approved at ee292cad, r2 approved at 5d8fb4e7, committed as 7753422a).
The Known gaps' "long gate ... on Windows locally ... green at `7753422`" holds: gate log
`gates/20261202-211044.log` first line `gate CR-555 branch chantier/batch-33/cr-555-the-board-and-hub-survive-the-watcher-s- head 7753422a51e83442b28c6ca6486c626f3e787a57`,
last line `result: pass at 7753422a51e83442b28c6ca6486c626f3e787a57`; `log CR-555`:
`driver gate result=pass head=7753422a... name=scenario run=20261202-211044-33532`. Pass.

VERIFIED
