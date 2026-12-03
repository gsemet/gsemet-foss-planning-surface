# Does a worker inherit its Driver's effort? (specification, section 5)

Run on 2026-12-04, before the change. Answer: **yes, on both hosts**.

`<session>` below is `~/.claude/projects/<project>/<session id>`.

## Claude Code 2.1.332, headless (`claude -p`, model `sonnet`, no user settings, no MCP)

The session started a "driver" subagent with the `Agent` tool's `effort`; the driver started a
"worker" subagent with no effort and no model. Read: the `"effort"` field of each transcript.

| Run | Session | Driver (spawn depth 1) | Worker (spawn depth 2, none passed) |
| --- | --- | --- | --- |
| driver at `medium`, session `--effort high` | `high` | `medium` | `medium` |
| driver at `low`, session `--effort high` (control) | `high` | `low` | `low` |
| no effort anywhere (the host's default) | `medium` | none run | `medium` (a depth-1 worker) |

Transcript lines (first line holding the field):

- medium run, session id `e4bc3800-9716-4cab-b424-04c15097cd4c`:
  `<session>/subagents/agent-aa8eb946f97252856.jsonl:14` (driver, `"effort":"medium"`),
  `<session>/subagents/agent-afaeafdb4d8757a7d.jsonl:14` (worker, `"effort":"medium"`).
- low run, session id `e69a87b3-0fdd-4719-85c1-f0168da0fd96`:
  `<session>/subagents/agent-a658e34284c839d56.jsonl:14` (driver, `"effort":"low"`),
  `<session>/subagents/agent-ad457d5db8400a4c0.jsonl:14` (worker, `"effort":"low"`).
- default run, session id `3e7f04f5-8b27-4779-8e18-88294252f647`:
  `<session>.jsonl:22` (session, `"effort":"medium"`),
  `<session>/subagents/agent-a60ac306d5eb0951f.jsonl:14` (worker, `"effort":"medium"`).

## T3 Code

This CR's own Driver was a `delegate_task` child at `effort: medium`
(`orchestrator_capabilities`: `inheritedOptions: [{"id":"effort","value":"medium"}]`, model
`claude-sonnet-5-5`, whose listed default is `high`). It started a native `Agent` worker (the
investigator) with no effort and no model.

- `<session>/subagents/agent-ac38050106a2e997f.jsonl:14`, session id
  `922b86e2-97a6-41f9-a78b-3aa99a20b323`: `"effort":"medium"`, model `claude-sonnet-5-5`.

The worker ran at the Driver's `medium`, not at its model's default `high`.

## What follows (effort-Q10, effort-Q12)

A Driver passes each worker an effort explicitly: the role's when `playbook` prints one, else the
host's default: `medium` on Claude Code (measured above), `high` on T3 Code
(`orchestrator_capabilities`' default for `claude-sonnet-5-5`).

## The values each host lists, seen in this run

- Claude Code `--effort`: `low`, `medium`, `high`, `xhigh`, `max`.
- T3 Code, Claude provider's `effort` option: `low`, `medium`, `high`, `xhigh`, `max`,
  **`ultrathink`** (one more than the five the check accepts). Default: `high` for
  `claude-sonnet-5-5`; `medium` for `claude-opus-5-5`, `claude-fable-5-2`, `claude-haiku-5-5`.
