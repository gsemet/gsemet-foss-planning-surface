# Spec-writer card gives the summary commands; help answers known names

## Goal

An agent should not spend calls looking up a syntax, or repeat a `help` call because one name in it was wrong.

- **The spec-writer's card** names `summary set` without its syntax. 227 of 307 spec-writers ran `summary … --help`, and 75 had `help summary` refused: 453 calls, at a mean context of 106,000 tokens.
- **`help`** refuses the whole call for one unknown name. Since 2026-12-10 that refused 217 calls, in 50 of 274 CR Driver sessions and 78 of 307 spec-writer sessions. Most of the unknown names (166 of 234 in the study) are names of CLI commands.

After this CR, the card gives both `summary` commands whole. `help` prints what it knows, answers a command's name with that command's `--help`, and says which names it does not know.

The figures come from the study `help-topics-by-real-use` (2026-12-24), proposals 4 and 6.

## Decisions

From `02-answers.md`:

- **A1** (eleven-answer): the owner kept this CR for batch-37. Its scope is `intake/request.md`. Detail questions take the advisors' and the study's recommendations.
- **A2** (owner's answer, 2026-12-24): the CR-577 rule is reversed. One unknown name no longer refuses the whole `help` call; known names are answered and the unknown one stays visible in the output.
- **A3** (summary-help-open): the card part needed no further choice. The `help` part comes after CR-674, which is on `main` (`98be76df`).
- **A4** (handover): the Chief of Staff specifies this CR. The owner accepted no restatement of it.

From `intake/request.md`:

- **R1**: the card gives `summary lint <the CR's folder>`, then `summary set <the CR's folder> --title "…" --summary "…"`.
- **R2**: `help a b` prints the topics it knows and ends with a line naming those it does not.
- **R3**: a command's name prints that command's `--help`.

## Defaults taken (the answers leave these open)

- **D1**: a call with at least one known name exits 0, and its last line, on stdout, names the unknown ones.
- **D2**: a call where no name is known is still an error on stderr, exit 2 (`EXIT_PRECONDITION`), as today: there is nothing to answer. It still names each unknown name and its near matches.
- **D3**: when a name is both a topic and a command, the topic prints, as today. There are nine: `park`, `seat`, `retro`, `conflicts`, `stack`, `lease`, `board`, `sync`, `issues`.

D1 and D2 are also questions 1 and 2 below.

## What changes

### 1. The spec-writer's card

In `skills/chantier/references/spec-writer.md`, the parenthesis on the CR's summary becomes:

```text
(`$CHANTIER summary lint <the CR's folder>`, then `$CHANTIER summary set <the CR's folder> --title "…" --summary "…"`)
```

Nothing else in the card changes. The title's limit is already in the card, and `summary lint` prints the summary's limit and the `--unchanged` form when it reports a gap.

### 2. The `help` command

In `skills/chantier/scripts/cli/src/chantier/commands/help.py`, `show` reads each name in the order given, a repeated name once:

1. **A topic**: printed whole, exactly as today.
2. **Else a command**: any name the root parser accepts, old names included (`abandon`, `restore`). It prints a header line, `command <name>: chantier <name> --help`, then the same text as `chantier <name> --help`. The text comes from the CLI's own parser, never from a second list of commands or a copy.
3. **Else unknown**: kept for the last line.

With at least one topic or command printed, the output ends with one line for all the unknown names:

```text
no topic or command: nope, leese (did you mean lease?); help lists the topics, chantier --help the commands
```

With none known, the same text is the error, after `error: `, and nothing goes to stdout. Near matches are searched among topics and commands.

For example, `help ci host end-turn-background` prints the `ci` topic, then `host --help`, then `no topic or command: end-turn-background; …`.

What stays as it is:

- `help`, `help topics`, `help --for <role>`, and the refusal of names given with `--for`;
- `--host`, `--batch` (accepted and ignored) and the dev-only readings;
- no project needed, no network, nothing written, never run through a profile. Printing a command's `--help` runs no command.

A call that names only topics builds no second parser: the commands are looked up only when a name is not a topic.

### 3. The texts that state the old rule

- `HELP` in `declare/help.py`: replace "one unknown name refuses the whole call" with the new behaviour, and say that a command's name prints its `--help`. The `topic` argument's help says it takes commands too.
- The docstring of `commands/help.py`, and that of `_unknown` if it stays.
- `CONSTITUTION.md`, section "`help`": replace "one unknown name refuses the whole call" with the new rule, citing the owner's answer of 2026-12-24.

### 4. Tests

In `skills/chantier/scripts/cli/tests/test_help_topics.py`:

- `test_one_unknown_topic_refuses_the_whole_call_naming_each` is replaced by a test of the new rule (C2 below).
- `test_help_refuses_a_near_name_and_a_topic_with_for` keeps its cases, with the new message for `leas`.
- One parametrized test covers a command's name (C3, C4).

Size figures:

- `REFERENCES_TOTAL`, in the same file, is raised to the value its failing test names, with its comment line. `references/` measures 730,899 bytes for a limit of 730,900, so any growth of the card exceeds it.
- `BRIEF_BYTES["spec-writer"]` in `test_brief_bytes.py`. The brief measures 3,519 bytes for a limit of 3,600 and grows by about 60: raise the figure only if the test asks for it.

Other CRs of batch-37 change the same `REFERENCES_TOTAL`. After a rebase, measure it again rather than choosing one side.

## Out of scope

- The study's four other proposals.
- The cards that join "`help ci` and `host end-turn-background`" in one sentence. The study names rewriting them as an option; the request does not ask for it.
- A subcommand's help: `help summary set` prints `summary --help` and names `set` as unknown. `summary set --help` is unchanged.
- `help` for the names of cards (`concepts`): unknown, as today.
- The `summary` commands themselves, and the other cards that name them.
- The eval kit. It will count fewer refusals, because a call with a known name no longer fails. Its count of `help` reads still lists every name asked for, unknown ones and commands included.

## Evidence

- **C1**: the shipped `spec-writer.md` at the head holds both commands whole, and `brief spec-writer` prints them. The `summary set` form, with its placeholders replaced, succeeds on a CR folder of a scratch project.
- **C2**: `help lease nope leese` exits 0. It prints the `lease` topic exactly as `help lease` does, then ends with the one line naming `nope` and `leese`, with `lease` as the near match of `leese`.
- **C3**: `help summary` exits 0 and prints the header, then the same text as `chantier summary --help` at the same terminal width. An old name (`abandon`) is answered the same way.
- **C4**: `help ci host end-turn-background` prints the topic, the command's help and the line on the unknown name, in that order.
- **C5**: `help leas` and `help nope other` exit 2, print nothing on stdout, and name every unknown name on stderr, with `lease` as the near match of `leas`.
- **C6**: for a name that is both a topic and a command (`lease`), `help` prints the topic.
- **C7**: `help summary` works in a folder with no project, and writes nothing.
- **C8**: `help`, `help topics`, `help --for cr-driver`, `help lease --for cr-driver`, `help --batch batch-4 lease` and `help lease ci lease` behave as before: their existing tests pass unchanged, except for the new message of `leas`.
- **C9**: no text in `skills/`, `docs/` (past release notes aside) or `CONSTITUTION.md` still says that one unknown name refuses the whole call. `help --help` states the new rule.
- **C10**: the size tests pass at the head, with `REFERENCES_TOTAL` raised, and the PR gives the card's growth in bytes.
- **C11**: the PR's CI is green, and the long gate passes as the project's rules ask (the CR changes the CLI and a card): the pipeline's `just scenario (ubuntu-latest)` job at the PR's head, and the local Windows `scenario` gate where the batch's shape requires it of this CR.

The drop in lookups is not provable in this PR. The next batch's sessions will show it.

## Questions for the Chief of Staff

1. **Exit code of a mixed call.** Does a call with one known and one unknown name exit 0? Recommended and specified: yes. With another code, the host shows the call as failed although it answered. The cost is that a dead name in a card shows only in the output's last line.
2. **A call with no known name.** Does it stay an error, exit 2? Recommended and specified: yes. The owner's answer speaks of known names being answered, and here there are none.
