# light-start: the trials (CR-579)

2026-12-04, Windows, T3 Code on the Claude provider, Claude Code 2.1.332, `claude-sonnet-5-5`.
First-call tokens = input + cache write + cache read of the first assistant record of the child's
transcript. Transcripts are `~/.claude/projects/<chantier's checkout>/<session>.jsonl` (the folder
name encodes the home folder, so it is not written here); tool counts and characters come from the
transcript's own `api-request-shape` record.

The parent of every `delegate_task` trial was this CR's own Driver, itself a `delegate_task`
child thread. The child's task, the same for T0 and T1: run
`uv run --no-sync --project <checkout> chantier --version` and reply with its output (every child
replied `chantier 0.15.1`). Each ran with `mode: "async"`, `isolation: "shared"`, a `title`, and
`target: {providerInstanceId: "claudeAgent", model: "claude-sonnet-5-5", options: {effort:
"medium"}}` unless said. Each ended by itself before the trials ended; none had to be cancelled.

The trials ran from the main checkout (at `b3ac8275`), not this CR's worktree as the
specification says: a `delegate_task` child runs in its parent's checkout. Nothing was changed
there.

## T0 and T1: `delegate_task`

| Trial | Setting | First call (tokens) | Cache write / read | Tools | Tool chars | Session |
| --- | --- | --- | --- | --- | --- | --- |
| T0 | `role: implementation` | 68,589 | 31,770 / 36,817 | 20 | 92,147 | `9f1c7833-e930-470f-b44e-f0af82f19b6a` |
| T1 | `role: research` | 68,585 | 31,766 / 36,817 | 20 | 92,147 | `fde80f7c-e737-4330-8932-5ffa180af5df` |
| T1 | `role: review` | 62,169 | 31,768 / 30,399 | 26 | 73,360 | `8757fea2-ac26-4bf3-816a-7b01b9fff426` |
| T1 | `role: design` | 68,587 | 31,768 / 36,817 | 20 | 92,147 | `93fc129a-577e-40fb-9c1b-126a6fb9d891` |
| T1 | `role: test` | 62,172 | 31,771 / 30,399 | 26 | 73,360 | `1e5fb995-4ecf-4d78-89d0-a981a5ef16f4` |
| T1 | `role: general` | 68,574 | 31,755 / 36,817 | 20 | 92,147 | `c92deeb6-9c23-4f58-8bda-59fcad55dbe2` |
| T1 | no `role` | 68,574 | 31,755 / 36,817 | 20 | 92,147 | `0d584da5-79df-4dd6-bb09-d1bd6ee5813e` |
| T1 | `interactionMode: default` | 62,172 | 31,771 / 30,399 | 26 | 73,360 | `c4a2462b-106f-4ffa-8d9a-0215fce4964e` |
| T1 | `options.effort: low` | 62,170 | 31,769 / 30,399 | 26 | 73,360 | `4ad1111e-b15d-487b-8645-38a099c39bbb` |
| T1 | `options.ultracode: true` | 68,461 | 38,060 / 30,399 | 26 | 73,360 | `8edbe23f-288d-4d6f-a073-22d2ff24e5f1` |

A real Driver start (this CR's own Driver, its brief's prompt): 62,385 tokens, 26 tools, session
`5fda2b82-f99d-49f1-8c21-2b97b32cc33b`.

Reading: no setting makes the start lighter. The two sizes are not set by `role`,
`interactionMode` or `effort`: they follow whether the `claude-artifacts` MCP server had
connected at the first call. Not connected: Claude Code's own `Artifact` tool is sent (37,533
characters), 20 tools, about 68,600 tokens. Connected: its seven MCP tools in its place, 26 tools,
about 62,200 tokens. `ultracode: true` adds about 6,300 tokens.

Not tried: `interactionMode: plan` (a plan asks the user to approve it, and a Driver cannot write
in it); `runtimeMode` narrower than the parent's (it pauses for the user's approval);
`fastMode` (not listed for `claude-sonnet-5-5`); effort values above `medium`; `isolation:
"worktree"` and `mode: "wait"` (they are not what a Driver is started with).

## T3: the parts of the prefix (T0, 68,589 tokens, 197,581 characters, about 2.9 a token)

| Part | Characters | Share |
| --- | --- | --- |
| Tool definitions (20) | 92,147 | 47 % |
| of which `Artifact`, the largest single tool | 37,533 | 19 % |
| `PowerShell` | 10,207 | 5 % |
| `Workflow` | 5,837 | 3 % |
| `Agent` | 5,403 | 3 % |
| `AskUserQuestion` | 5,368 | 3 % |
| `ScheduleWakeup`, `Bash` | 4,778, 4,758 | 5 % |
| the other 13 tools | 18,263 | 9 % |
| First user message: the project's instructions and memory, with the context and attribution reminders and the task | 51,867 | 26 % |
| Environment message: skills list (38 skills) | 20,301 | 10 % |
| agent types list (26) | 10,198 | 5 % |
| deferred tool names (107), environment and the rest | 7,630 | 4 % |
| System prompt | 15,438 | 8 % |
| of which T3 Code's orchestration text | 4,589 | 2 % |

The project's instructions here are chantier's own `AGENTS.md` (42,640 characters) and the
session's memory index (5,016): about 17,000 tokens that are the project's, not the host's, leaving about 45,000 to
52,000 tokens of host text.

chantier's own entries: 5 skills (1,806 characters) and 15 agent types (4,799), 6,605 characters,
3.3 % of T0's first call (about 2,300 tokens). Under a tenth: no follow-up request is written
(light-start-Q6).

## T2: the native background subagent (measured, never applied: light-start-Q5)

Each parent was a `delegate_task` child thread (not a top-level thread), which started the child
with `Agent`, `subagent_type: "chantier:cr-driver"`, `run_in_background: true`.

| Child | First call (tokens) | Tools | Tool chars | Parent session, agent id |
| --- | --- | --- | --- | --- |
| B (stop and message), run 1 | 35,283 | 12 | 43,515 | `c6719bba-f2c4-4606-86bc-d0bb5b4c8112`, `ab4f7e34e4b4d1c48` |
| A, run 1 (refused, below) | 35,698 | 12 | 43,515 | `c6719bba-f2c4-4606-86bc-d0bb5b4c8112`, `a7534b1c6be4b2a24` |
| A, run 2 (the abilities) | 35,848 | 12 | 43,515 | `39cd4890-ca9e-4104-bb14-fdadb9474523`, `adabf1b8ecf21ce55` |

Child transcripts: `<parent session>/subagents/agent-<id>.jsonl`. Saving against a thread: 26,300
to 33,300 tokens on the first call. 12 tools (`Agent`, `Bash`, `PowerShell`, `Read`, `Edit`,
`Write`, `Grep`, `Glob`, `SendMessage`, `Monitor`, `TaskStop`, `advisor`). Still above 25,000
here, the project's instructions included.

A, run 1: its prompt did not start with `chantier cr-driver`, so the agent file refused: "I run
inside a chantier batch only. [...]". Run 2 started with that line.

1. Starts a worker, and the worker's end reaches it: yes. `Agent`, `chantier:inspector`,
   `run_in_background: false` (27,675 tokens, 6 tools, agent `a63be47096a93aeba`); the call
   returned "trial ok: # Inspector". The worker was asked only to read the first line of its brief.
2. `msg steering` reaches the steering session's watcher: yes. "msg: seq 277 note from CR-579 to
   the Foreman (batch-33): delivered to its watcher, told at its next wake", exit 0.
3. Its end reaches a parent whose turn has ended: yes, in this trial. The parent of run 2 ended
   its turn at 01:29:29 (UTC); at 01:40:39 the parent's thread received the `<task-notification>`
   (`<status>completed</status>`, `Agent "trial child A" finished`) and answered it in a new run.
   The parent's own delegated task reported its completion only then. `SendMessage` (run 1, to B):
   `{"success":true,"message":"Message queued for delivery to ab4f7e34e4b4d1c48 at its next tool
   round. [...]"}`, and B's next shell call printed "got message: trial message M1". `TaskStop`:
   `{"message":"Successfully stopped task: ab4f7e34e4b4d1c48 (trial child B)",[...]}`, then a
   notification with `<status>killed</status>`. Not tried: a top-level thread as the parent; a
   `SendMessage` or `TaskStop` sent from a later turn of the parent; T3 Code restarted meanwhile.
4. A command longer than 10 minutes, as a bounded poll inside the turn: yes. A 660 s wait in the
   foreground with `timeout: 600000` returned "Command did not complete within its 600s timeout
   and was moved to the background (ID: blclesztl). [...]"; `TaskStop` on that id succeeded; the
   same command run again returned "checks done". The long gate itself was not run.
