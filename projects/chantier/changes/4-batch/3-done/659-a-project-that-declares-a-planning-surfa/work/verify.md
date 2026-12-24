# CR-659 verification

Result: VERIFIED
Head: 7851dd12b766612a852a1b015c15d9b497ab36c6
open: none
CI at the head: scenario (ubuntu), check (ubuntu, windows 1/2 and 2/2) and eval-dry-run pass; the two macOS check jobs were still pending.
Not run here: the local Windows `scenario` (owed only if this CR tops the stack).

Below, every claim is judged at 7851dd1 (base 1c95153). Logs are in `verifier/`, redacted: S = `work/scratch`, W = the head worktree, B = a detached worktree of the base (removed). The probe projects were throwaway repositories under S, with a made-up surface `github.com/acme/surface` (https in the instructions, ssh `origin`). All were removed.

Command for the flows: `python -I verifier/probe.py <scratch> <head worktree> <base worktree>`, log `verifier/probe.log` (its first lines show each `uvx --from` build serving its own worktree's source).

## C1. `open` refuses on an empty in-project folder and changes nothing: proved (7851dd1)

- `open` with the folder absent: exit 2; files and folders changed in the project and the surface, `.git` included: `[]`; `.agents` still absent.
- `open --default-branch main` with only the CLI's own files, empty stages and a trashed CR: exit 2; changed: `[]`.
- Message: `error: open: this project plans in the surface https://github.com/acme/surface, projects/demo (AGENTS.md), and its own .agents/changes/ is empty: no batch is opened there; use: uvx --from "W" chantier --skill "W/skills/chantier" --project "S/v/1/s/projects/demo" open`
- Only `1-inbox/note.md`, or only `6-trash/101-x/`: counted empty (`verifier/extra.log`).

## C2. The printed command, run as printed, reaches the surface's project: proved (7851dd1)

- Run by Git's bash from the project folder: exit 2, `error: open: the planning sync is not running: nothing written` (the surface's own rule, so it reached the surface).
- With the probe recorded as the scratch surface's planning sync (as the tests' `live_writer` does; no board started), the same command: exit 0, `opened batch-01`; `projects/demo/changes/4-batch/batch.json` exists; the project's repository has no `.agents/`.
- The printed `brief coder` command run as printed: exit 0, "in the project S/v/1/s/projects/demo/.repo". The printed `preflight` command reaches the surface too; run from the code repository's folder it ends on the existing `P6 FAIL ... start the session in one of them` (observation O2).

## C3. A folder with history opens as before: proved (7851dd1 against 1c95153)

`open --default-branch main` on identical states at base and head, with the declaration in both:

```text
a CR filed by `file`           exit 0, batch.json, same output (batch-01)
a closed batch's record only   exit 0, batch.json, same output (batch-01)
.batch-number only             exit 0, batch.json, same output (batch-02)
```

One CR folder in each stage, at the head: `1-inbox`, `2-backlog/P1..P3`, `3-ready`, `4-batch/{1-pending,2-actives,3-done}`, `5-archives` open. `2-backlog/P4`, `4-batch/batch.json` and a `batch-01.json` record are not empty (`extra.log`). `2-backlog/P0` (not a priority) and `6-trash` are refused.

## C4. `preflight` prints `P6 warn`, exit code unchanged: proved (7851dd1)

- Without the declaration: exit 0, `preflight passed`. Declared: exit 0, `preflight passed`; the whole diff of the two outputs is one added line, `P6 warn this project plans in the surface ... and no --project was given; use: ... preflight`, after P6 and P7.
- With history in the folder: the line is printed too.
- `--project <surface>/projects/demo`, and from the surface's root with no `--project`: no line naming the declaration.

## C5. `brief` warns on stderr; stdout and brief file unchanged: proved (7851dd1)

- `chief-of-staff` and `coder`: exit and stdout identical to the run without the declaration; brief files byte-identical (13374 bytes, sha256 1132110a3b32; 3403 bytes, sha256 dc4db8aacc06); `warning:` on stderr only when declared.
- Every role of `roles.yaml`: one `warning:`, none on stdout. `retro-critic` and `demo-driver` first refused for missing arguments; with them (`verifier/roles2.py`): `exit 0, warnings 1, stdout warns: False` for both.
- With `--project`, or from a single-project surface whose clone declares a surface: no warning.

## C6. No clone and several clones end as the specification's table says: proved (7851dd1)

`open` (exit 2, nothing changed), `preflight` (exit 0) and `brief coder` (exit 0) all end with the same text:

```text
none:    no local clone beside S/v/4/p: clone it or find its checkout, then pass --project "<its folder>/projects/demo"
several: several local clones, choose one: --project "S/v/5/s1/projects/demo", --project "S/v/5/s2/projects/demo"
```

A sibling holding `projects/demo/` with another `origin` is offered in neither case.

## C7. Reading the declaration: proved (7851dd1)

- `verifier/extra.log`: https, https with `.git`, `ssh://`, `git@host:path`, mixed-case host and a wrapped entry all read and match the ssh `origin`. The `<you>/<surface>` template, free text, a URL alone, a non-URL and `projects/../..` declare nothing. `CLAUDE.md` alone is read.
- `review_steps` output identical at 1c95153 and 7851dd1 on four instruction files (this repository's, wrapped entries, no section, BOM with CRLF), both hosts.
- This repository's own `AGENTS.md` at the head, copied beside a made-up clone of its surface: `open` exits 2, names `projects/chantier (AGENTS.md)` and prints the `--project` command.

## C8. The new tests fail on the previous code and pass at the head: proved (7851dd1 against 1c95153)

Only the new file was run, no other test: the CR adds it, so it changes what the check covers (the one exception to "never run the suite"). `uv run --locked --group dev --project <head worktree> python -I verifier/newtests.py ...`, log `verifier/newtests.log`:

```text
head 7851dd1, the file:                                  15 passed
base 1c95153, the file as it is:                         collection error, No module named 'chantier.commands.declared_surface'
base 1c95153, without that import and the reader test:   8 failed, 6 passed (assert 0 == 2; no P6 warn; empty stderr)
```

The 6 that pass on the base are the cases where `open` must behave as before.

## C9. Card, docs and rules: proved (7851dd1)

`git diff --stat origin/main...HEAD`: 9 files. `session-start-surface.md` gains the one line and keeps the missing-surface rule; `docs/planning-modes.md` no longer says "the CLI does not"; `CONSTITUTION.md` has the new section, its index entry and the sentence in `brief`; `AGENTS.md` is not in the diff.

## C10. Gates and existing tests: the forge's check list at 7851dd1

`gh pr checks 700` (head `7851dd12b766612a852a1b015c15d9b497ab36c6`, read last):

```text
pass     just scenario (ubuntu-latest)          9m10s   the long gate
pass     just check (ubuntu-latest)             21m12s
pass     just check (windows-latest, 1/2)       20m32s
pass     just check (windows-latest, 2/2)       19m32s
pass     just eval-dry-run (ubuntu-latest)      2m52s
pass     just eval-dry-run (windows-latest)     10m22s
pending  just check (macos-latest, 1/2 and 2/2)
```

The existing tests the specification names are in the `just check` jobs. The project's rules say macOS never fails the run. The local gate log `work/gates/20261223-212613.log` (first line `uv run --locked python scenario/run_scenario.py`) records no pass: the release unit timed out. It was not run again here.

## Before and after

`verifier/evidence/before-after.md` (`verifier/pairs.py`): `open`, `preflight` and `brief coder` on the same state at 1c95153 and 7851dd1. At the base, `open` creates `batch-01` in the repository; at the head it refuses. No screenshot: plain text lines. No image captured.

## Observations (they meet the specification; no claim failed)

- O1. A session in the surface's own project clone (`<surface>/projects/demo/.repo`, a session folder the card allows) without `--project`: `open` refuses, but says `no local clone beside .../projects/demo/.repo: clone it or find its checkout`, although the surface is the folder around it. The specification searches siblings only.
- O2. The printed `preflight` command, run from the code repository's folder, ends on `P6 FAIL ... start the session in the surface or its clone`: an existing rule.
