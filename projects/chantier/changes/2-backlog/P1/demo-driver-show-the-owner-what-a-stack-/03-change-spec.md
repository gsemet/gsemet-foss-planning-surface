# Demo driver: show the owner what a stack or a batch delivers

Short name: `demo-driver`. Priority: P1. Destination: running batch batch-36.
Written from `01-intent.md` and `02-answers.md` (Q1 to Q27). The code was read at `main` `d0979f60`.

## Goal

The project owner sees and tries what was delivered, as a whole, before merging a finished stack and near the end of a batch, so before a release. Today reviews and PR screenshots show pieces and rarely the whole view.

One role prepares it, the **Demo driver**: it studies what was delivered, prepares an environment on the right commit and writes the visit. The **Chief of Staff** then guides the owner through it: it says what is there now and what a click will do, and the owner clicks. This is a guided visit, not a test. The owner experiences the behaviour agreed in the grill, and can spot implications or design choices they had missed.

## Decisions

| # | Decision | Source |
| --- | --- | --- |
| D1 | A Demo driver role. It demonstrates what was delivered by one finished stack or since the last release, ideally once before each release, as a supervised review for the owner. | Q1 |
| D2 | It finds the bounds: from which version, and what to show. | Q2 |
| D3 | The demo goes through the software, mainly the UI: the before, written or as captures; the page opened at the right place; what is there now and what clicking does. | Q2 |
| D4 | The owner experiences the behaviour agreed in the grill and spots implications or design choices they missed. | Q2 |
| D5 | It also shows the big choices and the architecture changes (performance, simplification), pointing to the docs or other resources. | Q2 |
| D6 | Not remote: the project must run locally (a UI or an integrated browser). | Q4 |
| D7 | The user clicks and the agent guides. | Q6 |
| D8 | A stack's demo is offered when the whole stack is ready to merge and no CR is to come, in the same report as the merge ask. Never offered for one PR of a stack. The trigger that waits for `ready-to-merge`, and never fires for a stack's `stack-ready-to-merge`, is corrected. | Q3 (a), Q8 |
| D9 | The Release driver does not start a demo. Near the end of a batch, the Chief of Staff or the Foreman sees the end coming, and the owner is offered a demo of everything delivered. | Q9, replacing Q3 (b) |
| D10 | A demo runs in a test or evaluation environment, as if the top commit were merged, or by another way to try the top commit of the stack. | Q9 |
| D11 | The owner always talks with the Chief of Staff: the Demo driver prepares, the Chief of Staff guides. | Q10 |
| D12 | "Already demonstrated" is recorded in the CR at the top of the stack and read back at the close. A long batch may hold several demos, hours apart. | Q11 |
| D13 | The Demo driver replaces `demo-explorer`, which leaves the role lists and the agent files. | Q12 |
| D14 | Models: the CR driver's lists, medium effort. | Q13 |
| D15 | A parallel batch has no demo of its own for its CRs as they turn ready: they are shown before the release, by the end-of-batch demo. | Q14 |
| D16 | A line `demo:` in the `chantier` section of the project's `AGENTS.md` says how to start its demo environment. When it is missing: the project's docs, with the gap asked about and the line offered. | Q15 |
| D17 | When the default branch has moved, the stack is restacked first, then its top commit is shown. | Q16 |
| D18 | The data is made up, never a copy of the owner's real data. | Q17 |
| D19 | Without asking, the environment uses only what the project's instructions name, on this machine. An install, a secret, a paid service or a shared server is asked first. | Q18 |
| D20 | A command the owner types counts as a step. Anything else that cannot be tried, or an environment that does not start, is explained and marked "not tried". The merge ask does not wait. | Q19 |
| D21 | A release CR still to come on top does not hold the offer back. The demo covers the CRs under it. | Q20 |
| D22 | The end-of-batch demo covers everything since the last release, minus what was already shown. | Q21 |
| D23 | Only the CRs the owner was really shown count as demonstrated. Skipped or declined ones are offered once more at the batch's end, then only named at the close. | Q22 |
| D24 | `demo-explorer` models already in a `chantier.yaml` are ignored, with a warning that names `demo-driver`. | Q23 |
| D25 | The first real demo is after this CR merges. | Q24 |
| D26 | The restack of D17 is done only after the owner accepts the demo, never before it is offered. | Q25 |
| D27 | In a factory batch, which has no natural end, the end-of-batch demo is offered when the owner says the batch is to close, and at the Chief of Staff's end-of-batch summary. Never on a timer. | Q26 |
| D28 | The owner may ask for a demo at any time, outside the two offers. The Chief of Staff starts it. | Q27 |

D26 and D27 are the Chief of Staff's recommendations, taken on the user's "finalise les specs" (2026-12-16); the user may flip them.

## What exists today

- `demo-explorer` is a worker started by the Chief of Staff (`skills/chantier/roles.yaml`, card `references/demo-explorer.md`). It writes `demo/demo.md` in `4-batch/`, then ends, and the Chief of Staff guides from that file (`references/topics/demo.md`). The split D11 asks for is already there; what is missing is a trigger that fires, an environment and a record.
- The offer is keyed to the Foreman's `ready-to-merge` (`references/topics/demo.md`, `references/status-layout.md`), while a stack reports `stack-ready-to-merge` (`references/topics/merge-stack-ready.md`), with `to come:` while a CR is missing.
- `references/topics/demo.md` says a parallel batch gets no demo, and `references/topics/direct-mode-accept.md` forbids the demo while the batch runs. Both contradict D8, D9 or D28.
- `4-batch/demo/` is deleted by `close` (`batch_files` in `commands/close_archive.py`), and a second demo overwrites the first. Nothing records what was demonstrated.
- `brief demo-explorer` gives only the CLI, the repository and the batch. It gives neither the output folder nor the language, although the card counts on them, and nothing says what to show.
- `SECTION_POINTERS` in `plugin_files.py` is `("planning", "release")`. Any other entry of the `chantier` section is taken for an extra review step, so a `demo:` line would be run as a review of every CR.
- A role the plugin does not know, in a `chantier.yaml`, is an error (`_roles` in `playbook/config.py`: `role "…" is not one of the plugin's roles`). Removing `demo-explorer` alone would break the configuration of a user who set its models.
- The role has neither `TaskStop` nor the host row `stop-own-background-task`, so it has no stated way to stop a server it starts.

## What changes

Paths starting with `references/` are under `skills/chantier/`; `commands/`, `playbook/` and `plugin_files.py` are under `skills/chantier/scripts/cli/src/chantier/`; test files are under `skills/chantier/scripts/cli/tests/`.

### 1. The role

- `skills/chantier/roles.yaml`: `demo-driver` takes the place of `demo-explorer`, started by the Chief of Staff only. Despite its name it is a `worker`: it holds no lease, runs no round, starts no agent and writes no code.
- **Tools and rows.** Those of `demo-explorer`, plus `TaskStop` on Claude Code, and `rows: [end-turn-background, stop-own-background-task]`, as the Verifier has. Copilot keeps `[execute, read, edit, search]`, as its Verifier does. `demo-driver` joins the `roles` of the row `stop-own-background-task` in `references/hosts/claude-code.json`, `copilot.json` and `t3code.json`.
- `agents/demo-driver.md` and `com.github.copilot/agents/chantier-demo-driver.agent.md`, hand-written, identical bodies. The first line is `chantier demo-driver for the Chief of Staff, in the project <root>.`, like the Spec critic's: a demo asked for while no batch is open (D28) has no batch to name. The batch, when there is one, is in the brief's facts.
- `config/chantier.defaults.yml`: on each host, the model list of `cr-driver`, with `effort: medium` where `cr-driver` has it (Claude Code and T3 Code; the Copilot entry of `cr-driver` sets no effort).

### 2. The brief

`brief demo-driver` gives, in its facts, everything the card relies on, since its output is passed unchanged:

- **the kind**: `stack`, `batch` (the end-of-batch demo) or `asked` (D28);
- **the CRs** to show, as the Chief of Staff reads them from the record and the demo records (section 5);
- **the commit** to show, as a full SHA;
- **the output folder**: `work/demo/` in the folder of the CR that carries the record (section 5);
- the repository, the batch if any, the planning folder and, when known, the owner's language.

The first four are options of `brief` that only this role takes, as `--points` is the retro critic's. `brief` refuses with one line when one of them is missing, when a CR is not found, or when they are given for another role. The options' spelling is the implementation's. What a role takes is declared in `roles.yaml`, so that the CLI still knows no role by name. `brief` still records nothing. No new command is added.

### 3. The card, `references/demo-driver.md`

It replaces `demo-explorer.md` and stays short. The Demo driver:

1. **Finds the bounds.** It starts from the brief's kind, CRs and commit, checks them against the PRs and the commit, and writes at the head of the visit from which version it starts and what it covers. A CR that does not match is named in its reply, not dropped in silence.
2. **Chooses what to show.** It reads the PRs, then the CRs' intents, answers and specifications, then the code where needed. It orders what the owner can see or must know as one visit of the product, not PR by PR.
3. **Prepares the environment** (section 4) and tries each step of the visit in it once, so that the owner does not meet a broken step.
4. **Writes the visit**, in the owner's language, in the output folder, in **one dated file per demo**: `<YYYYMMDD-HHMM>-demo.md`, its captures beside it under the same date. It never overwrites an earlier one, and the file survives the close. It holds:
   - the kind, the bounds, the CRs and the commit;
   - how to start and stop the environment: the exact commands, the address, the test data;
   - the steps. For each: the before (text or capture), the place to open or the command to type, what is there now, what the click does, and the behaviour agreed in the grill to compare with;
   - the big choices: architecture, performance, simplification, what was chosen and why, with a link to the docs or another useful resource;
   - what is marked "not tried", and why, with captures or links instead (D20).
5. **Ends** with nothing running: it stops what it started (`$CHANTIER host stop-own-background-task`) and confirms each port is silent, because a stop that answers "success" has left servers alive before (eval run 8). Its worktree and the made-up data stay in place for the guide. It replies with the path of the file, the path of the worktree and its open questions, at most ten lines.

**No private data in the file.** The planning surface is published, so the demo file and its captures hold no key, token, secret, username or home path. The commands write `<worktree>` and `<data>`; the real paths are in the reply only. A link that carries a key, such as Chantier Web's, is written without it, with the command that prints it.

It never fixes, commits, pushes, comments or opens a PR, never works in a CR's worktree or the owner's checkout, and never claims a step it did not try. No image shows the username or the home folder (floor rule 8, `help pr-images`).

### 4. The environment

"As if it were merged", without merging anything:

- **The commit.** For a stack, the head of its top PR under any release PR: each PR is based on the one below, so that commit holds the whole stack. At the end of a batch, the head of the default branch, which holds what is merged; a CR delivered but not merged is shown from its own stack's top, or named as not shown. For a demo the owner asked for, the commit that holds what they named.
- **The default branch moved under the stack (D17, D26).** The offer says nothing is restacked yet. On the owner's yes, when the stack is not on the current default branch, the Chief of Staff has it restacked by the existing way: an order to the Foreman, which takes the stack driver (`take stack --note "restack: …"`); in direct mode it takes it itself. The brief is written after the restack, with the new top commit. A restack that fails is said at once; the demo does not start on the old commit. The merge ask stands all along.
- **The place.** A detached worktree on that commit, in the repository's worktrees folder, as the QA driver does (`references/topics/qa-results.md`). No branch is created, moved or pushed, and the owner's checkout is not touched.
- **How to run it.** The `demo:` line of the `chantier` section in the project's `AGENTS.md`: `- demo: <how to run it, or the file that says it>`. When it is missing, the Demo driver uses the project's docs and says so in its reply; the Chief of Staff asks the owner about the gap and offers the line. The line is written only on the owner's yes.
- **What it may use.** Only what those instructions name, on this machine. An install, a secret, a paid service or a shared server is a question in the Demo driver's reply, which the Chief of Staff asks; nothing of it is used before the yes.
- **The software and its data.** Built and run from that worktree, beside the owner's own running copy and without touching it: its own port, its own data folder, made-up data, outside the repository's tracked files. Never a copy of the owner's real data.
- **Who runs it.** The Demo driver starts it only to try the steps, then stops it. The Chief of Staff starts it again for the owner, as a host background task. At the end of the demo it stops that task by its id (never by name or pattern), checks that the port is silent, and removes the worktree and the test data. The owner's yes to the demo covers this removal, and the offer says so.
- **It does not start, or there is no screen.** A command the owner types in a terminal is a step. Anything else is explained from the file and marked "not tried". It is said at once, and the merge ask does not wait for it.

**In chantier itself.** The `chantier` section of its `AGENTS.md` gets the line `- demo: [docs/demo/README.md](docs/demo/README.md), "A live demo"`. `docs/demo/README.md` gets that section: from the detached worktree, with that worktree's own environment, copy `docs/demo/` to a throwaway folder made a git repository with a local bare origin, as `scripts/docs_screenshots.py` does; give the board its own configuration folder (`CHANTIER_CONFIG_HOME`) and a free port; the commands to start it, to print the link and to stop it. Its sentence "Nothing else reads it" is corrected. The owner's surface, its board, its planning sync and its keys are never used.

### 5. The Chief of Staff

`references/topics/demo.md` is rewritten for the moments below. Its first paragraph, the general rules on the Chief of Staff's subagents, is kept.

- **Offer, stack.** On a `stack-ready-to-merge` with nothing `to come` but release CRs, the report that carries the merge ask ends, in **For you**, with the offer of a demo of this whole stack before the merge. A release on top, to come or prepared, does not hold the offer back, and the demo covers the CRs under it (D21). A partial stack, a lone PR or one PR of a stack gets no offer. The same stack is not offered again when its ask comes back after a restack, unless a CR joined it.
- **Offer, end of batch.** When every CR of the batch but its releases has ended, and some CRs delivered since the last release were not demonstrated, the Chief of Staff offers a demo of them. The offer comes before the owner's word on the release's merge or procedure when the batch holds a release, and otherwise with the Completion report, before the close offer. This covers the parallel batch (D15). Its reach is everything since the last release, earlier closed batches included, minus what the records say was shown. With no earlier release, it is this batch. Nothing left to show: no offer, so a batch made of one demonstrated stack is offered one demo, not two.
- **Offer, factory batch (D27).** The same offer at two moments only: in the Completion report of a pause, the end-of-batch summary, and when the owner says the batch is to close, before the `retro` order. Never on a timer or at a wake. `references/topics/factory.md` (points 9 and 10) says so. A CR already offered at an end-of-batch summary and declined is not offered again at the close: it is named (D23).
- **Asked by the owner (D28).** At any time, with a batch running, paused or none, the Chief of Staff starts a demo of what the owner names. Their words are the yes; the Chief of Staff only says what will be restacked, if anything, and removed at the end. The "never one PR" rule limits the offers, not this.
- **Who notices.** In Foreman mode the Foreman's existing messages carry the moment (the complete `stack-ready-to-merge`, then the end of the CRs and `final`); the Foreman does not address the owner, and no new message is added. In direct mode the Chief of Staff sees it itself.
- **The answer.** Outside D28, nothing starts without the owner's yes. A no, or silence, changes nothing: the merge ask and the release stand as they are. A demo is never an approval.
- **Guide.** On a yes: the restack if needed, then `$CHANTIER brief demo-driver` with its four facts, then the start its block prints, its prompt passed unchanged. When the Demo driver has ended, the Chief of Staff reads the dated file, starts the environment, gives the bounds and goes one step at a time: the before, the page opened at the right place, what is there now and what clicking does. The owner clicks or types, and the Chief of Staff waits for their word before the next step. It never clicks in the owner's place.
- **Remarks.** Noted word for word. As today, the owner chooses what becomes of each one: a note on the CR, a round of fixes, or an inbox item.
- **Record.** `$CHANTIER note <top cr> "demo: <date>, <sha7>: shown <crs>; not shown <crs and why>"`: an existing command, whose line stays in the CR's record and its archived `STATUS.md`. Not `order note`, which on a ready CR means taking it back. A declined offer is recorded the same way: `demo: <date>, declined at <stack|end>: <crs>`. "Top" is the highest CR shown, under any release; for CRs that are not in a stack, the last one delivered among them. When that CR is already archived with a closed batch, `note` cannot reach it: the same line is then the last line of the dated file, in `work/demo/` of the CR's archive folder (a declined offer makes no file: it is only named at the close).
- **What counts (D23).** Only the CRs whose steps the owner was really shown. A CR that was only explained, every step "not tried", is not one of them: the line lists it under `not shown`, with `not tried` as the reason. A CR not shown, or of a declined demo, is offered once more at the batch's end, then only named at the close.
- **Read back at the close.** `references/topics/batch-close.md`: before the close offer, read these lines and name in one line the CRs delivered and never demonstrated. It asks nothing.

Files that name the old trigger or role follow: `references/status-layout.md`, the `demo` trigger in `references/topics.json`, `references/topics/direct-mode-accept.md` (a demo is allowed while the batch runs, at the stack's offer or when the owner asks), `merge-stack-ready.md`, `batch-pause.md`, `release-chief-approve.md`, `config.md` and `pr-extras.md` in `references/topics/`, and `references/routing.md`, `references/concepts.md` (the table of first lines, the list of roles that never escalate) and `references/chief-of-staff.md` where they name it.

### 6. The Release driver

Nothing changes: its card, its tools and its approvals stay as they are, and it starts no agent (D9).

### 7. The `demo:` pointer

- `plugin_files.py`: `SECTION_POINTERS` becomes `("planning", "release", "demo")`, and the docstring of `review_steps` follows. A `demo:` line is never a review step.
- `references/topics/config.md` and `docs/configuring-a-project.md` name the line beside `planning:` and `release:`.

### 8. `demo-explorer` goes

- **Removed or renamed**: its card, both agent files, its `roles.yaml` entry, its defaults on the three hosts, its `topics.json` entries; the mentions in the host rows of `claude-code.json` and `t3code.json`, `CONTRIBUTING.md`, `.agents/guidelines/screenshots.guidelines.md`, `docs/agents-and-models.md`, `docs/how-chantier-works.svg` and `docs/how-chantier-works-texts.md`, `evals/copilot/RUNBOOK.md`; the eval kit (`evals/kit/audit.py`, `copilot_models.py`, `dry_run.py`) and the quiz case `evals/quiz/demo-explorer/`, whose floor rule 8 case moves to `demo-driver`. Records of the past stay as they are (`docs/release-notes/`, `docs/proofs/`, `evals/results/`).
- **`docs/protective-rules.md`, rule C21**: it quotes `topics/demo.md` word for word. The rule stays `held`; its quotes and homes follow the new text (the fixture outside the tracked files and its removal, the subagent that never commits), and add `demo-driver.md`. `test_card_homes.py` follows: its homes and pins name the new card and sentences.
- **A user's `chantier.yaml` (D24)**: a `demo-explorer` entry under a host's `roles`, in any layer, is ignored and the project keeps working. Its values are not carried over to `demo-driver`. One warning names the file, the line and the remedy: `role "demo-explorer" is gone, ignored: set its models under "demo-driver"`. It is shown by `rules` and `models`, and on the board's Configuration page; `models set` and a save on the board accept a file that holds the entry and leave it as it is. The old name is data (declared with the role), not a special case in the code. Any other unknown role stays refused as today. The release notes name the rename.

`AGENTS.md` changes in two places only: the `demo:` line of its `chantier` section, and, in its paragraph on `brief`, the facts the Demo driver's brief takes.

## Out of scope

- A remote demo, or one of a project that cannot run locally (D6).
- An offer for one PR of a stack (D8), or for a parallel batch's CRs one by one (D15).
- A demo started by the Release driver (D9), or a session where the owner talks with the Demo driver (D11).
- An offer on a timer (D27).
- Testing: the QA driver and the Verifier keep that work.
- A recorded video or an unattended demo (D7).
- Fixing what the owner finds, or deciding the merge or the release.
- A new CLI command, a new message between agents, a new board page or a forge write.
- A shared or hosted evaluation environment: it runs on the owner's machine.
- Carrying a user's `demo-explorer` models over to `demo-driver` (D24).

## Evidence

Each check reads the shipped files at the head under test, never a copy.

1. `just check` is green on the PR's CI, with these tests updated: `test_roles_data.py`, `test_plugin_files.py`, `test_brief.py`, `test_brief_bytes.py`, `test_card_homes.py`, `test_help_topics.py`, `test_model_lists.py`, `test_playbook_config.py`.
2. `brief demo-driver` prints the right first line and the CR driver's models with and without an open batch. Its brief file holds the card, the floor, the kind, the CRs, the commit, the output folder and the planning folder. It refuses when one of the four facts is missing, and those facts for another role.
3. `demo-driver` has `TaskStop` in its Claude Code agent file and `stop-own-background-task` in its brief, on the three hosts.
4. A project whose `chantier` section holds `- demo: …` gets no review step of that name in a Driver's brief; another name still gives one.
5. A `chantier.yaml` that sets `demo-explorer` loads, with the one warning naming `demo-driver`, and `demo-driver` runs on its own list; `models set` still writes in that file; another unknown role is still refused.
6. A test on the shipped files: the demo's trigger names `stack-ready-to-merge`, and no live file names `demo-explorer` but the data that declares the old name and what tests it.
7. A `note` starting with `demo:` on a ready CR leaves it ready, and the line is still in its archived `STATUS.md` after `close --yes`.
8. Quiz cases under `evals/quiz/`: a complete stack gets the offer with the merge ask; a stack with only a release to come gets it too; a stack with another CR to come gets none; a moved default branch is restacked only after the yes; a parallel batch gets the offer at its end, before the release; a factory batch gets it at the summary and at the close word, never at a wake; the owner asks in the middle of a batch and gets a demo; the Release driver starts none; a remote owner gets no demo; the guide waits for the owner's click; a link with a key is not written in the file; a capture showing the username is made again.
9. The Verifier follows the "A live demo" section of `docs/demo/README.md` from a detached worktree: the board starts on a free port with the made-up data, it stops, its port is silent, and the owner's checkout, board, keys and planning surface did not change. This proves the recipe, not a demo.
10. The long gate (`just scenario`) is green at the PR's head, since the CLI and the cards change, and its Windows run as `AGENTS.md` asks.

**Known gap, said in the PR (D25):** no real demo with the owner is made before this CR merges, so the role is untested for real on every host. The first one is at the first offer, or the owner's first ask, after the merge. Its host, its commit, what was shown and the owner's remarks go in its record.

| Host | How it runs | Proof in this CR |
| --- | --- | --- |
| T3 Code | the Demo driver by the host's way for a worker; the Chief of Staff starts the environment in the background | untested, and said so |
| Claude Code | the same, with its native subagent | untested, and said so |
| Copilot | the same, with its custom agent | untested, and said so |

## Questions for the Chief of Staff

None.
