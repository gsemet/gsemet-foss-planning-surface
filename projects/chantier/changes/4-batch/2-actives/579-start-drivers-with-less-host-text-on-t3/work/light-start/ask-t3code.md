# Ask to T3 Code: a lighter start for a delegated child

Not posted. Posting it waits for the owner's word.

## The problem

A child thread started by `delegate_task` on the Claude provider gets the whole of a main
session's prefix. Measured on 2026-12-04 (Windows, Claude Code 2.1.332, `claude-sonnet-5-5`), with
a one-command task: the first model call carries 62,200 tokens (26 tools, 73,000 characters of
tool definitions) or 68,600 tokens (20 tools, 92,000 characters, one tool, `Artifact`, being
37,500 of them), depending on whether an MCP server had connected by then. About 17,000 of those
are the project's own instructions; the rest is the host's. The child also gets 38 skills, 26
agent types and 107 deferred tool names. Every later call re-reads this prefix.

No `delegate_task` setting changes it: each `role`, no role, `interactionMode: default`, `effort`
and `ultracode` were tried (`ultracode: true` adds about 6,300 tokens). `orchestrator_capabilities`
lists no option that names an agent type, a tool list or a skill list.

## What a lighter start gives, measured

The provider's own subagent, with an agent file that lists its tools (`Agent` tool,
`subagent_type`, `run_in_background: true`), started from a delegated child thread: first call
35,300 to 35,800 tokens, 12 tools, 43,500 characters of tool definitions. The saving is 26,300 to
33,300 tokens on every call of the child.

We do not use it, because T3 Code's orchestration text says "Background agent: `delegate_task`,
never a background `Agent`". In two trial children (one for the message and the stop, one for the rest) it did everything we
need:

1. It started a nested subagent of its own and received its result ("trial ok: # Inspector").
2. A command it ran to message another session was delivered ("delivered to its watcher").
3. Its parent's turn had ended; eleven minutes later the parent thread received the
   `<task-notification>` (`status: completed`) and answered it in a new run. The parent could
   message it (`SendMessage`: "Message queued for delivery [...] at its next tool round", and the
   child quoted the message) and stop it (`TaskStop`: "Successfully stopped task", then a
   `killed` notification).
4. It waited past the shell's 10-minute limit inside its turn (the command was moved to the
   background at 600 s; it stopped it and ran the wait again, which returned).

Not tried: a top-level thread as the parent, messaging or stopping from a later turn, a restart of
T3 Code while it runs.

## What we ask, any one of these

1. A `delegate_task` option that starts the child as a named agent type of the provider (for the
   Claude provider, the main thread runs with that agent file's tools and instructions). It keeps
   the child a thread you manage, with `task_status` and `task_cancel`.
2. Or a per-child tool list, skill list and agent-type list for `delegate_task` (allow or deny).
3. Or support for the provider's background subagent: say it is allowed, show it in the app, and
   guarantee that its completion wakes the parent thread, also after the parent's turn ended.

Separately: a child whose MCP servers are not connected at its first call gets the provider's
built-in `Artifact` tool (37,500 characters, about 6,400 tokens more than the MCP tools that
replace it). A tool list per child (ask 2) would close that too.
