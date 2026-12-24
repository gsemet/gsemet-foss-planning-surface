# A study is an exploratory session, not a CR run by a batch

## Goal

The owner wants a study to be exploratory: a session of its own, "a kind of super Griller", where they can step in while it runs. It works in worktrees and shows them its result. Only then do they decide: one CR, several, or none.

Today a study is a CR of a batch. Its specification says `kind: study`, a `study-driver` agent runs it out of the owner's sight, and it hands back a report, or a PR with `pr: yes`. After this CR, a **Researcher** session runs studies and no batch holds one.

This CR is a normal change: it opens a PR.

## Decisions

From `02-answers.md`:

- **A1**: the study role and the study reviewer both stay. The study role runs in a separate session, like a Griller; on T3 Code, a thread of its own.
- **A2**: that role is no longer called a driver.
- **A3**: a study session starts like a Griller.
- **A4**: inside that session, a study reviewer is hyper critical of the study's work.
- **A5**: the review runs on demand. The owner is in the session and judges; nothing requires a review before the result is presented.
- **A6** (the Chief of Staff's default, not the owner's answer): the role's name is `researcher`.

From `intake/request.md`, the owner's words:

- **R1**: the owner can step in during the study.
- **R2**: the study works in worktrees, in its dedicated session, and presents its result to the owner.
- **R3**: whether CRs are made, or nothing, is decided at the study's end.
- **R4**: a CR that ends with no PR stays possible but is extremely rare. Most often it is a CR that was reworked and cut into several.

## Defaults taken (the answers leave these open)

- **D1**: a study's files live in an ordinary inbox or backlog folder, so no new stage or state is needed. Its report stays `04-study-report.md`.
- **D2**: `kind: study` and `pr: yes` leave the batch entirely. What a study wants in the repository (a tool, a copy of the report) goes through a CR decided at its end.
- **D3**: records of past studies stay readable. Nothing is migrated.
- **D4** (the owner's answer, 2026-12-24, see `02-answers.md`): the Researcher's shipped default is Opus 5.6 at effort high on each host that offers it, not the study Driver's models. It applies when another session starts it. In a session the owner opened, the owner's own model runs.
- **D5**: the owner may ask for a review at any moment, and more than once. With no model named, the first of the `study-reviewer` list runs; the owner may name another of that list. The Researcher says once, with its result, that a review is available, and asks nothing.
- **D6**: the Researcher may start subagents for parallel exploration, as `topics/demo.md` lets the Chief of Staff do today.
- **D7**: a study's cost is in no batch, like a Griller's.

## What changes

### 1. The Researcher's session

**New skill `skills/researcher/SKILL.md`**, built like `skills/griller/SKILL.md`: the same `$CHANTIER` paragraph as the other skills at this CR's base, then `$CHANTIER brief researcher [<folder>]`, and the `reload` argument. The user starts it with `/chantier:researcher`, and may name a CR folder or say the question.

**New card `skills/chantier/references/researcher.md`**, replacing `study-driver.md`. It says:

- *Role.* You answer one question with the owner, who may step in at any time. Say what you try and what you find as you go, and take their corrections at once. Talk in their language; repository text is in English.
- *Start.* Read the seat and take none. Set the session's title. With no folder named, `$CHANTIER file` the question as an inbox item. Beside a live Chief of Staff, or isolated, the Griller's rules apply (`help griller-offline`).
- *Question.* Restate the question and what would answer it, in `01-intent.md`, before the first experiment. The owner's later answers go in `02-answers.md` at once.
- *Worktrees.* Code is written and run only in detached worktrees of your own, at the head of the default branch: `git -C <main checkout> worktree add --detach <path>`, `<path>` from the brief's `worktrees:` fact. Never on a `chantier/*` branch, never in the main checkout.
- *What is kept.* Prototypes, scripts and measures worth keeping are copied to the study's folder (`prototypes/`, `experiments/`) before a worktree is removed.
- *Subagents* (D6). Each has its own question and its own worktree. They run on the session's model unless the owner names another. None implements a CR.
- *Report.* `04-study-report.md`: the question, the method, the measures, the conclusion, and the findings, one bullet each (what, why, its evidence).
- *Review.* On the owner's word only (section 2).
- *End.* Present the result in the chat, then ask the owner what comes of it, through the host's question tool:
  - **nothing**: `triage <folder> --done --note "<the owner's words>"`;
  - **one CR**: the study's own folder stays where it is and becomes that CR, to be grilled, with its report beside it;
  - **several CRs**: `file` one item each, its request naming the study's slug and `04-study-report.md`, then `triage <folder> --done`.

  Then remove your worktrees and stop your background tasks. The last message says what was decided and whether the session can be closed.
- *Never.* Commit, push, open a PR or write on the forge; `open`, `order`, or start a Driver, a Foreman or a spec-writer; file a CR or close the study without the owner's word; `git stash`; put a secret or personal data in a CR folder.

**`skills/chantier/roles.yaml`**

- The `study-driver` entry becomes `researcher`: `kind: steering`, `session_model: true`, `started_by: [user, chief-of-staff, griller]`, `writes: none`, no wrapper, `first: null`.
- Its `commands`: `seat`, `access`, `rules`, `file`, `triage`, `summary`, `brief`, `host`, `help`.
- `gone` gains `study-driver: researcher`, so a `chantier.yaml` that sets the old name is read with the existing warning.
- The `study_pr` field goes, with its reader in `roles_data.py` and its two uses (`inspector`, `verifier`).

**`brief researcher [<folder>]`** (`commands/brief.py`, `brief_closing.py`)

- The folder is optional and resolved by `cr_folder`. With or without it, the brief holds the card, the floor and these facts: the planning folder, the project instructions, the host, `session title:`, `worktrees: <the project's worktrees folder>/study-<slug>[-<n>]`, and the study's folder when one is given.
- It must not take the issue Griller's path, which `_facts` uses today for any steering role given a folder.
- It prints the `=== start` block, which only a session starting another one uses.
- The title is `[<code>] 💬 Project · Researcher`, then ` · <subject>` (`help titles`).

**Started from another session.** On the owner's word, the Chief of Staff or a Griller starts it by a new host row, `start-researcher`, in the three `references/hosts/*.json`, modelled on each host's `start-foreman` row:

| Host | Means | Mark |
| --- | --- | --- |
| T3 Code | `t3_thread_launch` on the root workspace, title and model from the brief | untested until C9 |
| Claude Code | `mcp__ccd_session__start_session`, no worktree | untested |
| Copilot | `create_session`, no worktree | untested |

Where the start is refused, the session gives the owner one block to paste: open a new session on the main checkout and type `/chantier:researcher <slug>`. The row has its section in each `docs/proofs/*.md`.

**The router** (`skills/chantier/SKILL.md`) offers the Researcher as a third role when no Chief of Staff is live. `topics/seat.md`, `reload.md`, `titles.md` and `first-turn.md` name it. In `topics.json`, `researcher` joins the topics a Griller session needs that also apply to it: `session-shell`, `session-start`, `session-start-surface`, `seat`, `first-turn`, `reload`, `titles`, `planning-sync`, `griller-offline`, `grill-backlog`, `host-compact`.

**After a compaction.** `ROLE_SKILLS` and `WHO` in `hooks/register.tsx` gain `researcher`, so the session reloads its own skill.

### 2. The study reviewer

- `study-reviewer` stays a critic agent on both hosts, read-only, with its models unchanged. Its parent is now the Researcher: `started_by: [researcher]`, and the first line becomes `chantier study-reviewer for the Researcher, in the project <root>.` This changes in `roles.yaml`, both wrappers (bodies identical) and the first-line table of `concepts.md`. The `start-study-reviewer` host rows move to `researcher`.
- `references/study-reviewer.md` is rewritten to be hyper critical:
  - Treat each claim as wrong until the evidence shown holds it.
  - Look for what the report does not say: another explanation of a measure, a case not tried, a sample too small, a conclusion wider than its measures, a finding not worth a CR.
  - Read the question in `intake/request.md`, `01-intent.md` and `02-answers.md`. A study has no `03-change-spec.md`.
  - Work on an unfinished report when started before the end, and say what was missing.
  - The Researcher's open worktrees may be read, never written.
- The reply keeps its shape (`sound`, `weak` or `wrong` for the method, the measures and the conclusion; `keep`, `doubt` or `drop` per finding; the verdict), preceded by one paragraph: the strongest objection to the study.
- The Researcher saves the reply whole in `work/study-review-<n>.md`, shows it to the owner with its own answer to each objection, and corrects the report where the reviewer is right. It never hides or softens an objection.
- `brief study-reviewer <folder>` takes a folder of the inbox, the backlog or `3-ready`. The exception for a batch's study in `brief_folder.py` goes.

### 3. The batch no longer runs studies

- **Joining.** `open` and `order add` refuse a specification that says `kind: study`, before anything moves, a release's fix file included:
  `refused: <folder> is a study (kind: study in its specification); a batch runs no study: run it in a Researcher session (/chantier:researcher <folder>), or remove the line if it is a change`.
- **A study already recorded** in an open batch by an earlier version: `take` refuses it and names both ways out, `order drop <cr>` then a Researcher session. `order drop`, `order accept`, `order merged`, `status` and `close` still work on it.
- **`validate`** reports a `kind: study` line as a gap, with the same way out. A `pr: yes` line has no effect on any CR and is reported so.
- **Removed**: `agents/study-driver.md`, `com.github.copilot/agents/chantier-study-driver.agent.md`, `references/study-driver.md`, `topics/study-pr.md` and its `topics.json` entry; `STUDY_PR_STEPS`, `STUDY_WRITE` and `STUDY_HANDBACK` (`core/driver_steps.py`) with `study_step` (`status/advice.py`); the paths that only start or advance a study in `commands/driver.py`, `driver_checks.py`, `facts.py`, `joining.py`, `driver_prompt.py`; the `study-driver` entries of `commands/brief.py`, `brief_closing.py` and `playbook/context.py`.
- **Kept, for past records (D3)**: `CrEntry.kind == "study"`, `study_pr`, the `study` phase, and what reads them to show or close a batch: history, costs (`core/driver_roles.py` keeps `study-driver` as the label of past spend), the board's pages and timelines, and the web client, which does not change.
- `kind: pruning` and its Driver do not change.

### 4. The cards that route a study

- `chief-of-staff.md`, "Studies", and `griller-skill.md`: when a request's result looks like a report rather than a change, propose a Researcher session. On the owner's yes, start it on that folder; the item stays where it is. No more question about a PR or the paths it delivers.
- `griller.md` (started from the board): it says the same and tells the user to open the session, since it starts none.
- `concepts.md`: **study** is redefined as an exploratory session whose files are in a CR folder and which joins no batch. **Study with a PR**, the `study-driver` row, the `with a PR:` note and the escalation mentions go.
- R4, in `concepts.md` and `topics/no-pr-handback.md`: a CR ends with a PR. Ending with none is a rare exception: most often the CR was reworked and cut into several, else a QA CR or a release that published nothing.
- `topics/no-pr-accept.md` loses its study lines. The rule on filing findings stays for the other CRs with no PR.
- `topics/spec-writer-extras.md` loses the `kind: study` and `pr: yes` instructions: a request that is a study gets no specification, and the spec-writer says so in its questions. `inspector.md` loses its line on a study's PR, `foreman.md` its mention of the `study-driver`.
- `topics/demo.md`: the Chief of Staff's own subagent serves an exploration or a prototype; a study goes to a Researcher.

### 5. Configuration, project files and documentation

- `config/chantier.defaults.yml`: `study-driver` becomes `researcher` on the three hosts, same values. The comment on context limits no longer lists the study.
- `AGENTS.md` and `CONSTITUTION.md` ("`brief`", "`judge`"): the model picked "at a study's review ask" becomes the one the user names when asking the Researcher for a review. `judge`'s study clause is limited to past records.
- Six skills instead of five: `.github/plugin/plugin.json`, `scripts/version.py`, `scripts/install_t3code_skills.py`, the `skills` host rows, the `justfile` comment, `README.md`, `CONTRIBUTING.md`, `docs/hosts.md`, `docs/tutorial-claude-code.md`. Agent counts are corrected where a page gives one.
- `docs/agents-and-models.md`: the role's row, and the list of Drivers with an effort.
- `evals/kit/audit.py` (`DRIVERS`, `study_write`), `quiz.py`, `copilot_models.py` and `evals/copilot/RUNBOOK.md`: the study Driver goes.
- The PR body tells T3 Code users to run `just install-t3code-skills` again after the merge, or the new skill is not found.

## Out of scope

- A page, button or state for studies in the Chantier Board or Chantier Web, and a Researcher started from the board.
- The SVG diagrams in `docs/` and Chantier Web's help texts.
- A budget or a cost report for a study session.
- `study-fuse-command-sequences` and the other inbox items that look like studies: they are not touched here.
- Rewriting published release notes, archived CRs or saved eval results.

## Evidence

Tests read the shipped files at the head under test. A prepared text is used only for what those files cannot hold.

- **C1**: `brief researcher` with no folder, with an inbox folder and with a backlog folder prints the shipped card, the floor, the title and the `worktrees:` fact, and the study's folder when given. It never prints the issue Griller's facts.
- **C2**: `open` and `order add` refuse a prepared specification with `kind: study`, with the text above, and move no file. The same CR joins once the line is removed.
- **C3**: a prepared open batch that already records a study: `take` is refused with both ways out; `status`, `order drop`, `order accept` and `close` work. Past studies, with and without a PR, still show in the history, the costs and the board's times.
- **C4**: `validate` reports `kind: study` and a stray `pr: yes`; `kind: pruning` behaves as before.
- **C5**: a `chantier.yaml` that sets `study-driver` gives the "is gone" warning naming `researcher`. One that sets `researcher` changes the model in the brief's start block. Checked on the three hosts.
- **C6**: `brief study-reviewer` works on a study folder of the inbox and of the backlog with no `03-change-spec.md`, starts with the new first line, and on T3 Code `--offered` still selects the named model.
- **C7**: `just roles` passes, both hosts' `study-reviewer` bodies are identical, and a search of the shipped cards, agents, configuration and docs finds no `study-driver` or `study-pr` outside `gone`, the readers of past records, the release notes and the eval results.
- **C8**: `just mod` passes, with a case showing that a session that loaded `chantier:researcher` is told to reload that skill after a compaction.
- **C9**: a real run on T3 Code, transcript kept. A Researcher thread is started from another session on a throwaway inbox item; the owner's role sends a correction midway and the study follows it; a prototype runs in a detached worktree; the result is shown; no reviewer starts until asked, then one does and its objections are shown. Afterwards the worktrees are gone, the main checkout is unchanged, and no branch, commit or PR was made.
- **C10**: the three endings (nothing, one CR, several), on prepared folders with the real commands: each folder ends in the stage the card says, and each filed item names the study and its report.
- **C11**: `brief` byte figures are set for `researcher` and `study-reviewer` in `test_brief_bytes.py`. The PR gives the total size of the references before and after; it should go down.

Host matrix for starting a Researcher from another session: T3 Code is proved by C9. Claude Code and Copilot stay marked untested, with the block to paste as their way out.

Gates: `just check`; `just mod`, since `hooks/` changes; the long gate, since the CLI and the cards change; and the local Windows `scenario` run where `AGENTS.md` asks for it.

## Notes for the batch

`skills-use-the-launcher` rewrites the `$CHANTIER` paragraph of every skill. Whichever of the two lands second applies that paragraph to all six skills. Neither needs the other's result, so this is not a dependency.

## Questions for the Chief of Staff

Answered in `02-answers.md`, which wins: Opus 5.6 at effort high (1), removal confirmed (2), diagrams in a follow-up (3).

1. **Model of a Researcher started from another session.** D4 keeps the study Driver's: Sonnet 5.6 at medium effort on Claude Code and T3 Code. For the two studies of 2026-12-24 the owner asked for Opus 5.6 at xhigh. Should Opus be the shipped default? Recommended: ask the owner, since it changes the cost of every study.
2. **Studies that end with a PR (D2).** That path shipped recently, as CR-623, and this CR removes it. The owner's words point that way, but no answer names it. Confirm the removal? Recommended: yes.
3. **Diagrams.** The `how-chantier-works` SVGs show the Griller as an optional session. Should the Researcher be added in a follow-up CR? Recommended: yes, separately.
