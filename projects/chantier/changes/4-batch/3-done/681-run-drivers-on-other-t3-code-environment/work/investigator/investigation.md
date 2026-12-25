# CR-681 investigation (worktree at 78921b14, no own commit)

Smallest change: a machine registry on the Board, `environment`/`places` on the CR, one observation and the carried files on `cli.run`, client-side brief files, `gate` and `push` in three steps, then texts. Nine work packages below.
Questions for the user: none (C14 asks for the user's yes when the Driver gets there).
Risks: "Red test on the base" (not this CR's; tell the steering session)
- "`order handover` landed after the specification"
- "Byte and count budgets"
- "400-line files"
- "Older builds and older Boards"
- "Worktree reads the specification's table omits"
- "stdin, files and refusals"
- "The specification's texts moved"
- "Lease held by a gate elsewhere"

`W` = `C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-681`; `SRC` = `W/skills/chantier/scripts/cli/src/chantier`; `T` = `W/skills/chantier/scripts/cli/tests`; `REF` = `W/skills/chantier/references`. Source paths below are under `SRC`. No test, lint or chantier command was run.

## Files and entry points

- Client: `clients/remote.py` (`GATE` :37, `PUSH` :41, `picked` :98, `_choose` :144, `_stdin` :192, `forward` :199), `clients/profiles.py` (`Profile` :25, `_profile` :67), `commands/login.py` (`login` :75-122, `logout` :125-137), `declare/remote.py` (`register` :17), `core/remote_wire.py` (`NEVER_REMOTE` :25, `strip` :50).
- Board: `board/cli_run.py` (`child_env` :26, `judge` :39-59, `run` :84-117), `board/api/protocol.py` (`CliRunArgs` ~:268, `OP_ARGS` ~:280, `OPS` ~:321), `board/api/ops.py` (`READ_OPS` :45, `NEWER_OPS` :63, `_cli_run` :247, `HANDLERS` :262-290, `call` :324), `board/api/times.py:19` (`MAX_FRAME`, 4 MiB).
- Record and lifecycle: `core/records.py:76` (`CrEntry`), `declare/driver.py:21` (`take`), `commands/driver.py` (`take` :184, `round_` :236, `handback` :269), `core/leases.py` (`hold` :137, `require` :292), `commands/delivery.py` (`verdict` :53, `ship` :188), `commands/gate.py:305`, `commands/push.py:27`.

## Risks

### Red test on the base

`REF/hosts/{claude-code,copilot,t3code}.json` hold 60 rows each; `T/test_host_rows.py:31` says `KNOWN = 59` and line 45 asserts equality. Found by count, not run. 080d54ef (CR-678) added the 60th row and left `KNOWN`; CR-679, CR-680 and CR-681 carry it; `main` (35cb2da4, 59/59) is consistent. It is CR-678's to fix. This CR's row makes 61.

### `order handover` landed after the specification

`commands/orders_handover.py:39-60` (`_check_takeable`) looks only at `c.worktree`. For a CR held elsewhere it refuses "has no worktree yet", which is false. Once the main machine has a worktree (stack Driver), it accepts and hands over the wrong one. Smallest fix: refuse when `c.environment` is set, naming the machine. Taking over such a CR stays out of scope.

### Byte and count budgets

Values that other code measures from, each to re-measure:

- `T/test_help_topics.py:57-58`: `REFERENCES_TOTAL = 740_300`, measured 740,209 (91 bytes left, so it must rise, with its comment line); `TOPICS_TOTAL = 391_500`, measured 388,214 (3,286 left, likely to rise too).
- `T/test_brief_bytes.py` `BRIEF_BYTES`: `cr-driver` 8_300 and `foreman` 8_300 take a new card line each (not measured). A raise adds a "CR-681 raised ..." docstring sentence.
- `T/test_host_rows.py:31` `KNOWN`; :221-226 wants the capabilities equal, in order, to the `## ` headings of `W/docs/proofs/{claude-code,copilot,t3code}.md`. Each row: 2 to 4 means of 160 characters at most; same order on the three hosts.
- `W/scenario/run_scenario.py:85-145` `UNITS` budgets; `T/test_scenario_coverage.py` wants each README coverage bullet to name its unit or test.
- `protocol.json` regenerates (`just protocol-schema`), a test compares it.

### 400-line files

`T/test_code_targets.py`: `.py` files 400 lines at most (tests included), functions 50, no cycle. Room left: `commands/crs.py` 0, `status/views.py` 0, `core/leases.py` 3, `commands/brief.py` 4, `commands/driver.py` 5, `core/records.py` 5, `rails.py` 5, `commands/driver_checks.py` 7, `core/repo.py` 11. So the new logic goes in new modules. Layering (`W/CONTRIBUTING.md:413-417`): what both `commands/` and `board/` use sits in `core/` or a domain module. `test_remote_driver.py` will not fit in 400 lines: add `T/remote_world.py` (helpers) and split by theme if needed.

### Older builds and older Boards

`clients/profiles.py:67` does `Profile(**raw)`: new keys need defaults, and an older build reading a new profile fails (drop unknown keys from now on). An older Board answers 404 to `environments.register` and 400 to a new `cli.run` argument (`ops.py:324-336`): send the new arguments only from a profile that has an environment name, and word both answers as the version mismatch.

### Worktree reads the specification's table omits

`commands/body_check.py:34` (`stale_body_shas`, called by `ship`) and `body_notes` :27 run git in the worktree. For a CR elsewhere run them in the main clone after the fetch, not skip them. `commands/tidy.py:32,62`, `commands/closing.py` (`_to_remove`, `_kept`) and `commands/release.py` (`_stop_processes`) use `Path(c.worktree)`: branch on `c.environment` first.

### stdin, files and refusals

`cli.run` already uses stdin for `journal add --json -` (`remote.py:192`, `cli_run.py:84-117`). Put observation, files and the command's own stdin in one envelope, marked by an environment variable only the server sets (not in `FORWARDED_ENV`, `remote_wire.py:12`). The child, not the server, writes carried files, after its lease and machine checks: otherwise a refused command leaves files behind (C8). A wrong-machine refusal needs the caller's name on every command, and the main machine using `--lease` on a CR held elsewhere is refused too.

### The specification's texts moved

Read at 98be76df. Its "AGENTS.md no setup bullet" edit now goes to `W/CONSTITUTION.md:60` ("No setup, the files written and the network", moved by f9f91563). Study is no longer a batch CR (35cb2da4): that refusal of `take --environment` may be unreachable; test what `take` can still receive.

### Lease held by a gate elsewhere

`core/leases.py:154` (`gate_keeping`) sees only local gate slots. A gate elsewhere relies on the 90-minute hold set at begin.

## Questions only the user can answer

None.

## Work packages, in order

Suggested rounds: 1+2, then 3+4, then 5+6, then 7+8+9. New module names are proposals. Tests are in `T/test_remote_driver.py` unless named.

### WP1 Registry, login, logout (section 1)

- New `core/environments.py`: `chantier/environments.json` in the Board's git folder, under a file lock, keyed by project then casefolded name; no key stored.
- `clients/profiles.py:25,67`: `environment`, `clone`, with defaults. `declare/remote.py:17`: `--environment`.
- `commands/login.py:75-137`: refuse a read-only link or no clone before `store.save` (:108); register; logout unregisters, best effort; the version mismatch line.
- New op `environments.register` (register and remove): `protocol.py` ~:268-321, `ops.py` `HANDLERS` :262-290, outside `READ_OPS`.
- `clients/remote.py:98`: the registered clone, worktrees and files folders pick the logged-in project.
- An `AGENTS.md` naming an absent surface (`core/repo.py:150`): login still works and writes nothing.
- Proof: C1; the protocol schema test.

### WP2 Record, `take --environment`, the name (section 2)

- `core/records.py:76`: `environment`, `places` (put the `Place` model in a new module).
- `declare/driver.py:21-34`: `--environment`. `commands/driver.py` `_cr_driver_block` :133, `_record_take` :155, `take` :184; refusals and the move line in a new `commands/elsewhere.py`.
- `on <name>` for the path: `status/views.py:121`, `status/markdown.py:44`, `commands/facts.py:195`, `commands/closing.py`, `commands/release.py`, `commands/tidy.py:32-97`.
- Never published: `lifecycle/moveout.py:121-137` and `history.py:55` keep no `places` or `environment`.
- `commands/orders_handover.py:39`: refuse a CR held elsewhere.
- Proof: C2, C10.

### WP3 Observation transport and silent reads (section 4)

- New `core/observation.py` (checked model). New `clients/elsewhere.py` collects: head, branch, porcelain lines, `rails_round.py:15` `worktree_print`, remote-tracking head, tips below head.
- `protocol.py` `CliRunArgs`: optional `observation`, `files`. `cli_run.py:26-117`. `remote.py:199-242`. `cli.py:271`: the child unpacks before `args.fn`.
- New `commands/place.py`: head, clean, pushed, base from the local worktree, else the observation; none: "not seen yet on <name>".
- Readers: `commands/no_pr.py:28,76`, `commands/driver_notes.py:56` (phase rebase), `commands/driver.py:236` (round), `commands/facts.py:94-215`, `commands/facts_gate.py:69,94`, `commands/chain_check.py:51-231`, `status/advice.py:47`, `commands/crs.py:47,67`.
- `core/leases.py:292` (`require`): the wrong-machine refusal, exit 3.
- Proof: C6 (one case per row), C8 (third machine, old lease).

### WP4 Brief and files (section 3)

- `commands/brief.py:348-396`: on the main machine the short prompt's last line (:395) becomes the "Run this first" line; on the Driver machine the client writes the brief under its clone's `chantier/briefs/` and prints its own path.
- Paths of the holder machine: `commands/brief.py:137-208`, `commands/facts.py:132-193`. Keep the `worktree:` line matching `driver_prompt.py:122`.
- `commands/brief_once.py:157,186`: make the inspector diff and verifier delta usable on the client.
- `commands/rules.py` (`rules`, ~:160): runs on the Driver machine, not forwarded.
- Files: smallest route is a private-key op (`cr.files`) the client calls after `brief`, `round`, `handback`; written to `<worktrees>/<batch>-<CR>-files/` with `work/`; `work/` and a changed `evidence/` kept; "specification changed since your last copy". Worktree path formula as in `commands/joining.py:42`. The client's record in the clone's `chantier/elsewhere/<CR>.json` gives later commands the paths.
- Proof: C3, C4; `T/test_brief_bytes.py`.

### WP5 `gate` and `push` (sections 4 and 5)

- `remote.py:37-43,199-215` and `remote_wire.py:25`: with an environment name, run the three steps; without, today's refusal plus the new way out.
- `commands/gate.py`: move `_spawn` :111, `_run_commands` :127, `_log_results` :198 to a runner that needs no `Repo` or batch, used by both sides; begin and result steps on the Board (`_long_gate` :74, `_record_step` :296, `gate` :305), same events; `--stop` refused for a CR elsewhere (`_gate_stop` :35). `declare/gate.py:8` for the internal step form.
- One long gate per machine elsewhere: reuse `commands/gate_lock.py:51` in the clone's `chantier/elsewhere/`. Begin holds the lease 90 minutes (`leases.py:137`).
- `commands/push.py:74-143`: the client reuses the branch and clean checks and the one `--force-with-lease` push; `declare/delivery.py:67`.
- Proof: C9; update `T/test_remote_cli.py:235` (refusal words).

### WP6 `verdict`, `ship`, `handback ready` (section 4)

- Fetch exception in a new module: only the CR's `chantier/*` branch to its remote-tracking ref, only when the main clone lacks the head; a failure refuses with git's text and records nothing.
- `commands/delivery.py:53-188` (`_refuse_unproved` :87, `_verify_note_gap` :107, `_off_worktree` :149, `_archive_seen` :174, `ship`), `commands/driver.py:282-346`, `commands/driver_checks.py:159-377`, `commands/carry.py:32-70,108,240`, `commands/crs.py:99,205-315`, `commands/body_check.py:34`.
- Carried files: only `work/verify.md`, `evidence/`, `work/pr-body.md`, `delivery.md` (and the `note --draft` file, `driver_notes.py:23`); no `..`, absolute or link; 4 MB, `work/` first, name what is left out. On a move the Board gives back `work/pr-body.md` and `verify.md`.
- A head not on the remote refuses the three; a pass at an unreadable head never carries.
- Proof: C5, C7, C8.

### WP7 Cards, help, host rows, budgets (section 6)

- New `REF/topics/remote-driver.md` with its `topics.json` entry (foreman, chief-of-staff, cr-driver). One line each in `REF/cr-driver.md` (near :32) and `REF/foreman.md`; `REF/chief-of-staff.md:60`.
- Correct `REF/topics/remote-login.md`, `lease.md:3`, `lost-silent.md`, `trouble-gate.md`, `trouble-gate-t3code.md`; `REF/concepts.md:3-21` ("main machine", "environment", "elsewhere").
- Row `start-driver-elsewhere` after `start-driver` in the three `REF/hosts/*.json`, mark `untested`; the same heading in the three proof files. `agents/` bodies need no change.
- Proof: C11; `test_host_rows.py`, `test_help_topics.py`, `test_brief_bytes.py`.

### WP8 Docs and rules

- `W/CONSTITUTION.md`: :60, :294 (fifth exception), :437-443 (`push` "never through a profile"), :495, :543, :700 (the fetch; reason: the trial).
- `W/docs/server-api.md:144,186-215`, `hosts.md`, `gates.md`, `configuring-a-project.md` (network warning), `protective-rules.md:202`, `W/CONTRIBUTING.md:139-140`.
- Proof: the structure tests in `just check`.

### WP9 Scenario (C12, C13)

- `W/scenario/run_scenario.py`: a new unit with a second machine (own clone and config folder), from `remote_cli` :3727, `SurfaceWorld` :12117, `World` :366; `UNITS` :85-145; `remote_cli`'s `gate` refusal words. `W/scenario/README.md:598-603` and coverage bullets.
- Proof: `just scenario`.

## Evidence plan

Kind of change: CLI and Board behaviour and their texts; no web client change.

| Claim | Before (base) | After (head) | Technique |
|---|---|---|---|
| A second machine logs in and takes a CR | no `--environment` | C1, C2 | `T/test_remote_driver.py`: bare remote, main clone, second clone with its own config folder |
| Brief and files are that machine's | main machine's paths | C3, C4 | same |
| Refusals and reads as on the main machine | `gate`, `push` refused through a profile; reads skip silently | C5-C9 | same, one case per table row |
| Nothing of the second machine is published | n/a | C10 | same, searching the written files and the read-key answer |
| Host rows and cards | no row | C11 | structure tests reading the shipped files |
| `take` to `handback ready` from elsewhere | remote unit stops at `gate` | C12, C13: events equal but for the machine | scenario unit |
| Real run | none | C14: Linux machine, Foreman on Windows, throwaway surface and Board at the PR's head, after the user's yes | by hand; times and refusals in `W/docs/proofs/t3code.md`, no user name or home path |
| Gates | | C15 | PR `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, the Windows `scenario` run by the batch's shape |

Screenshots: the new lines are plain text, and the guideline asks for images of board pages, diagrams and coloured command output only, so none by default. The PR shows before and after transcripts (the `gate` refusal, `status` with `on <name>`, the short prompt) from made-up paths. If the Verifier judges the `status` line coloured output, it takes a terminal still.

Cannot be shown: C14 without the user's yes or a reachable second machine (PR says `UNVERIFIED`, T3 Code row stays `untested`); start on another machine by Claude Code or Copilot (their rows say they start none); the spend of a Driver elsewhere (out of scope, reads unknown).
