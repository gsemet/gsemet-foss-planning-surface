# Start Drivers with less host text on T3 Code

Short name: `light-start`. A study whose change, if any, is proved by trials and by the batch's
closing cost eval.

## Goal (the owner's terms)

On T3 Code a Driver starts far heavier than on Claude Desktop: its first model call carries about
51,700 tokens (20 tools, 92,000 characters of tool definitions of which one tool alone is 37,500,
a list of 37 skills, the list of agent types, the host's orchestration text) against about 21,000
for a Driver started as a subagent on Claude Desktop, and about 12,000 for a native worker
(the cost study, `changes/1-inbox/end-every-batch-with-an-eval-that-measur/intake/cost-study-2026-12-03.md`,
section 4, in the planning folder; that CR's folder moves with it). Every one of a Driver's 54 to 61 calls re-reads
that prefix: $1.69 to $1.85 per batch for the Drivers' prefix against $0.49 on Desktop. The cost
study puts the saving at 6 to 10 % of a batch (change 2).

The owner's direction (2026-12-03): lower the cost without losing precision; a somewhat longer run
is acceptable. So: find which means T3 Code gives chantier to start a Driver lighter, try each
for real, and apply only the one proved. If none exists, say so with the evidence and write down
what to ask T3 Code. No workaround.

Done when a CR Driver's first call is under 25,000 tokens, or the limit is written down with its
proof (light-start-Q2).

## Decisions taken (from `02-answers.md`)

- light-start-Q1 (the owner): this CR is change 2 of the cost study, Drivers start with less host
  text.
- light-start-Q2: every means is tried for real before it is written in a card; only a proved one
  is applied. If none exists, the CR still delivers: the proof, the host card's line, and the text
  of what to ask T3 Code, left in the CR's folder and posted nowhere without the owner's word.
- light-start-Q3: chantier changes no setting of the user or of T3 Code and disables none of the
  user's skills or tools (no edit of `~/.claude/settings.json`, of a project's `.claude/`
  settings, of `~/.agents/skills/`, of T3 Code's own settings or store).
- light-start-Q4: no loss of what a Driver can do: it still starts its workers, sends its
  messages to the steering session and runs the long gate.
- The program's rule (the owner, 2026-12-03): a saving that loses precision (verification,
  review, audit, a rule) is not one.
- light-start-Q5: a background native `Agent` start of a Driver is not applied, whatever its
  trial shows: it goes against T3 Code's own instruction (« Background agent: `delegate_task`,
  never a background `Agent` »). Its trial (T2) is still run, and its result goes into the ask to
  T3 Code with the saving measured.
- light-start-Q6: if chantier's own skill and agent-type entries are a large share of the prefix
  (T3), this CR writes the follow-up request in its folder for the Chief of Staff to file; it
  shortens nothing itself.
- light-start-Q7: this CR sits above the effort CR (`set-each-role-s-effort-in-the-config-dri`) in
  the stack; a means it applies carries the Driver's effort as the effort CR leaves it.
- The CR joins batch-33 as part of the day's stack, which ends with the cost eval (the owner:
  « Non ferme pas le batch », « On spécifie les 8 dans le batch dans un stack »).

## What T3 Code offers today (read 2026-12-03, before any trial)

Read from a T3 Code thread of this machine (Claude provider), not yet tried:

- `delegate_task` takes `task`, `title`, `role` (`implementation`, `research`, `review`,
  `design`, `test`, `general`), `mode`, `isolation`, `interactionMode`, `runtimeMode` and
  `target` (`providerInstanceId`, `model`, `driverKind`, `environmentId`, `projectId`,
  `options`). `orchestrator_capabilities` lists, for the Claude models, the options `effort`,
  `ultracode` and `fastMode` only: no option that names an agent type, a tool list or a skill
  list.
- A T3 Code thread on the Claude provider has Claude Code's native `Agent` tool, with chantier's
  agent types (`chantier:cr-driver`, `chantier:stack-driver`, `chantier:qa-driver`,
  `chantier:release-driver`, ...). An agent file's `tools:` line limits the started agent's tools
  (`agents/cr-driver.md`: `Agent, Bash, PowerShell, Read, Edit, Write, Grep, Glob, SendMessage,
  Monitor, TaskStop`), which is how a Desktop Driver starts at about 21,000 tokens.
- T3 Code's own orchestration text, given to every thread, says: « Background agent:
  `delegate_task`, never a background `Agent` », and native `Agent` with
  `run_in_background:false` only. A foreground `Agent` holds the parent's turn until the child
  ends, so a Foreman that starts its Drivers in the foreground cannot steer them while they run:
  that is a loss under light-start-Q4 and the program's rule, and is not a means.

## What changes

### 1. The trials (in the batch's worktree of this CR; nothing recorded in another batch)

Each trial starts one child from a T3 Code thread on the Claude provider, with the model a Driver
runs on (`claude-sonnet-5-5`, as `playbook` prints it for `cr-driver`), and reads the child's
first priced call from its Claude transcript in T3 Code's store (read-only, as `cost` reads it):
first-call tokens = input + cache write + cache read of the first assistant record, the same sum
as the cost eval's `first-call-tokens` (CR `end-every-batch-with-an-eval-that-measur`). Each
trial also records the child's tool count and the characters of its tool definitions when the
transcript holds them. The child's task is short and fixed (for instance: run
`$CHANTIER --version`, reply with its output) so that the first call is host text and the task
only.

- T0, the baseline: `delegate_task` as `t3code.json`'s `start-driver` row says today (`mode:
  "async"`, `isolation: "shared"`, a `title`, a `role`).
- T1, `delegate_task`'s own settings: each `role` value, each `interactionMode` that does not ask
  the user for approval, and each option `orchestrator_capabilities` lists for the model. A
  `runtimeMode` narrower than the parent's pauses for the user's approval and is not tried as a
  means. The trial records whether any of them changes the first call's size.
- T2, the native subagent: the `Agent` tool with `subagent_type: chantier:cr-driver`,
  `run_in_background: true`, started from a T3 Code thread. The trial measures the first call
  and then checks each of the Driver's abilities (light-start-Q4) for real:
  1. it starts a worker (a nested `Agent`, `chantier:inspector` with its `brief`), and the worker's
     end reaches it;
  2. its `$CHANTIER msg steering` line reaches the steering session's watcher on this host;
  3. its end (the hand-back) reaches the parent thread when the parent's turn has already ended
     (the run-6 finding: on T3 Code a background task of a completed turn woke no one, `docs/proofs/t3code.md`,
     the end-turn row), and the parent can stop it (`TaskStop`) and message it (`SendMessage`);
  4. it runs a command longer than the shell's 10-minute limit the way the cards say (`help ci`,
     a bounded poll inside the turn), as a long gate needs.
  The trial records each answer with the exact text seen. T2 goes against the host's own
  orchestration text quoted above: it is tried to measure the saving and the abilities, and never
  applied (light-start-Q5); its result goes into `ask-t3code.md` (section 4).
- T3, the parts of the prefix: from T0's transcript, the share of each part of the host text (the
  tool definitions, by tool; the skills list; the agent types list; T3 Code's orchestration text;
  chantier's own entries in these lists: its five skills and its fifteen agent types). The
  largest single tool is named. This is a measurement, not a change: none of the user's or
  T3 Code's settings is touched (light-start-Q3). When chantier's own entries are a large share of
  the prefix (a tenth or more of T0's first call), the CR writes
  `work/light-start/follow-up-shorten-entries.md` in its folder: a request, in the inbox's
  `request.md` form, to shorten chantier's skill and agent-type descriptions on both hosts, with
  the measured share; the Chief of Staff files it, and this CR shortens nothing
  (light-start-Q6).

No trial changes a setting of the user, of a project or of T3 Code; each trial child is stopped
by its own parent before the trial ends (`task_cancel` for a `delegate_task` child, `TaskStop` for
a native one), never by name or pattern.

### 2. The record of the trials

- `docs/proofs/t3code.md`, section `## start-driver`: a dated paragraph per trial, with its
  first-call tokens, its tool count and, for T2, each of the four answers of section 1. A means
  not tried says so.
- The CR's folder, `work/light-start/trials.md`: the same figures and the transcript paths read,
  with no username or home folder in it (floor 8: the home folder written as `~`).

### 3. When a means is proved (T1 only; T2 is never applied, light-start-Q5)

- `skills/chantier/references/hosts/t3code.json`: the `start-driver` row names the
  `delegate_task` setting found for the four Driver roles (`cr-driver`, `stack-driver`,
  `qa-driver`, `release-driver`), still through `delegate_task`, and keeps the Driver's effort in
  `target.options` as the effort CR (`set-each-role-s-effort-in-the-config-dri`, below this CR in
  the stack) writes it (light-start-Q7). Its mark becomes `proved` with the date of the trial. The
  rows that name the same start follow it where the setting changes them: `model-at-start`,
  `start-generic-agent`, `fallback-start` (so a Driver started again after a refusal starts the
  same light way).
- `skills/chantier/references/topics/host-sessions-t3code.md`: its second bullet says how a
  Driver starts, in one line no longer than today's.
- `docs/hosts.md` (line 42, "Roles run through `delegate_task`"): names the setting the Drivers
  start with.
- Workers are not this CR's: how a Driver starts its workers is the CR
  `never-start-a-worker-as-a-full-thread`'s.

### 4. When no means is proved (and, for T2's result, always)

- `skills/chantier/references/hosts/t3code.json`, row `start-driver`: one more means line, the
  limit: a Driver thread starts with about N tokens of host text (N measured in T0) and T3 Code
  offers no means to start it lighter, with a pointer to `docs/proofs/t3code.md#start-driver`.
  The row keeps `delegate_task`.
- The CR's folder, `work/light-start/ask-t3code.md`: the text of what to ask T3 Code, in English,
  self-contained, with the measured figures: for instance, a `delegate_task` option to start a
  child as a named agent type of the provider (with its agent file's tools), or a tool and skill
  list per child, or a background native `Agent` that T3 Code supports and wakes the parent;
  only the asks the trials show would close the gap. It always holds T2's result (its first-call
  tokens, the saving against T0, and each of the four abilities with the text seen), whether or
  not section 3 applies (light-start-Q5). It is posted nowhere without the owner's
  word (light-start-Q2).

## Out of scope

- The effort of a Driver (CR `set-each-role-s-effort-in-the-config-dri`), the workers started as
  threads (CR `never-start-a-worker-as-a-full-thread`), the help text and the bookkeeping calls
  (the day's other CRs), and the one-hour cache price of threads (the cost study's change 9).
- The Foreman's own start (`t3_thread_launch`, row `start-foreman`) and the Spec-writer, Spec
  critic and Retro critic starts.
- Shortening chantier's own skill or agent descriptions: T3 measures their share and, past a
  tenth, the CR writes the follow-up request only (light-start-Q6).
- A background native `Agent` start of a Driver (light-start-Q5).
- The Claude Code and Copilot host files, but for what section 3 names on T3 Code.
- Any setting of the user or of T3 Code; posting the ask to T3 Code.

## Evidence

- `docs/proofs/t3code.md#start-driver` holds each trial's first-call tokens; the CR's
  `work/light-start/trials.md` the same with the transcripts read.
- The batch's closing cost eval: its check `driver-first-call` reads, at the head under test, a
  CR Driver's first call under 25,000 tokens, or, when section 4 applies, the limit written down
  with its proof in this CR's folder (`work/light-start/ask-t3code.md` and the `start-driver` row
  of the `t3code.json` shipped at that head).
- With section 3 applied: the same eval's audit result is unchanged against run 8's (no ability
  lost: workers started, messages delivered, long gates run).
- T2's result in `work/light-start/ask-t3code.md`, whatever section applies.
- `just check` passes (the host file's structure is checked by the existing tests).
