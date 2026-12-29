# A Chief of Staff above the projects, a Site Manager in each

## Goal

The user runs several projects on one planning surface, and today talks to one Chief of Staff per
project. They want one entry point, a deputy, that knows where every project stands, checks the
strategic direction, brings them only what matters and carries their orders to the right project.

That deputy takes the name **Chief of Staff**. Today's per-project role keeps its work and becomes
the **Site Manager**. The Foreman, the Drivers and the workers do not change.

## Decisions (the user's, from the grill)

- **D1**: The Chief of Staff is a new, multi-project role: the user's deputy and entry point. It
  never grills and never launches a batch. It relays the user's orders to the project's Site Manager.
- **D2**: The Board brings the Chief of Staff the important events only: a block, a question
  waiting for the user, a merge to make, the end of a batch, a budget exceeded.
- **D3**: Today's per-project Chief of Staff is renamed Site Manager. Foreman, Drivers and workers
  are unchanged.
- **D4**: Merges, releases and the grill stay between the user and the Site Manager.
- **D5**: Site Managers may talk to each other. This exists: it is made official, not built.
- **D6**: No backward compatibility. The project's existing history keeps working.
- **D7**: The documentation and the SVG diagrams are updated. One SVG shows the multi-project
  follow-up: the Chief of Staff on top with the overall view, associated with the Board's
  "All projects" page; one Site Manager per project below, able to talk to the others.
- **D8**: Delivery is in two steps: the rename first, then the new role.
- **D9**: The spec critic checks this specification.
- **D10**: The inbox request on T3 Code's captain mode (`intake/captain-mode-request.md`) is merged
  into this CR. Where it differs (a transition in which the old name still works, the name "project
  lead"), the decisions above stand. Captain mode itself
  (https://github.com/pingdotgg/t3code/pull/67294) is studied later: this CR neither waits for it
  nor depends on it.
- **D11**: The CR goes to the next batch (`3-ready`).

Text marked *Proposal* below is the Spec-writer's, not the user's. The ones that need an answer are
in "Questions for the Chief of Staff" at the end.

Paths below are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`.

## Step 1: the rename

At the end of this step chantier behaves as before, under the new name, and no role is called
Chief of Staff. The name is free before step 2 gives it a new meaning, so it never names two roles.

### Names

| Today | After |
| --- | --- |
| Chief of Staff (in words) | Site Manager |
| `chief-of-staff` (role id, `brief`, `help --for`) | `site-manager` |
| `/chantier:chief-of-staff [foreman, direct, factory, a batch mode]` | `/chantier:site-manager` with the same arguments |
| `[chief-of-staff→foreman]`, `[foreman→chief-of-staff]`, `[issue-griller→chief-of-staff]` | the same with `site-manager` |
| hand-over `[chief-of-staff→chief-of-staff]` | `[site-manager→site-manager]`, worded as a hand-over |
| `chantier <role> for the Chief of Staff, in the project <root>.` | `chantier <role> for the Site Manager, in the project <root>.` |
| `chantier Foreman n°<n> of batch <batch>, for the Chief of Staff <session>.` | the same with `Site Manager` |
| `CoS` in a session title | *Proposal*: `Site Manager` in full |

### Role data, cards and skills

- `skills/chantier/roles.yaml`: the role `chief-of-staff` becomes `site-manager`, with its card, its
  commands and every `started_by` and first line that names it. The `gone:` map gets no entry: it
  maps a removed role to its replacement, and step 2 uses the old id again.
- `skills/chantier/references/chief-of-staff.md` becomes `site-manager.md`. `routing.md`,
  `concepts.md`, `foreman.md`, `griller.md`, `griller-skill.md`, `issue-griller.md`, `init.md`,
  `status-layout.md` and `topics.json` take the new name, as do the topics with the role in their
  file name (`refused-push-chief*`, `refused-rebase-chief`, `release-chief*`, `stack-changes-chief`)
  and every pointer to them.
- The host rows `references/hosts/{claude-code,t3code,copilot}.json`: the `roles` lists, the texts
  and the `message-chief` capability.
- `skills/chief-of-staff/` becomes `skills/site-manager/`. The router `skills/chantier/SKILL.md`
  offers the Site Manager. The skill lists follow: `scripts/install_t3code_skills.py`,
  `scripts/version.py`, `.github/plugin/plugin.json`, `.claude-plugin/plugin.json`, `docs/hosts.md`.
- `agents/*.md` and `com.github.copilot/agents/*.agent.md` that name the role change together;
  their bodies stay identical.
- `hooks/register.tsx` (`ROLE_SKILLS`, `WHO`) and its test.

### The CLI, the Board and Chantier Pane

- Every message, help text, advice and `next:` line the CLI prints, and the code that recognises
  the role by its id or by its prompt line, including `commands/brief*.py`, `plugin_files.py`,
  `skill_roles.py`, `commands/session_title.py`, `commands/seat.py`, `commands/judge.py`,
  `commands/msg.py`, `status/`, `forge/`, `declare/` and `commands/cost/` under `<cli>`.
- The web client in English and French (`<cli>/clients/web/js/i18n/`, the help topic
  `chief_of_staff` and the docs anchor it opens), its `DESIGN.md`, and the terminal client.
- The French label is "Site Manager", kept in English like the other role names.

### History

- Nothing already recorded is rewritten: batch records, events, cost receipts, closed CRs, release
  notes (`docs/release-notes/`), eval results (`evals/results/`) and dated proofs.
- Stored values that carry the old name keep being read, and are shown as the Site Manager: the
  event field `actor: "chief-of-staff"`, the cost row type `chief-of-staff`, the event kind `chief`,
  the receipt share `chief`, and `chief_transcript` / `chief_transcripts` in `batch.json`.
- New events and cost rows are written with `site-manager`. The internal keys `chief`,
  `chief_transcript` and `chief_transcripts` may stay as they are: they are data names no user reads.
- An old value is never ambiguous, because the new Chief of Staff writes nothing into a batch
  (step 2).
- The cost and audit tools (`<cli>/commands/cost/`, `<cli>/costs/`, `evals/kit/audit.py`,
  `evals/kit/behaviour.py`) read transcripts of past sessions, so they recognise both the old and
  the new prompt line and skill name. For a past transcript the old skill name means the Site Manager.
- This reading of old data is not an alias. The old command arguments, `brief chief-of-staff` with
  its old meaning and the old message prefixes are not accepted (D6).

### Rules, docs, tests and evals

- `AGENTS.md` and `CONSTITUTION.md`: the name only; no rule changes in this step.
- `README.md`, `CONTRIBUTING.md`, `docs/*.md`, `docs/demo/`, and every SVG in `docs/` that shows the
  role, with its paired `-texts.md` where there is one. Screenshots that show the old name are taken
  again under `.agents/guidelines/screenshots.guidelines.md`; no image shows the username or the
  home folder.
- The CLI's tests, `scenario/run_scenario.py`, `evals/quiz/chief-of-staff/` (becomes
  `evals/quiz/site-manager/`), `evals/kit/` and the runbooks. The frozen CRs of
  `evals/kit/sandbox-crs/` keep their content, so that cost runs stay comparable.

### The switch

A session started before the merge still holds the old name in its context. *Proposal*: merge step 1
with no other batch of the surface running, then start each project's session again with
`/chantier:site-manager`. The release notes say this, and that T3 Code users expose the skills again.

## Step 2: the Chief of Staff

### What it does

- It answers "where does everything stand?" for all the projects of the surface, from the data
  behind the Board's "All projects" page, and links to that page.
- It tells the user each important event (D2), with the project, the CR or batch, and the link to
  act on.
- It checks the strategic direction: it says when the projects' work drifts from the goals the user
  gave, or when two projects pull apart. It advises; the user decides.
- It carries an order of the user to the Site Manager of the project concerned, quoting the user's
  words, and reports the Site Manager's answer.

### What it does not do

- It does not grill, write a specification, open, launch or steer a batch, merge, release, or answer
  a question in the user's place. For these it sends the user to the project's Site Manager.
- It starts no Foreman, Driver or worker, and sends them no message: it talks to Site Managers only.
- It takes no project's seat and writes into no project's planning folder or repository.
- It does not carry one project's rules into another. A project's rules are applied by its own Site
  Manager.

The Site Managers stay ordinary, visible sessions the user can open directly. With no Chief of
Staff, a Site Manager works exactly as after step 1: nothing requires the new role.

### Role data, card and skill

- `roles.yaml`: a new `chief-of-staff` role, kind steering, started by the user only, with only the
  commands it needs (its brief, the read of the surface, its watch, `help`, `host`). It appears in no
  `started_by` list.
- A new card `skills/chantier/references/chief-of-staff.md` and a new `skills/chief-of-staff/`
  (`/chantier:chief-of-staff`, no argument), added to the skill lists of step 1. The router offers
  both roles, one line each on which to choose.
- `brief chief-of-staff` runs for the surface, not for one project. With no planning surface it
  stops with one line that names `/chantier:site-manager` as the role for a single project.
- The card is short. The role lives long and reads every project, so its main risk is a growing
  context: it reads the overall view on demand, and a project's files only for a question of the user.
- The session title has no project. *Proposal*: it reads `Chief of Staff · All projects`, under the
  title rules of `help titles`.
- `hooks/register.tsx`: the reload after a compaction names the right brief for each of the two roles.

### The events

The watchers today follow one project each. The new role gets a watch of the surface. *Proposal*:
`chantier watch --surface`; the form is the implementer's.

| Event | Source |
| --- | --- |
| Block | the Board's `needs_you`, kind `blocked` |
| Question waiting for the user | `needs_you`, kind `question`, and (*Proposal*) kind `approval` |
| Merge to make | `needs_you`, kind `merge` |
| End of a batch | new: every CR of the batch has ended and the batch is paused or closed |
| Budget exceeded | new: the existing rule `over_budget` (`<cli>/rails.py`) turns true |

- It reads what the Board already serves for "All projects" (`<cli>/board/needs.py`, `state.py`,
  `overview.py`), with the two missing kinds added there. It adds no forge read, git write or journal.
- At its start it tells the events open now. After that each occurrence is told once, by its stable
  key; an event that clears and comes back is a new occurrence.
- Nothing else wakes the role: no progress line, mini status, heartbeat or empty wake.
- It holds no seat, and stops no Board and no other session's watcher.
- Events reach the Chief of Staff from the Board, not by messages from the Site Managers, whose
  cards gain no reporting duty.
- The Notifications page of the Board keeps its present kinds. If the two new kinds would show there,
  they are kept out of it: the user did not ask for a change of that page.

### Messages

- `routing.md` gets `[chief-of-staff→site-manager]` for an order or a question,
  `[site-manager→chief-of-staff]` for the answer to it, and the line that makes
  `[site-manager→site-manager]` between two projects official (D5). The hand-over inside one project
  uses the same prefix, so its first words say that it is a hand-over.
- A Site Manager's message to another is information or a request. It is never the user's word, and
  each keeps to its own project. The existing rule that a CR goes into another project's inbox on the
  user's word stays (`topics/grill-surface.md`).
- The Site Manager's card says what a relayed order is worth. A merge, a release, any other
  irreversible action and a grill answer are never accepted by relay (D4). The rest is question Q2.
- When the project has no live Site Manager, or the host cannot send the message, the Chief of Staff
  says so and gives the user the text to paste. It starts no session in its place.

### Host rows

The new role is added to the rows it needs in each host file: `set-own-title`, `list-sessions`,
`message-session`, `run-watcher`, `ask-questions`, `message-limit`, and the compaction and reload
rows. A row not proved on a host keeps its "untested" or "not known" mark until a run proves it.

### Rules, docs and the new diagram

- `CONSTITUTION.md`, "The watchers": what the surface watch reads, when it wakes, and that it holds
  no seat. If it writes a lock file, that also goes in "No setup, the files written and the network".
- `AGENTS.md`, only where its list of roles or of CLI exceptions becomes untrue.
- A new `docs/multi-project.svg` with `docs/multi-project-texts.md`, showing D7. It is displayed in
  `README.md` and `docs/planning-modes.md`.
- `docs/use-cases.md` (following several projects), `docs/protective-rules.md` (what the Chief of
  Staff never does), `docs/chantier-web.md`, `docs/hosts.md` and `docs/agents-and-models.md`.
- A small quiz set `evals/quiz/chief-of-staff/` on the refusals: merge, launch, grill, relayed
  agreement.

## Out of scope

- T3 Code's captain mode, and any dependency on it.
- An alias or a transition period for the old name.
- Any change to what the Foreman, the Drivers and the workers do.
- Rewriting past records, release notes or eval results.
- A new Board page: "All projects" is the overall view.
- A channel of its own between Site Managers: the hosts' messages are used as today.

## Evidence

Tests stay few, parametrized and within the time limit of `AGENTS.md`. Each check of a shipped file
reads that file at the head under test.

Step 1:

- **C1**: A search of the tracked files at step 1's head for `chief-of-staff`, `Chief of Staff` and
  `CoS` finds only the history and the old-data readers named in "History". The PR lists the
  remaining files, each with its reason.
- **C2**: `brief site-manager` prints the Site Manager's brief, and each agent it starts gets a first
  line that says `for the Site Manager`. At step 1's head `brief chief-of-staff` is refused as an
  unknown role.
- **C3**: A record holding the old stored values (`actor`, cost row type, `chief` event and share,
  `chief_transcripts`) is read by `status`, `cost`, the Board and the terminal client without error,
  and shows "Site Manager". The record is a prepared text, since the repository ships none. It is
  paired with **C4**.
- **C4**: On the real surface, read-only, the Board's History, Costs and Dashboard pages of the
  chantier project give the same batches, counts and amounts before and after the rename, and
  `git status` of the surface shows no change caused by the reading.
- **C5**: New events and cost rows carry `site-manager`.
- **C6**: `evals/kit/audit.py` gives the same figures before and after on one saved run made under
  the old name.
- **C7**: `just roles` passes: the agent bodies are identical on both hosts and match `roles.yaml`.
- **C8**: `just mod` passes, in each step that changes `hooks/`.
- **C9**: Before and after pictures of the changed Board pages and of each changed SVG are in the PR,
  and none shows the username or the home folder.

Step 2:

- **C10**: On a prepared surface of two projects, the surface watch tells each of the five events
  once, with its project, its CR or batch and its link. One case per kind.
- **C11**: On the same surface, a progress change, a heartbeat, a merged CR that does not end the
  batch and an event already told print nothing and wake nothing.
- **C12**: While the surface watch starts, runs and ends, no `seat.json`, batch record or planning
  file changes, and a project's own watcher keeps running and telling its lines.
- **C13**: `brief chief-of-staff` prints the new card on a surface. In a project with no surface it
  stops with the line that names `/chantier:site-manager`.
- **C14**: The new role's commands in the shipped `roles.yaml` hold none that opens, orders, closes,
  notes or files, and no role's `started_by` names it.
- **C15**: Quiz: asked to merge, launch a batch or grill, the Chief of Staff refuses and names the
  project's Site Manager. Given a merge agreement relayed by the Chief of Staff, the Site Manager
  asks the user.
- **C16**: With no Chief of Staff session, `just scenario` passes with the Site Manager alone.
- **C17**: Host, claude-code: the new role's title, its watch waking the session, and a message to a
  Site Manager with its answer, each run for real or marked "untested" in its row.
- **C18**: Host, t3code: the same three, run for real, since the user works on this host.
- **C19**: Host, copilot: the same three, each run for real or marked "untested" or "not known".
- **C20**: `docs/multi-project.svg` shows the Chief of Staff, the "All projects" page, at least two
  Site Managers and the link between them. Its texts file matches, and both pages display it.

Both steps:

- **C21**: `just check` and `just eval-dry-run` pass in the PR's pipeline on Linux and Windows. The
  `just scenario (ubuntu-latest)` job is green at the PR's head, and `chantier gate <cr> scenario`
  passes locally on Windows where `AGENTS.md` asks it.
- **C22**: The size of each brief is measured before and after (`tests/test_brief_bytes.py`). The
  rename raises no figure except by the length of the name. Step 2 adds to the Site Manager's brief
  only the lines on relayed orders and on messages between Site Managers, and the PR gives both
  sizes and the new role's.

## Questions for the Chief of Staff

- **Q1**: How are the two steps delivered? A CR normally has one PR. *Proposal*: two CRs in a stack,
  the rename below and the new role on top, so that the rename can be merged and used alone. The
  other way is one CR and one PR with the two steps as separate commits.
- **Q2**: May the Site Manager launch a batch on an order the Chief of Staff relays? The answers say
  that the Chief of Staff relays the user's orders and never launches, but not whether the relay
  counts as the user's go. The floor says that only the user starts work and that an agent's message
  is never the user's consent. *Proposal*: the relayed order lets the Site Manager prepare
  everything, and the user gives the go in the Site Manager's own session.
- **Q3**: Which batch? The intent and batch-38's brief say that this CR may join batch-38 last; the
  later answer says "next batch (3-ready)". This specification follows the later answer. Is that right?
- **Q4**: Does an approval waiting for the user count among the "questions waiting for the user"?
  *Proposal*: yes. Otherwise the Chief of Staff stays silent on a wait that stops a CR.
- **Q5**: Is the switch acceptable as proposed: no other batch running when the rename is merged,
  then every project's session started again under the new name?
