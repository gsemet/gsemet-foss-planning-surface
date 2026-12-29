# CR-703 matrix probe, round 2: VERIFIED (6 of 6 cells; 2 shipped-default cells more)

Head: 51d3b375d7c3e63c66aeab835b10272901e1b64d
open: none

| Cell | Batch's host -> claiming host | Expected | Result |
|---|---|---|---|
| c1 (d1: no user file) | claude -> t3code | moves | PASS |
| c2 (d2: no user file) | t3code -> claude | moves | PASS |
| c3 | claude -> claude | nothing new | PASS |
| c4 | t3code -> t3code | nothing new | PASS |
| c5 | claude -> copilot | stays, one line with the reason | PASS |
| c6 | copilot -> t3code | stays, one line with the reason | PASS |

How each cell ran (`verifier/probe_matrix.py`, the worktree's own package, `uv run --no-sync --project <worktree> chantier ...`, never pushed head):
- A new scratch git repository per cell, under `work/scratch/m` (removed after the run). Every id is made up. Empty scratch HOME, config home, transcript folder and T3 Code store: nothing of the real batch or surface is read.
- Session's host by the host's own variables, `CHANTIER_HOST` unset: claude `CLAUDE_CODE_ENTRYPOINT=claude-desktop` and `CLAUDE_CODE_SESSION_ID`; t3code `T3CODE_THREAD_ID` (with `CLAUDE_CODE_ENTRYPOINT=t3-code`); copilot `COPILOT_CLI=1` and `COPILOT_AGENT_SESSION_ID`.
- On the batch's host: `file A`, a spec written, `open <folder> --default-branch main`, `foreman set s-typed-1 --epoch 1`, `foreman transcript <id> --epoch 1`.
- On the claiming host: `foreman set s-typed-2 --epoch 2` (the judged call; batch.json read before and after), then `foreman transcript <id> --epoch 2` and `host start-driver`.

"Nothing new": the `next:` line of the same-host and stays cells is the base's text; `git diff origin/main...HEAD -- .../commands/seat.py` (merge base 27bee4ccf92d50af5f7550b81d59b09606ae1270) only appends to it on a move. The `recorded this session's own thread id` line on T3 Code is the base's too.

Seen, per the specification's part 4 and no fault: in c5 and c6, `foreman transcript` records on the new claim the host of the session (copilot, t3code) while the batch keeps its own host.


```yaml
hosts:
  claude:
    roles:
      coder:
        agent: claude-coder
    timing:
      steering_wake: 40m
  t3code:
    roles:
      coder:
        agent: t3-coder
    timing:
      steering_wake: 20m
  copilot:
    timing:
      steering_wake: 50m
```

## c1: claude -> t3code, expected moves: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman made-up-t3code-2 epoch 2
recorded this session's own thread id ($T3CODE_THREAD_ID), not s-typed-2
host: batch-01 moved from claude to t3code
warning: no user file sets a model for any role on t3code: the shipped lists apply ($CHANTIER models shows them)
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole; if the brief's `=== host rows:` line does not name t3code, run $CHANTIER brief foreman --batch batch-01 --epoch 2 again and read its file whole
```

batch.json before: `{"host": "claude", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude"]}`

batch.json after: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["claude"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript', 'host', 'playbook', 'timing']`

`host` events: `[{"t": "2026-12-29T00:43:59Z", "actor": "foreman", "kind": "host", "cr": null, "host": "t3code", "old": "claude", "epoch": 2}]`

Then `foreman transcript made-up-t3code-2 --epoch 2`:

```text
transcript made-up-t3code-2
```

batch.json after it: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["claude", "t3code"]}`

Then `host start-driver`:

```text
host: t3code (batch-01)
start-driver: Start a Driver or a worker (proved)
  A Driver, from the steering session: `delegate_task` with `task: <prompt>`, `mode: "async"`, `isolation: "shared"`, `title`, `role`.
  `target: {providerInstanceId, model}` for the printed pair, `options` for an effort (`effort-at-start`); keep `taskId`, `childThreadId`.
  Driver's first call in chantier's repo, before the shorter `AGENTS.md`: 69.9k tokens; no setting cuts it: `docs/proofs/t3code.md#start-driver`.
  A worker (the Demo driver too), brief unchanged: ways below; no `chantier:<role>` type: native subagent (never tried here), else `delegate_task`; note which.
  way: Agent (proved)
    Every worker but the next way's: `subagent_type: "chantier:<role>"`, also for a bare role name or no agent printed, `run_in_background: false`.
    An agent the user named is passed as printed; a printed model that `Agent`'s `model` offers goes there (see `model-at-start`).
    No model printed (the user's agent): no `model`, its file's runs. `inherit`: `delegate_task` with no model, so the parent's model runs.
    Its `effort`: see `effort-at-start`.
  way: delegate_task (untested)
    A worker only for another provider's model, an id no listed `Agent` alias names, `inherit`, or a provider with no native subagent tool.
    `target` with that exact model, `mode: "wait"` or `"async"`, `isolation: "shared"`; say why in the Driver's note.
    This path was never tried for real here.
```

Checks: one next: line, last: ok; one host: line, moved: ok; record host is the new one: ok; next: names brief foreman and the new host: ok; one host event: ok; old claim got the old host: ok; new claim carries the new host: ok; team of the new host: ok; timing changed: ok

## c2: t3code -> claude, expected moves: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman s-typed-2 epoch 2
host: batch-01 moved from t3code to claude
warning: no user file sets a model for any role on claude: the shipped lists apply ($CHANTIER models shows them)
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole; if the brief's `=== host rows:` line does not name claude, run $CHANTIER brief foreman --batch batch-01 --epoch 2 again and read its file whole
```

batch.json before: `{"host": "t3code", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["t3code"]}`

batch.json after: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["t3code"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript', 'host', 'playbook', 'timing']`

`host` events: `[{"t": "2026-12-29T00:44:05Z", "actor": "foreman", "kind": "host", "cr": null, "host": "claude", "old": "t3code", "epoch": 2}]`

Then `foreman transcript made-up-claude-2 --epoch 2`:

```text
transcript made-up-claude-2
```

batch.json after it: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["t3code", "claude"]}`

Then `host start-driver`:

```text
host: claude (batch-01)
start-driver: Start a Driver or a worker (proved)
  `Agent` with `subagent_type: chantier:<role>`; `run_in_background: true` for a Driver.
  `model`: the first start value of the `model:` line of `brief`'s start block, none for `(its file's)`; `effort`: see `effort-at-start`.
```

Checks: one next: line, last: ok; one host: line, moved: ok; record host is the new one: ok; next: names brief foreman and the new host: ok; one host event: ok; old claim got the old host: ok; new claim carries the new host: ok; team of the new host: ok; timing changed: ok

## c3: claude -> claude, expected same: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman s-typed-2 epoch 2
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole
```

batch.json before: `{"host": "claude", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude"]}`

batch.json after: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript']`

`host` events: `[]`

Then `foreman transcript made-up-claude-2 --epoch 2`:

```text
transcript made-up-claude-2
```

batch.json after it: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude", "claude"]}`

Then `host start-driver`:

```text
host: claude (batch-01)
start-driver: Start a Driver or a worker (proved)
  `Agent` with `subagent_type: chantier:<role>`; `run_in_background: true` for a Driver.
  `model`: the first start value of the `model:` line of `brief`'s start block, none for `(its file's)`; `effort`: see `effort-at-start`.
```

Checks: one next: line, last: ok; host: lines as expected: ok; no warning: ok; next: has no move clause: ok; host, timing, team unchanged: ok; no host event: ok

## c4: t3code -> t3code, expected same: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman made-up-t3code-2 epoch 2
recorded this session's own thread id ($T3CODE_THREAD_ID), not s-typed-2
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole
```

batch.json before: `{"host": "t3code", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["t3code"]}`

batch.json after: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["t3code"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript']`

`host` events: `[]`

Then `foreman transcript made-up-t3code-2 --epoch 2`:

```text
transcript made-up-t3code-2
```

batch.json after it: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1200, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "t3-coder", "claim_hosts": ["t3code", "t3code"]}`

Then `host start-driver`:

```text
host: t3code (batch-01)
start-driver: Start a Driver or a worker (proved)
  A Driver, from the steering session: `delegate_task` with `task: <prompt>`, `mode: "async"`, `isolation: "shared"`, `title`, `role`.
  `target: {providerInstanceId, model}` for the printed pair, `options` for an effort (`effort-at-start`); keep `taskId`, `childThreadId`.
  Driver's first call in chantier's repo, before the shorter `AGENTS.md`: 69.9k tokens; no setting cuts it: `docs/proofs/t3code.md#start-driver`.
  A worker (the Demo driver too), brief unchanged: ways below; no `chantier:<role>` type: native subagent (never tried here), else `delegate_task`; note which.
  way: Agent (proved)
    Every worker but the next way's: `subagent_type: "chantier:<role>"`, also for a bare role name or no agent printed, `run_in_background: false`.
    An agent the user named is passed as printed; a printed model that `Agent`'s `model` offers goes there (see `model-at-start`).
    No model printed (the user's agent): no `model`, its file's runs. `inherit`: `delegate_task` with no model, so the parent's model runs.
    Its `effort`: see `effort-at-start`.
  way: delegate_task (untested)
    A worker only for another provider's model, an id no listed `Agent` alias names, `inherit`, or a provider with no native subagent tool.
    `target` with that exact model, `mode: "wait"` or `"async"`, `isolation: "shared"`; say why in the Driver's note.
    This path was never tried for real here.
```

Checks: one next: line, last: ok; host: lines as expected: ok; no warning: ok; next: has no move clause: ok; host, timing, team unchanged: ok; no host event: ok

## c5: claude -> copilot, expected stays: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman s-typed-2 epoch 2
host: batch-01 stays on claude: a batch does not move to or from copilot
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole
```

batch.json before: `{"host": "claude", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude"]}`

batch.json after: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript']`

`host` events: `[]`

Then `foreman transcript made-up-copilot-2 --epoch 2`:

```text
transcript made-up-copilot-2
```

batch.json after it: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 2400, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "claude-coder", "claim_hosts": ["claude", "copilot"]}`

Then `host start-driver`:

```text
host: claude (batch-01)
start-driver: Start a Driver or a worker (proved)
  `Agent` with `subagent_type: chantier:<role>`; `run_in_background: true` for a Driver.
  `model`: the first start value of the `model:` line of `brief`'s start block, none for `(its file's)`; `effort`: see `effort-at-start`.
```

Checks: one next: line, last: ok; host: lines as expected: ok; no warning: ok; next: has no move clause: ok; host, timing, team unchanged: ok; no host event: ok

## c6: copilot -> t3code, expected stays: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: repository chantier.yaml (below).

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman made-up-t3code-2 epoch 2
recorded this session's own thread id ($T3CODE_THREAD_ID), not s-typed-2
host: batch-01 stays on copilot: a batch does not move to or from copilot
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole
```

batch.json before: `{"host": "copilot", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"claude": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "gpt": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}}}, "coder_agent": null, "claim_hosts": ["copilot"]}`

batch.json after: `{"host": "copilot", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"claude": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "gpt": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}}}, "coder_agent": null, "claim_hosts": ["copilot"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript']`

`host` events: `[]`

Then `foreman transcript made-up-t3code-2 --epoch 2`:

```text
transcript made-up-t3code-2
```

batch.json after it: `{"host": "copilot", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"claude": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "gpt": {"steering_wake": {"value": 3000, "layer": "repository", "src": "chantier.yaml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}}}, "coder_agent": null, "claim_hosts": ["copilot", "t3code"]}`

Then `host start-driver`:

```text
host: copilot (batch-01)
start-driver: Start a Driver or a worker (untested)
  `task`, `mode: background`, `agent_type: <agent>`; the plugin's agent is `chantier-<role>`; no model, no effort.
  `brief`'s start block names the agent; when it prints `agent: (generic)`, use `start-generic-agent` instead.
  This path was never tried for real here.
```

Checks: one next: line, last: ok; host: lines as expected: ok; no warning: ok; next: has no move clause: ok; host, timing, team unchanged: ok; no host event: ok

## d1: claude -> t3code, expected moves: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: no user file.

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman made-up-t3code-2 epoch 2
recorded this session's own thread id ($T3CODE_THREAD_ID), not s-typed-2
host: batch-01 moved from claude to t3code
warning: no user file sets a model for any role on t3code: the shipped lists apply ($CHANTIER models shows them)
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole; if the brief's `=== host rows:` line does not name t3code, run $CHANTIER brief foreman --batch batch-01 --epoch 2 again and read its file whole
```

batch.json before: `{"host": "claude", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["claude"]}`

batch.json after: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["claude"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript', 'host', 'timing']`

`host` events: `[{"t": "2026-12-29T00:44:33Z", "actor": "foreman", "kind": "host", "cr": null, "host": "t3code", "old": "claude", "epoch": 2}]`

Then `foreman transcript made-up-t3code-2 --epoch 2`:

```text
transcript made-up-t3code-2
```

batch.json after it: `{"host": "t3code", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["claude", "t3code"]}`

Then `host start-driver`:

```text
host: t3code (batch-01)
start-driver: Start a Driver or a worker (proved)
  A Driver, from the steering session: `delegate_task` with `task: <prompt>`, `mode: "async"`, `isolation: "shared"`, `title`, `role`.
  `target: {providerInstanceId, model}` for the printed pair, `options` for an effort (`effort-at-start`); keep `taskId`, `childThreadId`.
  Driver's first call in chantier's repo, before the shorter `AGENTS.md`: 69.9k tokens; no setting cuts it: `docs/proofs/t3code.md#start-driver`.
  A worker (the Demo driver too), brief unchanged: ways below; no `chantier:<role>` type: native subagent (never tried here), else `delegate_task`; note which.
  way: Agent (proved)
    Every worker but the next way's: `subagent_type: "chantier:<role>"`, also for a bare role name or no agent printed, `run_in_background: false`.
    An agent the user named is passed as printed; a printed model that `Agent`'s `model` offers goes there (see `model-at-start`).
    No model printed (the user's agent): no `model`, its file's runs. `inherit`: `delegate_task` with no model, so the parent's model runs.
    Its `effort`: see `effort-at-start`.
  way: delegate_task (untested)
    A worker only for another provider's model, an id no listed `Agent` alias names, `inherit`, or a provider with no native subagent tool.
    `target` with that exact model, `mode: "wait"` or `"async"`, `isolation: "shared"`; say why in the Driver's note.
    This path was never tried for real here.
```

Checks: one next: line, last: ok; one host: line, moved: ok; record host is the new one: ok; next: names brief foreman and the new host: ok; one host event: ok; old claim got the old host: ok; new claim carries the new host: ok

## d2: t3code -> claude, expected moves: PASS

Judged SHA: 51d3b375d7c3e63c66aeab835b10272901e1b64d. Config: no user file.

Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`

```text
foreman s-typed-2 epoch 2
host: batch-01 moved from t3code to claude
warning: no user file sets a model for any role on claude: the shipped lists apply ($CHANTIER models shows them)
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 2 and read its file whole; if the brief's `=== host rows:` line does not name claude, run $CHANTIER brief foreman --batch batch-01 --epoch 2 again and read its file whole
```

batch.json before: `{"host": "t3code", "epoch": 1, "timing": {"general": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 1800, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["t3code"]}`

batch.json after: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["t3code"]}`

Top-level keys changed by the claim: `['foreman', 'foreman_epoch', 'foreman_transcript', 'host', 'timing']`

`host` events: `[{"t": "2026-12-29T00:44:43Z", "actor": "foreman", "kind": "host", "cr": null, "host": "claude", "old": "t3code", "epoch": 2}]`

Then `foreman transcript made-up-claude-2 --epoch 2`:

```text
transcript made-up-claude-2
```

batch.json after it: `{"host": "claude", "epoch": 2, "timing": {"general": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "columns": {"subagent": {"steering_wake": null, "cache_ttl": {"value": 300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": {"value": 1, "layer": "defaults", "src": "config/chantier.defaults.yml"}}, "session": {"steering_wake": {"value": 3300, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "cache_ttl": {"value": 3600, "layer": "defaults", "src": "config/chantier.defaults.yml"}, "ci_reruns": null}}}, "coder_agent": "no team recorded", "claim_hosts": ["t3code", "claude"]}`

Then `host start-driver`:

```text
host: claude (batch-01)
start-driver: Start a Driver or a worker (proved)
  `Agent` with `subagent_type: chantier:<role>`; `run_in_background: true` for a Driver.
  `model`: the first start value of the `model:` line of `brief`'s start block, none for `(its file's)`; `effort`: see `effort-at-start`.
```

Checks: one next: line, last: ok; one host: line, moved: ok; record host is the new one: ok; next: names brief foreman and the new host: ok; one host event: ok; old claim got the old host: ok; new claim carries the new host: ok
