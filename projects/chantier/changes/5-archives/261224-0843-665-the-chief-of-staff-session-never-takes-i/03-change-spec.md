# Print the exact session title at the start of a CoS or a Foreman

## Goal

When the user starts a Chief of Staff, its session soon carries `[<code>] 💬 Project · CoS`, with ` (Batch <nn>)` while it steers a direct batch, and the seat records that title. The Foreman it starts carries `[<code>] ⚙️ Project · Foreman (Batch <nn>)`, machine code included. Today neither is reliable: on 2026-12-21 (project markdown-okf-schema-studio) the Chief of Staff ran `seat take` with no title and never renamed itself, and its Foreman's title had no `[Battle]`.

## Why it is skipped today

Paths are relative to `skills/chantier/`; the CLI is `scripts/cli/src/chantier/`.

- The rule is in `references/topics/titles.md` (`help titles`). `references/chief-of-staff.md` only names that topic, among about 25 others, in its "Rare cases" line. No start step mentions the title.
- `seat take` (`_take` in `commands/seat.py`) accepts a missing `--title`, records `null` and says nothing.
- `brief griller` already prints the exact title (`session_title` in `commands/brief_issue.py`, called from `_facts` in `commands/brief.py`), and the Griller's card has a **Title.** start step. The Chief of Staff's and the Foreman's briefs print none: the Chief of Staff builds the Foreman's title by hand from the pattern in `references/topics/foreman-start.md`, and drops the code.

## Decision

D1 (a default taken by the Chief of Staff on 2026-12-23, not an answer of the owner; reviewed at the PR): guide, do not refuse. `seat take` with no `--title` prints the exact title and the rename command; the first-turn path says it; the Foreman's title carries the machine code.

## What changes

### 1. The titles come from one place

- `session_title` stays the only code that builds a title. The Chief of Staff's and the Foreman's titles are built with it, by the rule of `titles.md`: code, icon, project, role, and the batch's number on two digits.
- The Chief of Staff's title ends with ` (Batch <nn>)` when the project's open or paused batch has `steering` `direct`; otherwise it has no batch.
- The function may move to a module both `seat.py` and `brief.py` import. The Griller's and the issue Griller's titles do not change.

### 2. `seat take` with no `--title` (`commands/seat.py`)

The command still succeeds (exit 0) and records the seat as today. After the `seat <id>` line and any `Chief of Staff transcript` line, and before the watcher and planning sync lines, it prints:

```
title: none given; this session's title is "[Battle] 💬 Chantier · CoS"
rename it now ($CHANTIER host set-own-title): <the host's means, with the title filled in>
then: $CHANTIER seat take <session> --env <env> --title "[Battle] 💬 Chantier · CoS" --link <link>
```

- The host's means is the first `means` line of the `set-own-title` row of the detected host (`load_rows` in `host_rows.py`), with `<title>` replaced where the row has it. On T3 Code this gives `` `t3_thread_update` with `action: "rename"` and `title: "[Battle] 💬 Chantier · CoS"` ``. No host tool name is written in the Python code.
- On Copilot, where no rename tool is recorded, the row's own sentence is printed as is: a host that cannot rename does nothing, with no workaround.
- The `then:` line repeats the `--env` and `--link` this call received, and omits those it did not. `seat take` rewrites the whole record, so a command without them would erase them.
- With `--env Remote`, the code is `Remote`, as `titles.md` says for a cloud session.
- An empty `--title ""` counts as none.
- With a `--title`, nothing new is printed, whatever the title: the user may have renamed the code.

`seat get`, `seat leave` and the refusal of a seat held by another session do not change.

### 3. The Chief of Staff's start

- `brief chief-of-staff`: the brief file's facts gain `session title: <title>`, as the Griller's have.
- `references/chief-of-staff.md`: a short start step, outside "Rare cases": as soon as the role is set, rename the session to the facts' `session title:` line (`$CHANTIER host set-own-title`) and give that title to `seat take --title`; when the role or the batch steered changes, `help titles`. `titles` stays in "Rare cases".
- `references/topics/first-turn.md`: one line before the introduction: the session is renamed and its seat holds the title; if not, do it first. It applies even when the introduction is skipped.

### 4. The Foreman's title

- `brief foreman --batch <b> --epoch <n>` prints `session title: [<code>] ⚙️ Project · Foreman (Batch <nn>)` in its output, above the `Read … whole, first.` line (the `title` field of `Facts`, already used for the issue Griller), and in the brief file's facts.
- When the batch is steered in direct mode, the reader may be the Chief of Staff steering it, or about to start a Foreman (a switch back). Two labelled lines are then printed instead, in both places: `session title (the Chief of Staff, steering): …CoS (Batch <nn>)` and `session title (a Foreman you start): …Foreman (Batch <nn>)`.
- With no batch, `brief foreman` prints no title.
- `references/topics/foreman-start.md`, step 4: the prompt's `Your session title:` and the title given to the host's start call are copied from that output, never composed by hand.
- The `start-foreman` rows of `references/hosts/t3code.json`, `claude-code.json` and `copilot.json`: `title` is the brief's session title, as T3 Code's issue Griller row already words it.
- `references/foreman.md` keeps its first step (set your prompt's session title).

### 5. The rule's home

`references/topics/titles.md` stays the rule's home. It gains one sentence: `brief` and `seat take` print the exact title.

## Out of scope

- Any refusal or block on a missing title, and any check of a title that was given.
- The CLI renaming a session: it calls no host tool.
- Renaming sessions already running, or rewriting an existing `seat.json`.
- The title's format, and the Grillers' titles.
- A new command, option, file written or network use: `CONSTITUTION.md` and the "no setup" bullet of `AGENTS.md` need no change.

## Evidence

Tests in `scripts/cli/tests/`, few and parametrized, extending the existing ones. The machine name is set in the test, as `test_brief.py` does.

1. `seat take` with no title, one case per host (`t3code`, `claude`, `copilot`): exit 0, the seat recorded, the exact title, the means read from the shipped `references/hosts/*.json` at the head under test, and a `then:` line with the `--env` and `--link` given.
2. Running that `then:` line records the title, environment and link in `seat.json` and prints no title line.
3. The Chief of Staff's title: no batch; a Foreman batch (no ` (Batch <nn>)`); a direct batch, open and paused (with it); `--env Remote`.
4. `brief chief-of-staff` holds the `session title:` fact. `test_a_grillers_brief_states_its_session_title_and_its_start_steps` now asserts the opposite and changes.
5. `brief foreman` prints the title with the code, in its output and its file, for a Foreman batch; the two labelled lines for a direct one; none with no batch. `_check_prompt` in `test_brief.py`, which today expects a title for the issue Griller alone, changes.
6. The byte figures of `test_brief_bytes.py` are raised only by what these lines cost, with the reason in its docstring as for earlier CRs. Measured on 2026-12-23: Chief of Staff 12,038 of 12,100; Foreman 8,172 of 8,172.

Existing tests on `seat take` output (`test_cli_runs.py`, `test_plansync_commands.py`, `test_watcher_autostart.py`) keep passing; the watcher and planning sync lines keep their place at the end.

By hand, in a throwaway repository and never on the real seat: the output of `seat take` with no title, then of the printed `then:` command, and of `brief foreman` on an open batch, copied into the PR.

What the tests cannot prove: that an agent obeys the lines. The first real Chief of Staff start and Foreman start after the merge show it; the PR says so.

Gates: the CR changes the CLI and the cards, so `AGENTS.md` asks for the long gate (`just scenario (ubuntu-latest)` green at the PR's head) and the local Windows `scenario` run its batch mode requires.

## Questions for the Chief of Staff

- Q1. `seat take` run again with no `--title` erases the title already recorded for the same session, as today; the new lines then ask for it again. Should it keep the recorded title instead? This specification leaves the behaviour as it is.
- Q2. In a cloud session, `brief` cannot tell that the code should be `Remote`: it prints the machine's name, as it already does for a Griller; only `seat take --env Remote` corrects it. Is that enough? This specification assumes yes.
