# Change Specification: native spec-writer and critics on T3 Code

Short name: `native-spec`

## Goal

On T3 Code, the spec-writer, the spec critic and the retro critic start as native subagents of the session that needs them, as the workers already do. Today each one starts as a full thread.

A thread's first call is about 51,700 tokens, a native subagent's about 21,500 (study of 2026-12-24, `../study-fuse-command-sequences/work/study-report.md`, proposal 2). The study simulates $1.27 → $0.86 per specification, or $0.49 per CR of batch-37.

What the owner accepts in return: the session that starts the agent is busy until it replies, about 3 minutes and 6 at most by the study, and there is no thread to open.

## Decisions

From `02-answers.md`:

- **D1** (the owner, 2026-12-24): all three T3 Code rows (spec-writer, spec critic, retro critic) start a native subagent.
- **D2** (the owner's standing rule): the critics stay on Fable 5.2, never inherited.
- **D3** (the owner): the CR is in batch-37, the running batch. The Chief of Staff specifies it.
- **D4** (the owner, "Recommandations des advisors"): the detail follows the study's recommendation. The start is a foreground `Agent` with the role's agent file, and `brief`'s prompt, model and effort are unchanged.

The gain is supported for the critics only. In the study's comparison of real runs, native critics were cheaper (spec critic $1.88 against $3.04, retro critic $1.22 against $2.05) and native spec-writers were not ($1.65 against $1.57, with twice the calls, on other specifications and older cards). The PR body says so and does not present $0.49 as measured.

## What changes

Paths are relative to the repository. `references/` stands for `skills/chantier/references/`.

### 1. The three host rows

In `references/hosts/t3code.json`, the rows `start-spec-writer`, `start-spec-critic` and `start-retro-critic` take the form `start-driver` already has: short `means`, then two `ways`. Their `capability`, `name`, `roles` and order do not change.

**`means`:** the prompt is the output of the role's `brief` command above `=== start`, unchanged; the agent, model and effort are those of that block. The commands are:

- `$CHANTIER brief spec-writer <CR folder>`
- `$CHANTIER brief spec-critic <CR folder>`
- `$CHANTIER brief retro-critic --points <file>`

**First way, `Agent`:**

- `subagent_type: "chantier:<role>"`, with the row's own role written out, also when the block prints a bare role name; an agent the user named is passed as printed.
- `run_in_background: false`: the reply comes back in the same turn.
- `model`: the printed model, by the alias `Agent` lists for it (`model-at-start`). It is always passed when one is printed, so a critic never takes the parent's model. When the block prints `(its file's)`, for the user's own agent, none is passed.
- `effort`: see `effort-at-start`.

**Second way, `delegate_task`:** only for the cases `start-driver` already names: another provider's model, an id no listed `Agent` alias names, `inherit`, or a provider with no native subagent tool. The session says in one line why it used it. The call is today's:

| Row | `role` | `mode` |
|---|---|---|
| `start-spec-writer` | `design` | `async` |
| `start-spec-critic` | `review` | `async` |
| `start-retro-critic` | `review` | `wait` |

`isolation: "shared"`, `target` and `options` stay as they are today. This way is needed because the shipped T3 Code lists go on to Gemini and GPT models, which `Agent` cannot run.

**Marks:** the row and its `Agent` way become `proved`, on the starts listed in section 3; the `delegate_task` way is `untested`.

The limits of `test_host_rows.py` hold: 2 to 4 `means` per row, 1 to 4 per way, 160 characters a line, no date, CR number or history word.

### 2. Cards and topics that say "in the background"

These texts serve all hosts and would contradict the new rows.

- `references/topics/grill-specify.md`: "Start the spec-writer in the background" becomes a start by `$CHANTIER host start-spec-writer`, which says whether it runs in the background. The marker rule covers a foreground start: `work/specifying` is written with the time before the start, and the agent id is added when the host gives it, which for a foreground start is with the reply.
- `references/topics/grill-critic-steps.md`, step 2: the same, with `$CHANTIER host start-spec-critic`.
- `references/spec-writer.md` and `references/spec-critic.md`: drop "in the background" from the sentence that says who starts the agent.
- `references/topics/host-sessions-t3code.md`: the spec-writer and the two critics run as native `Agent` subagents, like the workers.

`references/topics/retro-critic.md` already says to wait for the reply and does not change.

### 3. The proofs

In `docs/proofs/t3code.md`, the sections `start-spec-writer`, `start-spec-critic` and `start-retro-critic` replace "Intended path: `delegate_task`…" with what was seen. The Spec-writer read these records on 2026-12-24, in the Claude Code transcripts of the chantier project on the owner's Windows machine. All have entrypoint `t3-code` and `requestShape: "foreground"`:

| Agent type | Session, agent | Start (UTC) | `model` in the meta | Ran on | Lasted |
|---|---|---|---|---|---|
| `chantier:spec-writer` | `b3be5b00`, `agent-a8101c5517bf12a7f` | 2026-12-16 15:32 | `claude-opus-5-5`, not named | `claude-opus-5-5` | 248 s |
| `chantier:spec-critic` | `ff244635`, `agent-a47f404ca070d5b90` | 2026-12-13 01:04 | `fable` | `claude-fable-5-2` | 160 s |
| `chantier:spec-critic` | `ff244635`, `agent-aa9c52a0e9db62ba2` | 2026-12-13 01:30 | `fable` | `claude-fable-5-2` | 207 s |
| `chantier:retro-critic` | `6a961e37`, `agent-af52c7e515931148d` | 2026-12-04 10:31 | `claude-opus-5-5`, not named | `claude-opus-5-5` | 51 s |

Each section also says what was not seen: a native retro critic on Fable 5.2 on this host (its agent file named Opus at the time), a spec-writer on `claude-opus-5-6`, and the `delegate_task` way. The existing retro critic trial under `start-driver` (session `41d73ddb`) stays and is referred to.

That folder holds 4 foreground spec-writers, 2 spec critics and 3 retro critics on T3 Code. The study counts 96, 38 and 15 over its own wider set of sessions; this specification did not recount them, so the proof file does not repeat those figures as its own.

### 4. The user docs

- `docs/agents-and-models.md`, the paragraph "On T3 Code a Driver starts through `delegate_task`…": the spec-writer, the spec critic and the retro critic follow the workers' rule.
- `docs/hosts.md`, the T3 Code paragraph: the same, in a few words.
- `docs/use-cases.md`, "A **spec-writer** agent writes… in the background, while you go on talking": add that on T3 Code the session is busy for a few minutes meanwhile.
- `README.md` (the "it is grilled enough" row) and `CONTRIBUTING.md` (step 2 of the workflow): drop "in the background".

### 5. The test

In `skills/chantier/scripts/cli/tests/test_host_rows.py`, one parametrized test over the three rows reads the shipped `t3code.json` and checks: the first way is `Agent`, with the role's `chantier:<role>` type and `run_in_background: false`, and passes the printed model; the second is `delegate_task`, limited to the cases above.

### No code change

`brief`, its start block, the model lists of `config/chantier.defaults.yml` and the agent files stay as they are. The cost code already recognises a native start of `chantier:spec-writer` or `chantier:spec-critic` by its agent type and puts it on the grill line (`costs/sessions.py`, `costs/transcripts.py`).

## Out of scope

- The rows of Claude Code and Copilot, and the T3 Code rows of the Drivers, the Study reviewer, the issue Griller and the Foreman.
- The role model lists, efforts and `specifying.parallel`.
- The diagrams and their text files (`docs/*.svg`, `docs/*-texts.md`), which describe the workflow for all hosts.
- Making the spec-writer do fewer calls.

## Evidence

Host and default matrix:

| Host | Model printed | Start |
|---|---|---|
| T3 Code, Claude provider | shipped default: Opus 5.6 (spec-writer), Fable 5.2 (critics) | `Agent`, foreground, model named |
| T3 Code | configured: another provider's model, or `inherit` | `delegate_task`, as today |
| Claude Code, Copilot | any | unchanged |

- **C1**: at the head, `$CHANTIER host start-spec-writer`, `host start-spec-critic` and `host start-retro-critic`, run for the T3 Code host, each print `(proved)`, then `way: Agent (proved)` with the role's own `subagent_type` and `run_in_background: false`, then `way: delegate_task (untested)` with its limited cases.
- **C2**: the two critic rows say that the printed model is always passed, and `brief spec-critic` and `brief retro-critic` on T3 Code, with the shipped configuration and Fable 5.2 offered, print `claude-fable-5-2` as the model to start.
- **C3**: the new test of section 5 passes on the shipped `t3code.json`, and fails when run against the base's version of that file.
- **C4**: each row of section 3's table is checked against its `.meta.json` and transcript on the owner's machine (type, entrypoint, request shape, model run), and the proof file says no more than they show. A machine without these files reports the point as not checked.
- **C5**: a search for "in the background" in the cards, the topics, `README.md`, `CONTRIBUTING.md` and `docs/use-cases.md` finds no text that says, for T3 Code, that the spec-writer or the spec critic starts in the background.
- **C6**: the diff leaves `claude-code.json`, `copilot.json`, `config/chantier.defaults.yml`, `agents/`, `com.github.copilot/agents/` and the other T3 Code rows unchanged.
- **C7**: the project's gates pass as `AGENTS.md` asks. The cards change, so the long gate applies.

After the merge, not a condition of it: the grill line of `chantier cost` on the next batch run on T3 Code gives the real cost per specification, to compare with $1.27. The closing eval cannot show it, as it starts no spec-writer.

## Open questions for the Chief of Staff

1. **Which effort for the spec-writer and the spec critic?** The shipped configuration sets none for them on T3 Code, and `brief` prints none. As I read the `effort-at-start` row, a thread then runs at the provider's default (`high` where recorded, for Sonnet), while a native subagent takes the effort of the session that starts it. "Effort unchanged" could therefore change in practice. Recommended: the two rows pass `high` when none is printed. The alternative is to pass none, as the Claude Code rows do. The retro critic is not concerned: its `medium` is printed.
2. **Several specifications at once?** `specifying.parallel` allows 4, but foreground starts sent one by one now run one after the other. Several `Agent` calls in one message should run together: overlapping foreground runs were seen in Claude Desktop, none on T3 Code. Recommended: `start-spec-writer` says to send them in one message, and the proof file says this was not seen on T3 Code.
