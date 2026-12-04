# CR-576 verification

Head: 71600ca5b8a21434fa4505e347f3c36df1a3350d

Base: 1e2d4754a48c7ada6cb367a097e2d589ed9dfd43. PR https://github.com/gsemet/chantier/pull/573.
Every claim below was judged at 71600ca (base outputs at 1e2d475). None is carried from an earlier judgment.

Verdict summary: the code behaves as the evidence plan says; the PR description fails on two points (claim 7).

`git -C <worktree> rev-parse HEAD` -> `71600ca5b8a21434fa4505e347f3c36df1a3350d`.

## How the probes ran

`python work/verifier/probe.py <worktree> <base copy> <scratch> work/verifier/evidence/probes.txt`: the real CLI of
base and head (`uv run --quiet --project <source> chantier ...`) on throwaway git projects, with its own
`CHANTIER_CONFIG_HOME`. The full commands, configuration files and outputs are in
`verifier/evidence/probes.txt` (sections named below; paths replaced by `<scratch>`, `<worktree>`, `<home>`).
The base copy (a `git archive` of 1e2d475) and the scratch projects were removed afterwards.

## 1. With no effort configured, only the four Driver lines gain `effort=medium` (71600ca): PASS

Command: `chantier playbook`, base then head, hosts claude, t3code, copilot (section 1). All exit 0.

- base, all three hosts: no `effort` on any line.
- head, claude (t3code the same, agent names without the prefix):

```
cr-driver: agent=chantier:cr-driver model=(its file's) effort=medium
qa-driver: agent=chantier:qa-driver model=(its file's) effort=medium
release-driver: agent=chantier:release-driver model=(its file's) effort=medium
stack-driver: agent=chantier:stack-driver model=(its file's) effort=medium
```

  no other role line carries `effort`.
- head, copilot: no `effort` on any line.

## 2. A project file sets, resets and is refused (71600ca): PASS

Command: `chantier playbook` with the file shown in probes.txt (sections 2, 2b, 3c).

- `coder` effort `low` (claude, t3code): `coder: ... effort=low [repository]` for a root `chantier.yaml`;
  `effort=low [surface project]` for `projects/demo/chantier.yaml` of a scratch external surface.
- `cr-driver` effort `default`, `~`, `null`: `cr-driver: ... effort=(none) [reset in repository]`
  (`[reset in surface project]` on the surface); the other three Drivers keep `effort=medium`.
- A whole-role `cr-driver: default`, or `roles: default`, over a surface layer's `high [surface]` gives
  `effort=medium` back.
- `low`, `medium`, `high`, `xhigh`, `max`: exit 0, each printed, on claude and t3code.
- Refused, exit 2:

```
chantier.yaml:5: role "coder": effort "huge" is not one of low, medium, high, xhigh, max
chantier.yaml:5: role "coder": effort "ultrathink" is not one of low, medium, high, xhigh, max
```

- Copilot, `low`, `medium`, `max`: exit 2:

```
chantier.yaml:5: role "coder": Copilot cannot start an agent with an effort (references/hosts/copilot.json, row "effort-at-start"): remove "effort" for coder under hosts.copilot.roles
```

  `huge` on copilot: exit 2 with the five-values line; `default` accepted (exit 0).
- Control, base 1e2d475 on the same key: exit 2,
  `chantier.yaml:5: role "coder": unknown key "effort": one of agent, model, escalation, skills, tools`.

## 3. A batch keeps the effort it opened with (71600ca): PASS

Commands (section 3): `file`, `open`, change the file, `playbook`, `playbook --batch batch-01`,
`handoff CR-101`, `take CR-101 --epoch 0`.

- Opened with `coder` low; `batch.json` effort:
  `{"coder": {"layer": "repository", "value": "low"}, "cr-driver": {"value": "medium"}, "qa-driver": {"value": "medium"}, "release-driver": {"value": "medium"}, "stack-driver": {"value": "medium"}}`.
- File then changed to coder `max`, cr-driver `high`: live `playbook` shows `max` and `high`;
  `playbook --batch batch-01` shows `coder ... effort=low [repository]` and `cr-driver ... effort=medium`.
- `handoff` and `take` print `team: coder effort=low [repository]`.
- Record with its `effort` entry removed (a record made before the key): `playbook --batch batch-01`
  exit 0 with no `effort` on any line. (`handoff` then prints `team: coder ` with nothing after: an effect
  of the hand edit, since a real older record cannot hold a role set by effort alone.)
- A batch opened with no `chantier.yaml` (section 3b): `effort=medium` on the four Driver lines only.

Board save keeping an `effort` line and the Griller's `--effort`, by targeted tests from the worktree:
`uv run --no-sync python -m pytest -q -p no:cacheprovider` on `test_playbook_layers.py`,
`test_playbook_config.py`, `test_board_config.py`, `test_board_griller.py` with
`-k "effort or configuration_is_written or command_line_holds or valid_file or shipped"` ->
`24 passed, 70 deselected in 11.06s`.

## 4. The shipped host rows and cards say what the specification asks, sections 4 and 5 (71600ca): PASS

Command: `chantier host effort-at-start` on claude, t3code, copilot (section 4), all `(untested)`:

```
claude:  pass it as the `effort` parameter of `Agent`; none printed: none, but a Driver's worker.
         A Driver passes each worker an effort: the role's when printed, else `medium`, the host's default; a worker given none takes the Driver's.
t3code:  A Driver (`delegate_task`), when printed: `target.options: {"effort": "<value>"}`; with model `inherit`, `target` holds provider and options alone.
         No `effort` option for that provider in `orchestrator_capabilities`: start without it and say one line naming role, effort and provider.
         A Driver passes each worker an effort: the role's when printed, else `high`, the host's default; one given none takes the Driver's.
         A worker's goes as `Agent`'s `effort`; any `delegate_task` child, of any role, gets it as `target.options`.
copilot: None: chantier has no means on this host to start an agent with an effort.
         The configuration check refuses `effort` under `hosts.copilot.roles`: none is printed, none is passed.
```

Read in the diff `git -C <worktree> diff 1e2d4754 71600ca5`: `topics/cr-workers.md` ("Start each worker with
the `team:` lines' agent, model and effort, as printed (... no effort: `host effort-at-start` ...)"), reached
from `cr-driver.md` line 32 (`help cr-workers`); `concepts.md`, `foreman.md`, `stack-driver.md`,
`chief-of-staff.md`, `configure.md`, `topics/config.md` and `roles.yaml` agree; the start rows of claude and
t3code point to `effort-at-start`; the Copilot start rows keep "no model, no effort";
`config/chantier.defaults.yml` ships `medium` on the four Drivers for claude and t3code only.
No file under `agents/` or `com.github.copilot/agents/` changed.

## 5. `evidence/effort-inheritance.md`: the cited transcript lines hold the efforts (71600ca): PASS

Commands: `python work/verifier/transcripts.py`, `line14.py`, `calls.py`, reading `~/.claude/projects`
read-only (`verifier/evidence/transcripts.txt`).

The seven cited lines are `api-request-blob` records holding `"output_config":{"effort":...}`:

| session | line | effort |
| --- | --- | --- |
| e4bc3800 | driver:14, worker:14 | medium, medium |
| e69a87b3 | driver:14, worker:14 | low, low |
| 3e7f04f5 | session:22, agent-a60ac306d5eb0951f:14 | medium, medium |
| 922b86e2 | agent-ac38050106a2e997f:14 | medium |

Starts: in e4bc3800 a session at `high` started the driver with `effort: medium`; in e69a87b3 a session at
`high` started it with `low`; both drivers' `Agent` calls for their worker passed neither `effort` nor
`model`, and the worker ran at the driver's effort. 3e7f04f5 and 922b86e2 starts passed none and the child
ran at the parent's `medium`. Model `claude-sonnet-5-5`, version 2.1.332.
`claude --help` lists `(low, medium, high, xhigh, max)`.

Not re-readable by me: what the file says of T3 Code's `orchestrator_capabilities` (default `high`,
`ultrathink`, `inheritedOptions`): UNVERIFIED.

## 6. Not provable before the closing eval

- UNVERIFIED: that a Driver started by these cards runs at `medium` and its workers keep the default.
- UNVERIFIED: the five values against each host.

The PR's Known gaps says both.

## 7. The PR description (71600ca): FAIL

Read: `gh pr view 573` (OPEN, draft, `headRefOid` 71600ca5..., `baseRefOid` 1e2d4754...); the posted body
equals `work/pr-body.md` but for a trailing newline. Rendering judged from the source only: the rendered
page was not viewed.

### 7a. The Deliverables `yaml` example is refused as written: FAIL

The block, written exactly as printed in the description to a project's `chantier.yaml` (section 0):

```
hosts:
  claude:
    roles:
      cr-driver: {effort: default}   # no effort passed: the host's own default
      coder: {effort: low}           # low | medium | high | xhigh | max
```

`chantier playbook` at 71600ca:

```
exit 2
playbook: the configuration (chantier.yaml) is not valid (1 problems)
chantier.yaml:4: flow mappings (`{}`) are not accepted: use a block mapping
```

A reader who copies the example gets an invalid configuration. Fix: block mappings.

### 7b. Known gaps gives a stale test time: FAIL

The description says "the tests ran in 188 s on the machine used". `grep -n "188 s\|267" work/coder/r2.md work/coder/r3.md`:

```
r2.md:29:- `just check`: pass (3781 passed, 39 skipped, tests 188 s; release-notes ok).
r3.md:25:- `just check`: pass (3796 passed, 39 skipped, tests 267 s; release-notes ok).
```

188 s is the run before the rebase; the later run on the final code (the 3796 count the description's own
Test plan cites) took 267 s. The gap understates the time by about 80 s, against a project rule that
budgets the suite's time.

The other statements checked agree with the diff (reset behaviour, a batch already open keeps none, Copilot
refused, the Griller gets the effort, the two briefs' budgets +100 bytes, web board out of scope).

## Gates (not run again, as asked)

- `work/eval-dry-run-71600ca.log`, first line `uv run --locked python evals/kit/dry_run.py`, last line
  `dry run: 35 of 35 cases as expected`.
- `handoff` notes: `before first push at 71600ca: just check: pass`, `just eval-dry-run: pass`. There is no
  `just check` log in `work/`; its counts are in `work/coder/r3.md`.
- `gh pr checks 573`: five checks, all `pending` when last read: not judged.
- No long gate run.

## Verdict

NOT VERIFIED

---

# Second pass: the posted description of PR 573 alone (71600ca)

Head: 71600ca5b8a21434fa4505e347f3c36df1a3350d (`git rev-parse HEAD`; `git status --short` empty; `gh pr view 573`
`headRefOid` the same, OPEN, draft). No gate run. Claims 1 to 6 above are carried from 71600ca: same head.
This pass replaces the verdict above; claim 7 is judged again. Rendering judged from the source only.

The posted body (`verifier/pr-body-posted-2.md`) equals `work/pr-body.md`. Its diff from the body judged before
(`diff verifier/pr-body-posted.md verifier/pr-body-posted-2.md`) is: the yaml block, the test time, the Evidence,
Verified and CI boxes (now ticked), and one trailing blank line. No `STALE` mark.

## 8. The yaml example is accepted as written (71600ca): PASS

`python verifier/yaml_example.py verifier/pr-body-posted-2.md <worktree> scratch/yaml-example` (the block taken
from the posted body, written to a throwaway project's `chantier.yaml`, then `chantier playbook`):

```
exit 0
playbook: chantier.yaml, valid, host claude
coder: agent=chantier:coder model=(its file's) effort=low [repository] escalation=opus (claude-opus-5-5, Claude Opus 5.5)
cr-driver: agent=chantier:cr-driver model=(its file's) effort=(none) [reset in repository]
qa-driver: agent=chantier:qa-driver model=(its file's) effort=medium
release-driver: agent=chantier:release-driver model=(its file's) effort=medium
stack-driver: agent=chantier:stack-driver model=(its file's) effort=medium
```

## 9. The test time (71600ca): PASS

The description says the final code's tests ran in 267 s and the previous code was not timed.
`work/coder/r3.md:25`: `just check: pass (3796 passed, 39 skipped, tests 267 s; release-notes ok)`, run on the
content then committed as 71600ca.

## 10. The Test plan boxes (71600ca): PASS

- CI: `gh pr checks 573`: `just check` (ubuntu, macos, windows), `just eval-dry-run`, `just scenario`: all `pass`,
  run 47238733412. `gh api .../runs/47238733412/attempts/1/jobs`: `just scenario` `failure`, the four others
  `success`, all at 71600ca; `gh api .../runs/47238733412`: `2 success 71600ca...`. The first failure
  (`work/ci-47238733412.log:243`): `surface-board (github): another session's seat take ends A's watcher with the
  seat line`, 394/395. The box says exactly this.
- Evidence: `evidence/playbook-before-after.txt` was written at 00:42, before the commit 71600ca (01:29) and the
  rebase onto 1e2d475 (01:13), and names no SHA. Reproduced by me: `verifier/evidence_run_at_head.py` (the Coder's
  `scratch/evidence_run.py` with the base archive set to `1e2d4754`) on the worktree at 71600ca ->
  `verifier/evidence/playbook-at-71600ca.txt`; `diff` with the evidence file: IDENTICAL. So the box's outputs are
  those of 1e2d475 and 71600ca: base no `effort`; head `effort=medium` on the four Driver lines only; set, reset
  and refused values as described.
- Verified: the four things it names are claims 1 to 5 above.
- Review and local gates: match the `handoff` notes (`r3 approved at 54dd7ab8, committed as 71600ca5`;
  `before first push at 71600ca: just check: pass`, `just eval-dry-run: pass`).

## 11. Nothing else claims more than was proved (71600ca): PASS

No other line of the body changed since claim 7. One limit, as in claim 5: the T3 Code capability readings (model
default `high`, `ultrathink`, Opus default `medium`) rest on `evidence/effort-inheritance.md`; I did not re-read
them from the host.

## Verdict

VERIFIED
