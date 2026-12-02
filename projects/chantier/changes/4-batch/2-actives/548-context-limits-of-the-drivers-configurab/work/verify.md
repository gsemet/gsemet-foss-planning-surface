Head: cab4527231b9be9952f7dae6009ef50fc7be1ebc

# CR-548 verification (Verifier, round 2)

Every claim below was judged at `cab4527` (the worktree's HEAD, equal to the PR's head on the
forge: `git ls-remote origin chantier/batch-33/cr-548-...` and `gh pr view 527 --json headRefOid`
both give `cab4527231b9be9952f7dae6009ef50fc7be1ebc`).

Method: `work/verifier/harness.py` builds throwaway git repositories under `work/scratch/w/` and runs
`uv run --no-sync --project <worktree> chantier <args>` with the scratch repository as its working
folder (no `--project`, no `CHANTIER_ROOT`, host `claude`, `CHANTIER_CLAUDE_PROJECTS` and
`CHANTIER_CONFIG_HOME` inside the scratch folder; the scenario's fake `gh` first on PATH). Its full
log, home folder replaced by `~`, is `work/verifier/harness.log`; the lines quoted below are from it.
The scratch folder `work/scratch/w/` was removed at the end. The live planning folder was never a
target.

## Gates and CI (cited, not rerun)

- Long gate at cab4527: `work/gates/20261202-090336.log`, first line
  `gate CR-548 branch chantier/batch-33/cr-548-drivers-autocompact-at-300k-a-400k-maxim head cab4527231b9be9952f7dae6009ef50fc7be1ebc`,
  last line `result: pass at cab4527231b9be9952f7dae6009ef50fc7be1ebc`; `handoff CR-548` prints
  `long gate: just scenario passed at cab4527 (Windows, local)` and `[x] long gate passed` at that
  head. Not rerun.
- CI at cab4527: `gh pr view 527 --json statusCheckRollup` gives `just check` (ubuntu, macos,
  windows), `just scenario (ubuntu-latest)` and `just eval-dry-run (ubuntu-latest)`, all
  `COMPLETED SUCCESS`.

## 1. Settings (S1, S8, S9)  -- PASS at cab4527

`playbook --context`, no `chantier.yaml` (exit 0):

```text
context.autocompact 300000 from config/chantier.defaults.yml
context.maximum 400000 from config/chantier.defaults.yml
On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
compaction: Claude Code: the Driver agent files (autoCompactWindow); Copilot: not set by chantier; T3 Code: not set by chantier
driver windows (Claude Code agent files): cr-driver 300000, stack-driver 300000, release-driver 300000, qa-driver 300000
applies from each Driver's next take
measured by: round, note, phase release, lease O-k renew, stack
```

Repository `chantier.yaml` `context:\n  maximum: 200000` (exit 0): value, source and layer, W1:

```text
context.maximum 200000 from chantier.yaml [repository]
...
context warning: autocompact 300000 is at or above maximum 200000: the maximum would end a Driver before its host compacts it
```

`context.autocompact: 0` and `context.autocompact: many`: refused, exit 2:

```text
playbook: the configuration (chantier.yaml) is not valid (1 problems)
chantier.yaml:2: context: "autocompact" is a whole number, 1 or more, found "0"
```

W2 (`autocompact: 250000`): `context warning: autocompact 250000 does not reach the plugin's agent of cr-driver, stack-driver, release-driver, qa-driver (window 300000): set it through your own agent's file (the role's agent: key)`.
W3 (`autocompact: 50000, maximum: 60000`): W2 and `context warning: autocompact 50000 is outside Claude Code's range, 100000 to 1000000 (capped at the model's window)`.
W2 silent for a user's own agent (`hosts.claude.roles.cr-driver.agent: my-driver`): the windows line
says `cr-driver my-driver (its own file)` and W2 names only `stack-driver, release-driver, qa-driver`.

Plain `playbook` and `playbook --batch batch-01` (maximum 200000), each exit 0, print after `limits:`:

```text
limits: specifying 4, markers 0; batch slots 4
context: autocompact 300000, maximum 200000 [repository]
On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
context warning: autocompact 300000 is at or above maximum 200000: the maximum would end a Driver before its host compacts it
```

`open <two CRs> --slots 3 --default-branch main` with W1 set: exit 0, the batch opened, W1 right
after the `next:` line:

```text
opened batch-01 on claude: 2 CRs, 3 slots, parallel, steering foreman
next: complete the brief .agents/changes/4-batch/brief.md, then start the Foreman: ...
context warning: autocompact 300000 is at or above maximum 200000: the maximum would end a Driver before its host compacts it
CR-101 Long context one: ...
```

## 2. Recording and the `context:` line (S3, S4, S5, S6)  -- PASS at cab4527

- `take CR-101 --epoch 1` records `context_limits = {'autocompact': 300000, 'maximum': 200000, 'layer': 'repository'}` (read from the scratch `batch.json`).
- `note CR-101` at 4240 tokens: `context: 4240 tokens (agent agent-CR-101); autocompact 300000 (Claude Code compacts), maximum 200000 [repository]`
- `note CR-101` at 250000 tokens: `context: 250000 tokens (agent agent-CR-101); autocompact 300000 (Claude Code compacts), maximum 200000 [repository]; maximum reached`
- Applies from the next take: after `chantier.yaml` changed to `autocompact: 250000` (maximum back to the default), `note CR-101` still prints `maximum 200000 [repository]; maximum reached`; the next `take CR-102` records `{'autocompact': 250000, 'maximum': 400000, 'layer': 'defaults'}`.
- A window that differs: `note CR-102` at 5000 tokens: `context: 5000 tokens (agent agent-CR-102); autocompact 300000 (Claude Code compacts) (setting 250000 does not reach this agent), maximum 400000` (no layer: the maximum is the shipped default).
- An entry with no recorded limits (removed by hand from the scratch `batch.json`): `... maximum 400000 (current settings)`.
- `not measured` carries the limits: `note CR-101` after `agents set CR-101 -`: `context: not measured (no agent recorded); autocompact 300000 (Claude Code compacts), maximum 4000 [repository] (current settings)`.
- `round CR-102 --lease 1` prints the line (`context: 5000 tokens (agent agent-CR-102); ... maximum 4000 [repository] (current settings); maximum reached`).
- `phase CR-101 review inspector`, `phase CR-101 gate scenario`, `phase CR-101 coder`: each exit 0, output `ok` alone.
- Release alone (second scratch project): `take CR-101` (kind `release`), `agents set`, then `phase CR-101 release tag v1.1.0`: `ok` / `context: 7000 tokens (agent agent-CR-101); autocompact 300000 (Claude Code compacts), maximum 400000`; `phase CR-101 review inspector` on the same CR: `ok` alone.
- QA order: `order qa` gives `O-2`; with `maximum: 4000`, `agents set O-2 agent-qa --epoch 1` then `lease O-2 renew --lease 1` (exit 0): `lease 1 of O-2: live until ...` / `context: 4240 tokens (agent agent-qa); autocompact 300000 (Claude Code compacts), maximum 4000 [repository]; maximum reached`.
- `lease CR-102 renew --lease 1` (a CR unit): one line, `lease 1 of CR-102: live until ... (renewed ...)`, no `context:` line.
- The scenario's `context_limits` case (`scenario/run_scenario.py` 7223 to 7271) asserts the same for `open`, `take`, `note` and `lease O-k renew`; it passed in the long gate above.

Observation (not a failure): with no agent recorded the line cannot find the unit's record, so it
says `(current settings)` even though the CR entry holds its take's limits.

## 3. Cards and agent files (S2, S6, S7)  -- PASS at cab4527

- `git grep -nE "115[,_]?000|130[,_]?000" -- skills/ scenario/ docs/ evals/ AGENTS.md ':!docs/release-notes' ':!evals/results'`: no output, exit 1.
- `grep -n autoCompactWindow agents/*.md`: `cr-driver`, `qa-driver`, `release-driver`, `stack-driver` carry `300000`; `coder`, `conflict-resolver`, `debugger`, `demo-explorer`, `inspector`, `investigator`, `retro-critic`, `spec-critic`, `spec-writer`, `verifier` (ten) carry `200000`; `board-griller.md` has none (count 0).
- `qa blocked context`: `qa-driver.md:19` (the end clause on `; maximum reached`), `routing.md:17` (QA driver -> Foreman row), `topics/ask-lines.md:18` (`On qa blocked context: no ask; relaunch the QA order`).
- `uv run --no-sync --project . pytest -q test_brief_bytes.py test_playbook_layers.py test_context_limits.py test_context_line.py test_limits.py test_board_config.py test_cli_runs.py`: `136 passed in 58.33s` (includes `test_the_driver_agent_files_carry_the_shipped_autocompact_and_the_others_200000`). `BRIEF_BYTES["qa-driver"]` 3,300 -> 3,500 (`git diff HEAD~1`).

## 4. Board (section 5)  -- PASS at cab4527

A scratch surface (`surf/projects/demo/chantier.yaml`: `autocompact: 250000`, `maximum: 200000`),
board started with `chantier serve --port 0 --stop-idle --host 127.0.0.1` from the surface.

- `config.get` (`POST /api/v1/call/config.get`, private key): `limits` holds the four keys
  `specifying.parallel`, `batch.slots`, `context.autocompact` (250000, `surface project`,
  `projects/demo/chantier.yaml`), `context.maximum` (200000, `surface project`); `context_warnings`
  holds W1 and W2.
- A save, `config.put` `{key: context.maximum, value: 180000}` with `base_sha256`: `ok: true`, lines
  `wrote projects/demo/chantier.yaml`, `context.maximum 200000 -> 180000: applies from each Driver's next take`,
  then W1 (`autocompact 250000 is at or above maximum 180000`) and W2; the file then holds
  `maximum: 180000`; the journal gained one `config@1` line (`source: board`, `key: context.maximum`,
  `old: 200000`, `new: 180000`).
- `config.put` `{key: context.autocompact, value: 0}` (dry run): refused, 409,
  `projects/demo/chantier.yaml:2: context: "autocompact" is a whole number, 1 or more, found "0"`.
- Screenshot: `work/verifier/evidence/limits-tab-cab4527.png`. Caption: "cab4527: the board's
  Configuration page, Limits tab (English), with the four rows (CRs specified at once, Slots of a
  new batch, Driver autocompact, Driver maximum), W1 and W2 above them and the S2 limit sentence in
  the autocompact row's text." Captured by `work/verifier/shot.py` (headless Chrome, clipped to the
  `.config` element). Opened and looked at: no path, username or home folder shows ("Files read"
  is folded).
- Stop: `POST http://127.0.0.1:55737/api/v1/call/server.stop` with `X-Chantier-Board-Key: <key>`
  answered `{"ok":true,"status":200,"data":{"stopping":true,"pid":23740}}`; then the `server` entry
  was gone from the scratch `surf/.git/chantier/server.json` and the address no longer answered
  (`URLError`); the `serve` process exited 0.

## 5. Docs  -- PASS at cab4527

- The S2 sentence: `playbook --context`, plain `playbook` (section 1), the board's autocompact text
  (`en-board.js:79`, screenshot), `docs/agents-and-models.md:184`, `docs/proofs/claude-code.md:341`,
  `docs/tutorial-claude-code.md:245`, `docs/web-board.md:132`, `configure.md:15`.
- `docs/agents-and-models.md` 191 to 195: the host matrix, row for row the specification's; 207 to
  217: the four known gaps of the specification.

## 6. The PR description  -- FAIL at cab4527

Read from the forge (`gh pr view 527 --json body`) and compared with `pr-body.md`
(`diff` shows three changed hunks: `pr-body.md` was updated, the forge's body was not).

- Inconsistent with the diff: the posted body says ``BRIEF_BYTES["qa-driver"]` rises from 6,400 to
  6,500 bytes, 100 bytes``; the diff at cab4527 changes it from `3_300` to `3_500`
  (`pr-body.md` has the right figures, unposted).
- Proofs that do not name the head: the posted Test plan says `Local gates at 0cfc396 ...` and
  `Review: approved at d67855b (committed as 0cfc396)`, with no `carried from` reason; the head is
  cab4527, reached through two rebases with conflicts (`handoff`: `move cf72b79..cab4527 (conflict)`).
- A claim stated as fact that the real output contradicts (posted body and `pr-body.md` alike):
  "With a repository `chantier.yaml` that sets `context.maximum: 200000`" shows
  `context.maximum 200000 from chantier.yaml [surface project]`; a repository `chantier.yaml`
  prints `[repository]` (section 1 above).
- Not a failure, for the Driver: the Known gaps bullet "No screenshot of the board's Limits tab ...
  yet" can now take `work/verifier/evidence/limits-tab-cab4527.png`; `pr-body.md`'s Test plan says
  `just scenario` passed "at an earlier head", while it also passed at cab4527 (gate log above).

## Left in place

`work/scratch/v/` is an earlier Verifier's (stopped at cf72b79): its board's `server.json` still
names PID 9704 on 127.0.0.1:53297, which no longer runs and does not answer. I did not touch it.

NOT VERIFIED
