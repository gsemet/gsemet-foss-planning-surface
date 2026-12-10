# The scenario's welcome check reads its counts from protocol

Short name: welcome-ops. Destination: the running batch batch-35.

## Goal

Batch-30's retro: the scenario's check of the server's `welcome` frame hard-codes the number of
the server's ops, so each CR that adds an op breaks the scenario (CR-449, then CR-458). The check
reads the count from the protocol module at the head under test instead, so a change to the
protocol no longer has to update a figure in the scenario by hand. The request's second part (a
Driver runs the scenario unit before its push) is dropped by the user's answer welcome-ops-Q2: the
CR fixes the test only.

## What changes

### `scenario/run_scenario.py`, `board_api`

Today (`board_api`, around lines 2052-2056):

```python
check("the WebSocket with the cookie from the board's own origin gets `welcome`: protocol 1, "
      "the 28 ops and 8 topics, the server's PID as the probe's",
      welcome.get("protocol") == 1 and len(welcome.get("ops", [])) == 28
      and len(welcome.get("topics", [])) == 8 and "board.get" in welcome["ops"]
      and welcome["server"]["pid"] == seen.get("pid"), str(welcome)[:300])
```

- `board_api` imports `protocol` from the checkout under test,
  `from chantier.board.api import protocol`, as the file's other functions import `chantier`
  modules (for instance `already_running`'s `from chantier.board.command import CHECKS, WATCHES`;
  `sys.path` holds `SKILL / "scripts" / "cli" / "src"`, inserted by the file as its other cases
  do, inserted again in `board_api` if it is not yet at that point of the run). The count is the
  shipped module's at the head under test, never a copy.
- The ops count is `len(protocol.OPS)` in place of `28`. The topics count, hard-coded the same way
  (`8`), is read from `len(protocol.TOPICS)` likewise: same defect, same check, same module.
- The check's text names no number: "…gets `welcome`: protocol 1, the ops and topics of
  `protocol.OPS` and `protocol.TOPICS`, the server's PID as the probe's" (wording free, no figure).
- The rest of the check is kept: `protocol == 1`, `"board.get" in welcome["ops"]`, the PID equal
  to the probe's.

### `scenario/README.md`

The `surface-board` paragraph on the server's API (CR-406, around line 651) says "(the 28 ops, the
8 topics, the probe's PID)"; it says instead that the ops and topics counted are those of
`protocol.OPS` and `protocol.TOPICS`, with no figure.

### No other file

No card, no AGENTS.md or CONTRIBUTING.md line: the pre-push rules stay as they are (welcome-ops-Q2).

## Decisions (02-answers.md)

- welcome-ops-Q1: « Oui, batch-35 »: the request as filed, no choice left to the user; grilled
  enough; no spec critic (small defect fix, the tests prove it); destination the running batch
  batch-35. Applied: the count read from `protocol`; the topics count, the same hard-coded figure
  in the same check, read the same way.
- welcome-ops-Q2: « Abandonner la règle »: the CR fixes the test only. Applied: no rule that a
  Driver runs the scenario unit before its push, nowhere (no card, AGENTS.md or CONTRIBUTING.md
  change).

## Out of scope

- The Driver's pre-push run of the scenario unit (dropped, welcome-ops-Q2).
- Any other figure the scenario or the tests hard-code (the in-process test
  `test_server_api_ws.py` already compares the welcome with `protocol.OPS` and `protocol.TOPICS`).
- The claims files of past releases (`evals/results/claims-v0.15.0.md`), history kept as written.
- Any change to the protocol, the server or the cards.

## Evidence

- `grep -n "== 28\|== 8\b\|28 ops\|8 topics" scenario/run_scenario.py scenario/README.md` finds
  nothing at the head.
- `uv run --locked python scenario/run_scenario.py --unit surface-board` passes, the welcome check
  among its passes.
- The check holds no literal count: its condition reads `len(protocol.OPS)` and
  `len(protocol.TOPICS)` from the module imported at the head under test (the diff shows it).
- `just check-changed <base>` green; the pipeline's `just scenario (ubuntu-latest)` job green at the
  PR's head (the long gate: the CR changes the scenario).

## Open questions for the Chief of Staff

None.
