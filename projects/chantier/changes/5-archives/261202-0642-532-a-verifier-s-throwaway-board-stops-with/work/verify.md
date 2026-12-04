# Verify CR-532: A Verifier stops its throwaway board before it ends

Head: 07d3463380c72ce764287a6e5115edc2f2c55547

Host: Windows 11 (the user's machine), worktree `chantier.worktrees/batch-33-CR-532` at the head
above, clean (`git status --short` empty). Every `chantier` call below is the worktree's CLI
(`uv run --no-sync --project <worktree> chantier ...`), never the prompt's `$CHANTIER`. Keys are
written `<key>` everywhere; `<CR>` is this CR's folder. Long gate: waived (O-11, stack), not run, no
claim made on it. No CI claim is made here.

## Claim 1: the structure test passes at the head and fails on a topic that lacks a term

Judged at 07d3463380c72ce764287a6e5115edc2f2c55547.

```text
$ uv run --no-sync --project . pytest skills/chantier/scripts/cli/tests/test_help_topics.py -k verifiers_board_stop -v
...::test_the_verifiers_board_stop_names_what_the_code_reads[server.stop-board/api/protocol.py-"server.stop":] PASSED
...::test_the_verifiers_board_stop_names_what_the_code_reads[--stop-idle-declare/serve.py-"--stop-idle"] PASSED
...::test_the_verifiers_board_stop_names_what_the_code_reads[X-Chantier-Board-Key-board/key.py-HEADER = "x-chantier-board-key"] PASSED
====================== 3 passed, 19 deselected in 1.57s =======================
```

The test reads the shipped files (`REFERENCES / "topics" / "verifier-scratch.md"`, and `SRC / source`
for `board/api/protocol.py`, `declare/serve.py`, `board/key.py`), not copies.

Negative: `<CR>/work/verifier/negative_check.py` loads the test module, writes for each term a
prepared copy of the topic with that term replaced (under `<CR>/work/scratch/negative/`, never the
shipped file), points the module's `SCRATCH_TEXT` at the copy, and calls the test function:

```text
$ uv run --no-sync --project . python <CR>/work/verifier/negative_check.py skills/chantier/scripts/cli/tests/test_help_topics.py <CR>/work/scratch/negative
server.stop: copy without it -> AssertionError (test fails, as it should)
server.stop: shipped text -> passed
--stop-idle: copy without it -> AssertionError (test fails, as it should)
--stop-idle: shipped text -> passed
X-Chantier-Board-Key: copy without it -> AssertionError (test fails, as it should)
X-Chantier-Board-Key: shipped text -> passed
```

Result: PASS.

## Claim 2: the real run on Windows, following the topic's "A board you start"

Judged at 07d3463380c72ce764287a6e5115edc2f2c55547.

Scratch project (its own git repository, under `scratch:`):

```text
$ git init <CR>/work/scratch/proj
Initialized empty Git repository in .../work/scratch/proj/.git/
$ mkdir -p proj/.agents/changes/1-inbox; README.md; git add -A; git commit -m init
a18d7cd init
```

Step 1, start (cwd = the scratch repository, no `--project`, `CHANTIER_ROOT` unset; in the
background by the host's background-task means, no `sleep`):

```text
$ cd <CR>/work/scratch/proj && uv run --no-sync --project <worktree> chantier serve --port 0 --stop-idle
board on http://127.0.0.1:61853/?k=<key> over C:/Users/<user>/.../work/scratch/proj/.agents/changes
read-only: http://127.0.0.1:61853/?k=<key> (it shows the board and acts on nothing; it can be shared)
board: watches the planning files
```

`server.json` (keys masked): `server: {pid: 11468, host: 127.0.0.1, port: 61853, version: 0.15.1,
source: <worktree>/skills/chantier/scripts/cli/src/chantier, stop_idle: 1800, ...}`, `hub: {pid: 11468, ...}`.
The file is at `<CR>/work/scratch/proj/.git/chantier/server.json` (the repository's git folder);
`<CR>/work/scratch/proj/chantier/` does not exist (`ls: cannot access ...: No such file or directory`).
`curl http://127.0.0.1:61853/` -> `HTTP 401` (it answers).

Rename while the board runs (refused):

```text
> python -c "import os,sys; os.rename(sys.argv[1], sys.argv[2])" "<CR>\work\scratch" "<CR>\work\scratch-moved"
PermissionError: [WinError 5] Accès refusé: '...\\work\\scratch' -> '...\\work\\scratch-moved'
python exit: 1
> Rename-Item -LiteralPath "<CR>\work\scratch" -NewName "scratch-moved"
Rename-Item: L'accès au chemin d'accès '...\work\scratch' est refusé.
Test-Path scratch: True; Test-Path scratch-moved: False
```

Step 3, the stop exactly as the topic says (the key is the one `serve` printed; read here from
`server.json` into a shell variable, never printed or written):

```text
$ curl -s -X POST -H "X-Chantier-Board-Key: <key>" http://127.0.0.1:61853/api/v1/call/server.stop
{"ok":true,"status":200,"data":{"stopping":true,"pid":11468},"now":"2026-12-01T22:27:53Z"}
HTTP 200
```

The `serve` background task then ended: `[exited with code 0]`. Confirmation:

```text
$ python -c "...json.load(open('<CR>/work/scratch/proj/.git/chantier/server.json'))..."
top-level keys: ['created', 'key', 'read_key']
server entry present: False
hub entry present: False
$ curl -s -m 5 http://127.0.0.1:61853/ -> HTTP 000, curl exit: 7 (connection refused)
$ tasklist /FI "PID eq 11468" -> aucune tâche en service ne correspond aux critères spécifiés.
```

The same rename now succeeds (and back):

```text
> python -c "...os.rename(scratch, scratch-moved); print('renamed')"
renamed
python exit: 0
> python -c "...os.rename(scratch-moved, scratch); print('renamed back')"
renamed back
```

Step 4, the refusal route (a second board started the same way, pid 17584, port 61897):

```text
$ curl -X POST -H "X-Chantier-Board-Key: not-the-key" http://127.0.0.1:61897/api/v1/call/server.stop
this board needs the link with its key: ask the Chief of Staff for it
HTTP 401
$ curl -X POST -H "X-Chantier-Board-Key: <read-only key>" http://127.0.0.1:61897/api/v1/call/server.stop
{"ok":false,"status":403,"data":null,"error":"refused: the read-only key acts on nothing: use the private link","now":"2026-12-01T22:28:14Z"}
HTTP 403
server entry present after refusals: True
$ curl -X POST -H "X-Chantier-Board-Key: <key>" http://127.0.0.1:61897/api/v1/call/server.stop
{"ok":true,"status":200,"data":{"stopping":true,"pid":17584},"now":"2026-12-01T22:28:14Z"}
HTTP 200
[exited with code 0]; server entry present: False; curl exit: 7
```

A refused key leaves the entry in place, with an exact text to report, and the PID is readable from
`server.json`: step 4's "a refused key, the entry still there ... report it with its exact text, the
board's address and its PID" matches what was seen. The 409 case (a `cli.run` command running) was
not provoked; its code path exists (`board/api/ops.py:232`, `fail(409, COMMAND_RUNS)`). The `by_hand`
route the spec cites exists (`board/restart.py:68`).

Result: PASS.

Wording note (not a failure): the topic says "the scratch repository's `chantier/server.json`";
the file is in the repository's git folder (`<scratch>/.git/chantier/server.json`), as the spec's
"Today" says ("in the git folder"). A reader who looks at `<scratch>/chantier/server.json` finds no
file, which could be misread as "the entry is gone". The spec's own step 3 uses the same words as
the topic, so the topic follows the spec; saying "in its git folder" would remove the doubt.

Key note: the board itself writes both keys into `<scratch>/.git/chantier/server.json`, under the
CR's folder. `work/scratch/` is ignored by the planning surface
(`projects/chantier/changes/.gitignore:24: **/work/scratch/`, `git check-ignore -v`), so it is never
published, and step 3's removal of the scratch folder removes it. No key is in this file or any
other file I wrote.

## Claim 3: the section is coherent with the rest of the topic

Judged at 07d3463380c72ce764287a6e5115edc2f2c55547, reading
`skills/chantier/references/topics/verifier-scratch.md` whole (21 lines) and `chantier help
verifier-scratch` at the head (prints the new section).

- The opening paragraph says "You remove it at your end."; the new section's steps 3 and 4 say when
  that removal may happen (after the stop) and when it may not (a failed stop): consistent.
- The bullets above (own git repository, every call names the scratch project, never the prompt's
  `$CHANTIER`) are restated in step 1 by "over the scratch project only"; no contradiction.
- The long-path paragraph and step 4 use the same route (a stop reported to the Driver with the exact
  text, no workaround); consistent. Placing the section at the end, rather than after the first
  paragraph as the spec says, keeps the bullets under the first paragraph they belong to: a
  placement that serves the spec's intent.
- Step 2's "never write the key into ... any file of the CR's folder" follows the floor's "no
  secrets in a CR folder".
- Tension, out of this CR's scope by the spec's open question 2 ("this change adds no such wording,
  and follows whatever CR-517 leaves"): `topics/session-shell-p1.md:5` says "A worker runs no
  `sleep` and no background task", while step 1 needs the board started in the background. The topic
  does not say the board is the exception; a reader can still follow it, as I did.

Result: PASS (coherent; one wording note and one known tension above, neither a failed claim).

## The PR description

Not judged in this round: the Driver's evidence plan names the three claims above; no claim is made
on CI or the long gate (waived).

## Cleanup

After the stop and the confirmations above, the scratch folder was removed (`rm -rf <CR>/work/scratch`),
as the topic's step 3 says.

VERIFIED
