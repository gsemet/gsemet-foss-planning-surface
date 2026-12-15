# Demo driver: show the owner what a stack or a release delivers

Short name: `demo-driver`. Priority: P1. Destination: running batch batch-36.
Written from `01-intent.md` and `02-answers.md`. The code was read at `main` `4933875a` (v0.18.0).
A part marked **(open: Qn)** depends on a question at the end and is not decided here.

## Goal

The project owner sees and tries what was delivered, as a whole, before merging a finished stack and before a release. Today reviews and PR screenshots show pieces and rarely the whole view.

A new role, the **Demo driver**, runs a supervised review. It acts as a demo guide for the owner, not as a tester: it brings the owner to the right place in the running software, says what is there now and what a click will do, and the owner clicks. The owner experiences the behaviour agreed in the grill, and can spot implications or design choices they had missed.

## Decisions

| # | Decision | Source |
| --- | --- | --- |
| D1 | A new driver, the Demo driver. After merged pull requests, and ideally once before each release, it demonstrates what was delivered since the last release or by one finished stack, as a supervised review for the owner. The existing `demo-explorer` is never seen running. | A1 |
| D2 | It finds the bounds itself: from which version, and what to show. | A2 |
| D3 | It guides the owner through the software, mainly the UI: it writes or shows captures of the before, opens the page at the right place, and says what is there now and what clicking does. | A2 |
| D4 | It lets the owner experience the behaviour agreed in the grill and spot implications or design choices they missed. | A2 |
| D5 | It also shows the big choices and the architecture changes (performance, simplification), pointing to the docs or other resources. | A2 |
| D6 | When a stack is delivered entirely and the batch pauses, the Chief of Staff offers a demo of the whole stack, before the merge. Never for one PR of a stack. | A3 (a) |
| D7 | Before a release, the Release driver notes the parts not yet demonstrated and starts the Demo driver on them. | A3 (b) |
| D8 | Not remote: the project must run locally (a UI or an integrated browser). | A4 |
| D9 | During the demo the user clicks and the agent guides. | A6 |

## What exists today

- `demo-explorer` is a worker started by the Chief of Staff (`skills/chantier/roles.yaml`, card `references/demo-explorer.md`). It writes `demo/demo.md` in `4-batch/`, then ends. It never guides the owner: the Chief of Staff does, from that file (`references/topics/demo.md`).
- The offer is keyed to the Foreman's `ready-to-merge` (`references/topics/demo.md`, `references/status-layout.md`), while a stack batch reports `stack-ready-to-merge` (`references/topics/merge-stack-ready.md`). This may be why the offer is never seen; it was not proved.
- The CLI pauses a batch when its last CR has ended, so after the merge (`references/topics/batch-pause.md`). D6 asks for the offer before the merge **(open: Q1)**.
- `references/topics/direct-mode-accept.md` lists the demo among the things not done while the batch runs.
- `references/release-driver.md` says the Release driver starts no children, and its agent files give it no tool to start one. D7 conflicts with both **(open: Q2)**.
- Nothing records what was demonstrated, so D7's "parts not yet demonstrated" cannot be known **(open: Q4)**.

## What changes

Paths starting with `references/` are under `skills/chantier/`.

### 1. The role

- `skills/chantier/roles.yaml`: a `demo-driver` entry: its card, first line, starters, tools per host, unit, host rows and commands. It writes no code. Its kind and unit follow from Q2 and Q3: `brief` requires a lease of a Driver, and a unit of `none` takes none.
- `agents/demo-driver.md` and `com.github.copilot/agents/chantier-demo-driver.agent.md`, hand-written, with identical bodies.
- `config/chantier.defaults.yml`: its model list on each of the three hosts **(open: Q6)**.
- `commands/brief.py`, `commands/brief_closing.py` and `core/driver_roles.py`, only where the role's kind and unit need them. The brief gives the Demo driver what its card relies on: the repository, the batch, the planning folder, the bounds known to its starter, and the user's language. Today a batch role with no unit receives neither the planning folder nor the language, although `demo-explorer.md` counts on them.
- `references/hosts/claude-code.json`, `copilot.json` and `t3code.json`: how the role is started and how the owner talks with it **(open: Q3)**, each row marked proved only once tried.
- No new CLI command is asked for, and the CLI gets no rule of its own about this role: the roles stay data.

### 2. The card, `references/demo-driver.md`

A short card, in this order:

1. **Can it run here?** The project must run on the owner's machine, with a UI or an integrated browser. If it cannot, or the owner is remote, the Demo driver says so in one line and gives no demo.
2. **The bounds.** For a stack: the whole stack, from its base to its top. For a release: from the last release to the head to be released, less what was already demonstrated. It states the bounds to the owner before it starts.
3. **What to show.** It reads the PRs, then the CRs' intents, answers and specifications, then the code where needed. It picks what the owner can see or must know, and orders it as one visit of the product, not PR by PR.
4. **Prepare.** The software running at the head under demonstration, in a detached worktree outside the repository and never in the owner's checkout; the test data each step needs; and captures of the before. No image shows the username or the home folder (floor rule 8, `help pr-images`).
5. **Guide, one step at a time.** Show the before; open the page at the right place; say what is there now and what clicking does; let the owner click; wait for their word before the next step. The agent never clicks through the demo in the owner's place. Where the grill agreed a behaviour, it recalls it so that the owner can compare.
6. **The big choices.** Architecture, performance and simplification changes: what was chosen and why, with a link to the docs or another useful resource.
7. **The owner's remarks.** Noted word for word and handed to the starter at the end. The Demo driver fixes nothing and decides nothing. As today, the owner chooses what becomes of a problem: a note on the CR, a round of fixes, or an inbox item.
8. **The end.** What was shown, what was not and why, and the remarks; then it stops what it started itself (never a process by name or pattern) and removes its worktree and test data.

### 3. The Chief of Staff

- `references/topics/demo.md`: the offer becomes the Demo driver's. Once the stack is delivered entirely, the Chief of Staff asks in the user's language whether they want a demo of this whole stack before merging it. It makes no offer for a single PR, nor while a CR of the stack is still to come. Nothing starts without the user's yes, and a no leaves the merge ask as it is. The file's first paragraph, general rules on the Chief of Staff's subagents, is kept.
- `references/status-layout.md` and the `demo` trigger in `references/topics.json`: the same moment, named by the message a stack batch really sends (`stack-ready-to-merge`, with nothing `to come`).
- `references/topics/direct-mode-accept.md`: made consistent with that moment, so direct mode offers the demo too.
- `references/chief-of-staff.md` and `references/routing.md`: only the lines that name the demo or say who speaks with the user **(open: Q3)**.

### 4. The Release driver

- `references/release-driver.md`, or a release topic it already reads (`topics/release-take.md`, `topics/release-evidence.md`): before its first irreversible action, it lists what the release delivers that was not yet demonstrated and has the Demo driver started on it, by the route of Q2. With nothing left to show, it says so and goes on.
- The release approvals do not change: an irreversible action still waits for the user, and a demo is never an approval.

### 5. Documentation and lists

- `references/concepts.md` (role tables and first lines), `references/topics.json` (the topics the role may read), `CONTRIBUTING.md` (the card list), `docs/agents-and-models.md` (the model table, and the count of Drivers if the role is one).
- `docs/how-chantier-works.svg` and `docs/how-chantier-works-texts.md`: the Demo driver, started by the Chief of Staff and before a release.
- `AGENTS.md` only if an answer below changes a rule it states.

### 6. `demo-explorer`

Its fate is **open: Q5**. If it goes, its card, both agent files, `roles.yaml` entry, defaults, `topics.json` entries, documentation mentions, quiz case (`evals/quiz/demo-explorer/`, whose floor rule 8 case moves to the new role), eval kit lists (`evals/kit/audit.py`, `copilot_models.py`, `dry_run.py`) and tests go with it. Historical files (`docs/release-notes/`, `evals/results/`) stay as they are.

## Out of scope

- A remote demo, or one of a project that cannot run locally (D8).
- A demo of one PR of a stack (D6).
- Testing: the QA driver and the Verifier keep that work.
- A recorded video or an unattended demo: the owner clicks (D9).
- Fixing what the owner finds, or deciding the merge or the release.
- A new CLI command, a board page or a forge write.

## Evidence

Each check reads the shipped files at the head under test, never a copy.

1. `just check` is green on the PR's CI, with these tests updated: `test_roles_data.py` (role and wrapper counts, both hosts agreeing), `test_plugin_files.py`, `test_brief.py`, `test_brief_bytes.py`, `test_card_homes.py`, `test_help_topics.py`, `test_model_lists.py`, `test_playbook_config.py`.
2. `brief demo-driver` on a prepared batch prints the right first line, and its brief file holds the card, the floor, the planning folder and the language.
3. A test on the shipped cards: the offer names the message a stack batch sends when complete, and no card keeps the old `ready-to-merge` trigger for the demo.
4. The long gate (`just scenario`) is green at the PR's head, since the cards change, and its Windows run as `AGENTS.md` asks.
5. Quiz cases under `evals/quiz/`: a complete stack gets the offer; a stack with a CR to come gets none; a remote owner gets no demo; the agent waits for the owner's click; a capture showing the username is made again (floor rule 8).
6. One real demo on the owner's machine, of a finished stack with a visible change. The PR says which host ran it, what was shown and the owner's remarks. The release route is tried at the next release, and the PR names it as a known gap until then.

| Host | Start and live guidance | To prove in this CR |
| --- | --- | --- |
| T3 Code | by its host row (Q3) | yes, if it is the host of the real demo |
| Claude Code | by its host row (Q3) | row marked untested unless tried |
| Copilot | by its host row (Q3) | row marked untested unless tried |

## Questions for the Chief of Staff

Each gives a recommendation, which is not a decision.

- **Q1. When exactly is the stack's demo offered?** The answer says "when the batch pauses" and "before the merge", but chantier pauses a batch only after its last merge. Recommended: when the whole stack is ready to merge with no CR to come, in the same report as the merge ask.
- **Q2. How does the Release driver start the demo?** Its card forbids it to start agents. Recommended: it asks its steering session, which has the Demo driver started, so that rule stays. The alternative gives it that right for this one role. In both cases: can the owner decline the demo and release anyway? Recommended: yes.
- **Q3. Where does the owner talk with the Demo driver?** Today the user talks about a batch only with the Chief of Staff, and a subagent cannot hold a live conversation. Recommended: a session of its own where the host can start one, and elsewhere the Chief of Staff guides from what the Demo driver prepared. The alternative is that the Chief of Staff relays everywhere.
- **Q4. Where is "already demonstrated" kept, and what counts?** Recommended: a short file in the planning folder, outside `4-batch/` because `close` deletes that folder's files, listing the CRs shown, the date and the head. A part the owner skipped or declined stays "not demonstrated". If no earlier release exists, the bounds start at the project's first commit.
- **Q5. Does the Demo driver replace `demo-explorer`?** The answers call it new and say the old one never runs, not that it goes. Recommended: replace it, so that two roles do not share one job.
- **Q6. Which models?** No answer names any. Recommended: the CR driver's lists and medium effort where the host applies it, since the role judges and converses; `demo-explorer`'s lists are the cheaper choice.
- **Q7. Does a parallel batch get a demo of its own?** The answers name only a finished stack and a release. Recommended: no; its CRs are shown before the release.
