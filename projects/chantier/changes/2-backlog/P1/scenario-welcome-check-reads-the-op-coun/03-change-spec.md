# The scenario's welcome check reads its counts from protocol

Short name: welcome-ops. Destination: the running batch batch-35.

## Goal

Batch-30's retro: the scenario's check of the server's `welcome` frame hard-codes the number of
the server's ops, so each CR that adds an op breaks the scenario (CR-449, then CR-458). The check
reads the count from the protocol module at the head under test instead, and a Driver whose change
touches the protocol runs the scenario's unit that holds this check before its push.

## What changes

### `scenario/run_scenario.py`, `board_api`

Today (around line 2049):

```python
check("the WebSocket with the cookie from the board's own origin gets `welcome`: protocol 1, "
      "the 28 ops and 8 topics, the server's PID as the probe's",
      welcome.get("protocol") == 1 and len(welcome.get("ops", [])) == 28
      and len(welcome.get("topics", [])) == 8 and "board.get" in welcome["ops"]
      and welcome["server"]["pid"] == seen.get("pid"), str(welcome)[:300])
```

- `board_api` imports `chantier.board.api.protocol` from the checkout under test, as the other
  cases of the file do (`sys.path.insert(0, str(SKILL / "scripts" / "cli" / "src"))`, then
  `from chantier.board.api import protocol`), so the count is the shipped module's at the head
  under test, not a copy.
- The ops count is `len(protocol.OPS)` in place of `28`. The topics count, hard-coded the same way
  (`8`), is read from `len(protocol.TOPICS)` likewise: same defect, same module, the request's
  intent (no literal count that a protocol change must update by hand).
- The check's text names no number: "…gets `welcome`: protocol 1, the ops and topics of
  `protocol.OPS` and `protocol.TOPICS`, the server's PID as the probe's" (wording free, no figure).
- The rest of the check is kept: `protocol == 1`, `"board.get" in welcome["ops"]`, the PID equal
  to the probe's.

### `scenario/README.md`

The `surface-board` paragraph on the server's API (CR-406, around line 651) says "(the 28 ops, the
8 topics, the probe's PID)"; it says instead that the ops and topics counted are those of
`protocol.OPS` and `protocol.TOPICS`, with no figure.

### The Driver's run of the scenario unit before its push

A project rule, not a card (cards are the same for every project): one sentence in
[CONTRIBUTING.md](CONTRIBUTING.md), "Daily work", next to the bullet on `just scenario`: a CR whose
change touches the server's protocol (`skills/chantier/scripts/cli/src/chantier/board/api/protocol.py`
or `protocol.json`) runs the scenario unit `surface-board`
(`uv run --locked python scenario/run_scenario.py --unit surface-board`) before its first push,
in a batch the Driver included. See open question 1: this contradicts the current pre-push rule.

## Decisions (02-answers.md)

- welcome-ops-Q1: « Oui, batch-35 »: the request as filed, no choice left to the user; grilled
  enough; no spec critic (small defect fix, the tests prove it); destination the running batch
  batch-35. Applied above: both parts of the request, nothing added beyond the topics count, which
  is the same hard-coded figure in the same check.

## Out of scope

- Any other figure the scenario or the tests hard-code (the in-process test
  `test_server_api_ws.py::test_the_welcome_names_the_ops_and_topics…` already compares with
  `protocol.OPS` and `protocol.TOPICS`).
- The claims files of past releases (`evals/results/claims-v0.15.0.md`), history kept as written.
- Any change to the protocol, the server or the cards.

## Evidence

- `grep -n "== 28\|== 8\b\|28 ops\|8 topics" scenario/run_scenario.py scenario/README.md` finds
  nothing at the head.
- `uv run --locked python scenario/run_scenario.py --unit surface-board` passes, the welcome check
  among its passes.
- A proof that the count follows the module: with one op added to `OP_ARGS` in a scratch copy of the
  worktree (never committed), the `surface-board` unit's welcome check still passes; or, equivalently
  argued in the hand-back, the check holds no literal count.
- `just check-changed <base>` green; the pipeline's `just scenario (ubuntu-latest)` job green at the
  PR's head (the long gate: the CR changes the scenario).
- CONTRIBUTING.md holds the rule sentence (if open question 1 keeps it there).

## Open questions for the Chief of Staff

1. The request's second part ("a Driver whose change touches the protocol runs the scenario unit
   before its push") contradicts AGENTS.md and CONTRIBUTING.md today: "The PR's CI is this
   project's pre-push gate … runs neither `just check` nor `just eval-dry-run` before the first
   push", and "In a batch, CI alone runs it … not the Driver". With the count read from the module,
   the defect the rule guarded against is gone. Keep the rule (then AGENTS.md's pre-push bullet
   names it as a second exception, beside the empty-cache run), or drop it as made moot by the first
   part?
2. Where the rule lives if kept: CONTRIBUTING.md "Daily work" (proposed) and AGENTS.md's pre-push
   bullet, or AGENTS.md alone?
