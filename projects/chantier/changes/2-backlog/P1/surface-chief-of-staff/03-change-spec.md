# Rename the per-project Chief of Staff to Site Manager

## Goal

The user wants one deputy above all their projects, named **Chief of Staff**. That name is taken
today by the role that steers one project. This CR frees it: the per-project role becomes the
**Site Manager**, with the same work, and no role is called Chief of Staff any more.

This is the first of two CRs in a stack. The second, `surface-chief-of-staff-role`, adds the new
Chief of Staff and its watch. This CR alone leaves chantier whole and usable, and depends on nothing
in the second.

Paths are relative to the chantier repository. `<cli>` stands for
`skills/chantier/scripts/cli/src/chantier`.

## Decisions

The user's, or settled on the user's behalf in `02-answers.md`. The numbers are shared with the
second CR's specification.

### Those this CR carries out

- **D3**: Today's per-project Chief of Staff is renamed Site Manager. The Foreman, the Drivers and
  the workers are unchanged.
- **D4**: Merges, releases and the grill stay between the user and the Site Manager, as today.
- **D6**: No backward compatibility. The project's existing history keeps working.
- **D7**, its first half: the documentation and the SVG diagrams are updated. The new multi-project
  SVG is the second CR's.
- **D8**: Delivery is two CRs in a stack: the rename, then the new role with its watch.
- **D9**: The spec critic checks this specification.
- **D10**: The inbox request on T3 Code's captain mode (`intake/captain-mode-request.md`) is merged
  into this subject. Where it differs (a transition in which the old name still works, the name
  "project lead"), the decisions here stand. Captain mode itself is studied later: this work neither
  waits for it nor depends on it.
- **D11**: Destination: the next batch (`3-ready`).
- **D12**: The rename reaches `main` at the end of the batch: everything merges last, then every
  session starts again as Site Manager.
- **D17**, its first half: the Site Manager's session title says `SM`.

### Those the second CR carries out

Listed so that none is lost; nothing of them is built here.

- **D1**, **D2**, **D15**, **D16**: the new Chief of Staff, its limits and the events it is told.
- **D5**, **D18**: the messages between Site Managers, made official by a prefix.
- **D13**, **D20**: what an order or an agreement relayed by the Chief of Staff is worth.
- **D14**, **D21**: its watch with no Board running, and when that watch ends.
- **D17**, its second half: the title `[<code>] 💬 All projects · CoS`.
- **D19**: the check of the strategic direction, only when the user asks.

Until the second CR, the Site Manager's rules on whose word counts stay as they are today.

## What changes

### Names

| Today | After |
| --- | --- |
| Chief of Staff (in words) | Site Manager |
| `chief-of-staff` (role id, `brief`, `help --for`) | `site-manager` |
| `/chantier:chief-of-staff` | `/chantier:site-manager`, same arguments |
| `[chief-of-staff→foreman]`, `[foreman→chief-of-staff]`, `[griller→chief-of-staff]`, `[issue-griller→chief-of-staff]`, `[chief-of-staff→issue-griller]` and any other prefix with the role | the same with `site-manager` |
| `[chief-of-staff→foreman] chief-of-staff <session id>` (hand-over of the seat) | `[site-manager→foreman] site-manager <session id>` |
| `chantier <role> for the Chief of Staff, in the project <root>.` | `chantier <role> for the Site Manager, in the project <root>.` |
| `chantier Foreman n°<n> of batch <batch>, for the Chief of Staff <session>.` | the same with `Site Manager` |
| `[<code>] 💬 Project · CoS`, and with ` (Batch <nn>)` | `[<code>] 💬 Project · SM`, and with ` (Batch <nn>)` |

A short form a user or an agent reads ("the Chief", "become chief of staff") follows too.

### Role data, cards and skills

- `skills/chantier/roles.yaml`: the role `chief-of-staff` becomes `site-manager`, with its card, its
  commands and every `started_by`, first line and description that names it. The `gone:` map gets no
  entry: it maps a removed role to its replacement, and the second CR uses the old id again.
- `skills/chantier/references/chief-of-staff.md` becomes `site-manager.md`.
- **Every** card, topic and host file under `skills/chantier/references/` that names the role takes
  the new name. This is not a closed list; among the easily missed: `configure.md`,
  `demo-driver.md`, `pruning-driver.md`, `researcher.md`, `spec-writer.md` and
  `hosts/claude-code.md`.
- The topics with the role in their file name (`refused-push-chief*`, `refused-rebase-chief`,
  `release-chief*`, `stack-changes-chief`) are renamed, with every pointer to them and their entries
  in `topics.json`.
- The host rows `references/hosts/{claude-code,t3code,copilot}.json`: the `roles` lists, the texts,
  and the capability `message-chief`, which becomes `message-site-manager`. No row's mark changes: a
  rename proves nothing new. The heading of that capability in `docs/proofs/{claude-code,copilot,t3code}.md`
  follows, since each heading matches a row; the dated text under it does not change.
- `skills/chief-of-staff/` becomes `skills/site-manager/`. The router `skills/chantier/SKILL.md`
  offers the Site Manager, and the other skills that name the role follow (`configure`, `griller`,
  `researcher`, `status`). So do the skill lists and descriptions:
  `scripts/install_t3code_skills.py`, `scripts/version.py`, `.github/plugin/{plugin,marketplace}.json`,
  `.claude-plugin/{plugin,marketplace}.json`, `docs/hosts.md`.
- `agents/*.md` and `com.github.copilot/agents/*.agent.md` that name the role change together; their
  bodies stay identical.
- `hooks/register.tsx` (`ROLE_SKILLS`, `WHO`) and `hooks/register.test.tsx`.

### The CLI, the Board and the clients

- Every message, help text, advice and `next:` line the CLI prints, and the code that recognises the
  role by its id or by its prompt line: `commands/` (`brief*.py`, `session_title.py`, `seat.py`,
  `judge.py`, `msg.py`, `orders*.py`, `issues_budget.py`, `cost/` among others), `costs/`,
  `status/`, `forge/`, `plansync/`, `board/` and `declare/` under `<cli>`.
- The web client in English and French (`<cli>/clients/web/js/i18n/`), its help topic
  `chief_of_staff` and the anchor of `docs/use-cases.md` that topic opens, and its `DESIGN.md`. The
  Board's page that asks for the key (`<cli>/board/key_page.py`) has both languages too.
- The terminal client (`<cli>/clients/tui/model.py`).
- In French the name stays "Site Manager", in English like the other role names.

### History

- Nothing already recorded is rewritten: batch records and reports, events, cost receipts, closed
  CRs, release notes (`docs/release-notes/`), eval results (`evals/results/`), and the dated text of
  the proofs (`docs/proofs/`).
- Stored **values** that carry the old name keep being read, and are shown as the Site Manager: the
  event field `actor: "chief-of-staff"` (in the Board's Recent activity and in a CR's log), the cost
  row type `chief-of-staff`, the event kind `chief`, the receipt share `chief`, and
  `chief_transcript` / `chief_transcripts` in `batch.json`.
- Stored **text** is shown as it was written: a closed batch's report, a note, an ask, a CR's title,
  the session title in `seat.json`. That title changes when the seat is next taken.
- New events and cost rows are written with `site-manager`. The internal names `chief`,
  `chief_transcript`, `chief_transcripts` and the like (keys, functions, CSS variables) may stay:
  no user reads them.
- The cost and audit tools (`<cli>/commands/cost/`, `<cli>/costs/`, `evals/kit/audit.py`,
  `evals/kit/behaviour.py`) read transcripts of past sessions. Where they recognise the role by its
  prompt line or its skill name, they recognise the old form and the new one. `audit.py` also reads
  the label `Chief of Staff, steering the batch` in what `cost` prints: it follows the new label.
- The skill name `chantier:chief-of-staff` comes back with the second CR for another role. So the old
  name is read as the Site Manager only in a transcript that a batch's record names as its own
  steering session's, or in a saved run made before this CR.
- A batch opened under the old name and still open at the switch is history too: a session started
  under the new name takes the seat, steers it and closes it.
- This reading of old data is not an alias. The old command, `brief chief-of-staff` with its old
  meaning and the old message prefixes are not accepted (D6).

### Rules, docs, tests and evals

- `AGENTS.md` and `CONSTITUTION.md`: the name only; no rule changes.
- `README.md`, `CONTRIBUTING.md`, `docs/*.md`, `docs/demo/README.md`, and every SVG in `docs/` that
  shows the role, with its paired `-texts.md` where there is one.
- Current pictures in `docs/` that show the old name are taken again under
  `.agents/guidelines/screenshots.guidelines.md`. Those in `docs/release-notes/` stay.
- The example project `docs/demo/projects/shop-api/` stands for current data: its events and its seat
  title take the new name.
- The CLI's tests, `scenario/`, `evals/quiz/chief-of-staff/` (becomes `evals/quiz/site-manager/`, its
  cases included), the other quiz cases that name the role, `evals/kit/` and the runbooks. The frozen
  CRs of `evals/kit/sandbox-crs/` do not name the role and are not touched.

### The switch

- chantier runs live from the main checkout, and a session started before the merge still holds the
  old name in its context. So the two CRs merge last in the batch, on top of its stack, one after the
  other. Then every session of every project of the surface starts again: `/chantier:site-manager`
  for each project, and a new Foreman for a batch that is still running.
- This CR's PR gives the text for the release notes. It says:
  - the new name and command, and that the old ones are not accepted;
  - that every session starts again;
  - that T3 Code users run `scripts/install_t3code_skills.py` again;
  - that the planning surface's `AGENTS.md`, and any rule file of the user's own that names the Chief
    of Staff for a project's work, are to be reworded to Site Manager at the switch.
- The planning surface's `AGENTS.md` names the role once, for a sync `conflict`. It is in another
  repository, so no PR of this work changes it: the Site Manager rewords it at the switch, on the
  user's word.

## Out of scope

- The new Chief of Staff, its watch, its messages and the multi-project diagram: the second CR.
- An alias or a transition period for the old name.
- Any change to what the Site Manager, the Foreman, the Drivers or the workers do.
- Rewriting past records, reports, release notes or eval results.
- T3 Code's captain mode (https://github.com/pingdotgg/t3code/pull/67294).

## Evidence

Tests stay few, parametrized and within the time limit of `AGENTS.md`. Each check of a shipped file
reads that file at the head under test. The ids missing below went to the second CR's specification;
C32 and above are new.

The name:

- **C1**: A search of the tracked text files at this CR's head finds the old name only in the history
  and in the readers of old data named in "History". The search:
  - ignores case;
  - takes `-`, `_`, a space or nothing between the words, and the plural, so that `chief_of_staff`,
    `Chief-of-Staff` and `Chiefs of Staff` are found;
  - finds the words split over two lines, with an indent, a comment mark or the quotes of a joined
    string between them. About 50 places are split so today, and a search line by line misses them;
  - takes `CoS` as a word in any case (`CoS`, `COS`, `cos`), and as a part of a name (`sign_cos`,
    `audit-cos-prompt`).

  File names are searched too. The PR lists what remains, each with its reason. It is a check of this
  PR and not a permanent test, since the second CR uses the name again.
- **C32**: The word `chief` left alone is found in no card, topic, host file, doc, printed message or
  client text; what remains is internal names.
- **C2**: `brief site-manager` prints the Site Manager's brief, and each agent it starts gets a first
  line that says `for the Site Manager`. At this CR's head `brief chief-of-staff` is refused as an
  unknown role.
- **C24**: The printed titles are `[<code>] 💬 Project · SM` and, for a direct batch,
  `[<code>] 💬 Project · SM (Batch <nn>)`.
- **C7**: `just roles` passes: the agent files of both hosts match `roles.yaml` and their bodies are
  identical.
- **C33**: Every pointer to a renamed card, topic, capability or docs anchor resolves: `help <topic>`
  for each renamed topic, `host message-site-manager` on the three hosts, and the web help topic's
  link to `docs/use-cases.md`.

The history:

- **C3**: A record holding the old stored values (`actor`, cost row type, `chief` event and share,
  `chief_transcripts`) is read by `status`, `cost`, the Board and the terminal client without error,
  and shows "Site Manager". The record is a prepared text, since the repository will ship none with
  the old name. It is paired with **C4**.
- **C4**: On the real surface, read-only, the Board's History, Costs and Dashboard pages of the
  chantier project give the same batches, counts and amounts before and after the rename, and
  `git status` of the surface shows no change caused by the reading.
- **C5**: New events and cost rows carry `site-manager`.
- **C6**: `evals/kit/audit.py` and `evals/kit/behaviour.py` give the same figures before and after on
  one saved run made under the old name. Only the role's label differs.
- **C23**: A batch opened under the old name, its record holding the old values, is taken over by a
  session of the new name and closed, with its cost priced. It is a prepared record, for the same
  reason as C3.

The docs and the gates:

- **C9**: Before and after pictures of the changed Board pages and of each changed SVG are in the PR,
  and none shows the username or the home folder.
- **C34**: The PR holds the release notes' text with the four points of "The switch".
- **C8**: `just mod` passes, since this CR changes `hooks/`.
- **C21**: The PR's `just check` and `just eval-dry-run` jobs pass on Linux and Windows, and
  `just scenario (ubuntu-latest)` is green at the PR's head. The local Windows run
  (`chantier gate <cr> scenario`) is owed by the CR on top of the stack, as `AGENTS.md` asks.
- **C22**: The size of each brief is measured before and after
  (`skills/chantier/scripts/cli/tests/test_brief_bytes.py`). The rename raises no figure.

## Questions for the Chief of Staff

None. The two questions of the previous version (which agreements may be relayed, when the watch
ends) are answered, and belong to the second CR.
