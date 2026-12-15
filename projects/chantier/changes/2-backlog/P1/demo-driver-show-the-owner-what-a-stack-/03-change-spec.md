# Demo driver: show the owner what a stack or a batch delivers

Short name: `demo-driver`. Priority: P1. Destination: running batch batch-36.
Written from `01-intent.md` and `02-answers.md` (answers 1 to 14). The code was read at `main` `4933875a` (v0.18.0).
A part marked **(open: Qn)** depends on a question at the end and is not decided here. The open questions are numbered from Q15, after the answers already recorded.

## Goal

The project owner sees and tries what was delivered, as a whole, before merging a finished stack and near the end of a batch, so before a release. Today reviews and PR screenshots show pieces and rarely the whole view.

One role prepares it, the **Demo driver**: it studies what was delivered, prepares an environment on the right commit and writes the visit. The **Chief of Staff** then guides the owner through it: it says what is there now and what a click will do, and the owner clicks. This is a guided visit, not a test. The owner experiences the behaviour agreed in the grill, and can spot implications or design choices they had missed.

## Decisions

| # | Decision | Source |
| --- | --- | --- |
| D1 | A Demo driver role. It demonstrates what was delivered by one finished stack or since the last release, ideally once before each release, as a supervised review for the owner. | A1 |
| D2 | It finds the bounds: from which version, and what to show. | A2 |
| D3 | The demo goes through the software, mainly the UI: the before, written or as captures; the page opened at the right place; what is there now and what clicking does. | A2 |
| D4 | The owner experiences the behaviour agreed in the grill and spots implications or design choices they missed. | A2 |
| D5 | It also shows the big choices and the architecture changes (performance, simplification), pointing to the docs or other resources. | A2 |
| D6 | Not remote: the project must run locally (a UI or an integrated browser). | A4 |
| D7 | The user clicks and the agent guides. | A6 |
| D8 | A stack's demo is offered when the whole stack is ready to merge and no CR is to come, in the same report as the merge ask. Never for one PR of a stack. The trigger that waits for `ready-to-merge`, and never fires for a stack's `stack-ready-to-merge`, is corrected. | A3 (a), A8 |
| D9 | The Release driver does not start a demo. Near the end of a batch, the Chief of Staff or the Foreman sees the end coming, and the owner is offered a demo of everything delivered. | A9, replacing A3 (b) |
| D10 | A demo runs in a test or evaluation environment, as if the top commit were merged, or by another way to try the top commit of the stack. | A9 |
| D11 | The owner always talks with the Chief of Staff: the Demo driver prepares, the Chief of Staff guides. | A10 |
| D12 | "Already demonstrated" is recorded in the CR at the top of the stack and read back at the close. A long batch may hold several demos, hours apart. | A11 |
| D13 | The Demo driver replaces `demo-explorer`, which leaves the role lists and the agent files. | A12 |
| D14 | Models: the CR driver's lists, medium effort. | A13 |
| D15 | A parallel batch has no demo of its own for its CRs as they turn ready: they are shown before the release, by the end-of-batch demo. | A14 |

## What exists today

- `demo-explorer` is a worker started by the Chief of Staff (`skills/chantier/roles.yaml`, card `references/demo-explorer.md`). It writes `demo/demo.md` in `4-batch/`, then ends, and the Chief of Staff guides from that file (`references/topics/demo.md`). The split D11 asks for is therefore already there; what is missing is a trigger that fires, an environment and a record.
- The offer is keyed to the Foreman's `ready-to-merge` (`references/topics/demo.md`, `references/status-layout.md`), while a stack reports `stack-ready-to-merge` (`references/topics/merge-stack-ready.md`), with `to come:` while a CR is missing.
- `references/topics/demo.md` says a parallel batch gets no demo, and `references/topics/direct-mode-accept.md` forbids the demo while the batch runs. Both contradict D8 or D9.
- `4-batch/demo/` is deleted by `close` (`batch_files` in `commands/close_archive.py`) and a second demo overwrites the first. Nothing records what was demonstrated.
- A subagent ends its turn with nothing running in the background (host row `end-turn-background`), so the Demo driver cannot leave the software running for the owner.
- `brief demo-explorer` gives neither the planning folder nor the user's language, although the card counts on them.

## What changes

Paths starting with `references/` are under `skills/chantier/`.

### 1. The role

- `skills/chantier/roles.yaml`: `demo-driver` takes the place of `demo-explorer`, started by the Chief of Staff only. Despite its name it holds no lease, runs no round, starts no agent and writes no code. Its kind, unit and tools stay those of `demo-explorer` unless the brief's facts need otherwise; that is left to the implementation.
- `agents/demo-driver.md` and `com.github.copilot/agents/chantier-demo-driver.agent.md`, hand-written, identical bodies. Its first line: `chantier demo-driver for the Chief of Staff of batch <batch>, in the project <root>.`
- `config/chantier.defaults.yml`: on each host, the model list of `cr-driver`, with `effort: medium` where `cr-driver` has it there (Claude Code and T3 Code; the Copilot entry of `cr-driver` sets no effort).
- `commands/brief.py`: the brief gives what the card relies on: the repository, the batch, the planning folder and, when known, the user's language.
- No new CLI command, and no rule of the CLI's own about this role: the roles stay data.

### 2. The card, `references/demo-driver.md`

It replaces `demo-explorer.md` and stays short. The Demo driver:

1. **Finds the bounds.** For a stack: the whole stack, base to top, its PRs already merged included. At the end of a batch: everything delivered and not yet demonstrated, read from the records of section 4 **(how far back: open: Q21)**. It writes the bounds at the head of the visit.
2. **Chooses what to show.** It reads the PRs, then the CRs' intents, answers and specifications, then the code where needed. It orders what the owner can see or must know as one visit of the product, not PR by PR.
3. **Prepares the environment** (section 3) and tries each step of the visit in it once, so that the owner does not meet a broken step.
4. **Writes the visit**, in the user's language, in the top CR's folder, `work/demo/demo.md`. This path survives the close and does not overwrite an earlier demo. It holds:
   - the bounds and the commit;
   - how to start and stop the environment: the exact commands, the address, the test data;
   - the steps. For each: the before (text or capture), the place to open, what is there now, what the click does, and the behaviour agreed in the grill to compare with;
   - the big choices: architecture, performance, simplification, what was chosen and why, with a link to the docs or another useful resource;
   - what is not shown, and why.
5. **Ends** with nothing running, its worktree left in place for the guide, and replies with the path of `demo.md` and its open questions, at most ten lines.

It never fixes, commits, pushes, comments or opens a PR, never works in a CR's worktree or the owner's checkout, and never claims a step it did not try. No image shows the username or the home folder (floor rule 8, `help pr-images`).

### 3. The environment

"As if it were merged", without merging anything:

- **The commit.** For a stack, the head of its top PR: each PR is based on the one below, so that commit holds the whole stack. At the end of a batch whose CRs are merged, the head of the default branch. What to do when the default branch has moved under the stack is **open: Q16**.
- **The place.** A detached worktree on that commit, in the repository's worktrees folder, as the QA driver does (`references/topics/qa-results.md`). No branch is created, moved or pushed, and the owner's checkout is not touched.
- **The software.** Built and run from that worktree, beside the owner's own running copy and without touching it: its own port, its own data folder. The project says how **(open: Q15)**; the data is **open: Q17**; what it may install or reach is **open: Q18**.
- **Who runs it.** The Demo driver starts it only to try the steps, then stops it. The Chief of Staff starts it again for the owner, and at the end of the demo stops it by the process it started itself (never by name or pattern) and removes the worktree and the test data. The owner's yes to the demo covers this removal, and the offer says so.
- **In chantier itself**, the case this CR must prove: the board and the CLI of the worktree run on a throwaway planning surface made from `docs/demo/`, on a free port. The owner's surface, its board and its writer are never used.

### 4. The Chief of Staff

`references/topics/demo.md` is rewritten for the moments below. Its first paragraph, general rules on the Chief of Staff's subagents, is kept.

- **Offer, stack.** On a `stack-ready-to-merge` with nothing `to come`, the report that carries the merge ask ends, in **For you**, with the offer of a demo of this whole stack before the merge. A partial stack, a lone PR or one PR of a stack gets no offer. A release CR left on top is **open: Q20**.
- **Offer, end of batch.** When every CR of the batch but its releases has ended, and some of them were not demonstrated, the Chief of Staff offers a demo of everything delivered and not yet shown. The offer comes before the user's word on the release's merge or procedure when the batch holds a release, and otherwise with the Completion report, before the close offer. This covers the parallel batch (D15). Nothing left to show: no offer, so a batch made of one demonstrated stack is offered one demo, not two.
- **Who notices.** In Foreman mode the Foreman's existing messages carry the moment (the complete `stack-ready-to-merge`, then the end of the CRs and `final`); the Foreman does not address the owner, and no new message is added. In direct mode the Chief of Staff sees it itself.
- **The answer.** Nothing starts without the user's yes. A no, or silence, changes nothing: the merge ask and the release stand as they are. A demo is never an approval.
- **Guide.** On a yes: `$CHANTIER brief demo-driver`, then the start its block prints. When the Demo driver has ended, the Chief of Staff reads `demo.md`, starts the environment, gives the bounds and goes one step at a time: the before, the page opened at the right place, what is there now and what clicking does. The owner clicks, and the Chief of Staff waits for their word before the next step. It never clicks in the owner's place.
- **Remarks.** Noted word for word. As today, the owner chooses what becomes of each one: a note on the CR, a round of fixes, or an inbox item.
- **Record.** `$CHANTIER note <top cr> "demo: <date>, <sha7>: shown <crs>; not shown <crs and why>"`: an existing command, whose line stays in the CR's record and its archived `STATUS.md`. Not `order note`, which on a ready CR means taking it back. For CRs that are not in a stack, the note goes on the last CR delivered among those shown. What counts as demonstrated is **open: Q22**.
- **Read back at the close.** `references/topics/batch-close.md`: before the close offer, read these notes and name in one line the CRs delivered and never demonstrated.

Files that name the old trigger or role follow: `references/status-layout.md`, the `demo` trigger in `references/topics.json`, `references/topics/direct-mode-accept.md` (the demo is allowed at the two moments above while the batch runs), `references/topics/merge-stack-ready.md`, `references/topics/batch-pause.md`, `references/topics/release-chief-approve.md`, `references/topics/config.md`, `references/topics/pr-extras.md`, and `references/routing.md` and `references/chief-of-staff.md` only where they name it.

### 5. The Release driver

Nothing changes: its card, its tools and its approvals stay as they are, and it starts no agent (D9).

### 6. `demo-explorer` goes

Removed or renamed at the head: its card, both agent files, its `roles.yaml` entry, its defaults on three hosts, its `topics.json` entries; the mentions in `references/concepts.md`, the host rows of `claude-code.json` and `t3code.json`, `CONTRIBUTING.md`, `.agents/guidelines/screenshots.guidelines.md`, `docs/agents-and-models.md`, `docs/how-chantier-works.svg` and `docs/how-chantier-works-texts.md`, `evals/copilot/RUNBOOK.md`; the eval kit lists (`evals/kit/audit.py`, `copilot_models.py`, `dry_run.py`) and the quiz case `evals/quiz/demo-explorer/`, whose floor rule 8 case moves to `demo-driver`. Records of the past stay as they are (`docs/release-notes/`, `docs/proofs/`, `evals/results/`).

A user's own `chantier.yaml` that sets models for `demo-explorer` must not break the project. The PR says what the CLI does with that key, tries it, and the release notes name the rename.

`AGENTS.md` is not changed, unless Q15 adds a line to its `chantier` section.

## Out of scope

- A remote demo, or one of a project that cannot run locally (D6).
- A demo of one PR of a stack (D8), or of a parallel batch's CRs one by one (D15).
- A demo started by the Release driver (D9), or a session where the owner talks with the Demo driver (D11).
- Testing: the QA driver and the Verifier keep that work.
- A recorded video or an unattended demo (D7).
- Fixing what the owner finds, or deciding the merge or the release.
- A new CLI command, a new message between agents, a board page or a forge write.
- A shared or hosted evaluation environment: it runs on the owner's machine.

## Evidence

Each check reads the shipped files at the head under test, never a copy.

1. `just check` is green on the PR's CI, with these tests updated: `test_roles_data.py`, `test_plugin_files.py`, `test_brief.py`, `test_brief_bytes.py`, `test_card_homes.py`, `test_help_topics.py`, `test_model_lists.py`, `test_playbook_config.py`.
2. `brief demo-driver` on a prepared batch prints the right first line and the CR driver's models, and its brief file holds the card, the floor, the batch and the planning folder.
3. A test on the shipped files: the demo's trigger names `stack-ready-to-merge`; no live file names `demo-explorer`.
4. A `note` starting with `demo:` on a ready CR leaves it ready, and the line is still in its archived `STATUS.md` after `close --yes`.
5. Quiz cases under `evals/quiz/`: a complete stack gets the offer with the merge ask; a stack with a CR to come gets none; a parallel batch gets it at its end, before the release; the Release driver starts none; a remote owner gets no demo; the guide waits for the owner's click; a capture showing the username is made again.
6. The long gate (`just scenario`) is green at the PR's head, since the cards change, and its Windows run as `AGENTS.md` asks.
7. One real demo on the owner's machine, of a finished stack with a visible change, in an environment on its top commit. The PR says the host, the commit, what was shown and the owner's remarks, and that the owner's checkout, board and planning surface did not change. The end-of-batch demo is tried at the next batch's end; the PR names it as a known gap until then.

| Host | How it runs | Proof in this CR |
| --- | --- | --- |
| T3 Code | the Demo driver by the host's way for a worker; the Chief of Staff starts the environment in the background | the real demo, if it is run there |
| Claude Code | the same, with its native subagent | untested, and said so, unless tried |
| Copilot | the same, with its custom agent | untested, and said so, unless tried |

## Questions for the Chief of Staff

Q15 to Q19 are what is needed to build the environment of D10. Each gives a recommendation, which is not a decision.

- **Q15. Who says how to start a demo environment for a project?** Recommended: one line in the `chantier` section of the project's `AGENTS.md`, `- demo: <how to run it, or the file that says it>`, beside `planning` and `release`. When it is missing, the Demo driver uses what the project's docs say, and the Chief of Staff asks the owner about the gap and offers to write the line. The alternative is no line at all: the docs are searched each time.
- **Q16. If the default branch has moved since the stack was last rebased, what does the owner try?** Recommended: the stack's top commit, once the stack has been restacked on the current default branch, so that it is exactly what the merge will give. The alternative is the top commit as it stands, faster, with a line naming what is missing. A throwaway merge would show a commit nobody reviewed.
- **Q17. Which data does the owner see?** Recommended: made-up data prepared for the demo, never the owner's real data. The alternative is a copy of the real data when the owner asks for it: more telling, but slower to prepare and more private.
- **Q18. What may the environment use without asking?** Recommended: what the project's own instructions name, on this machine only. An install on the machine, a secret, a paid service or a shared server is asked first.
- **Q19. What if there is no screen to click, or the environment does not start?** The answers speak of a UI or an integrated browser, and many of chantier's own changes are commands or agent behaviour. Recommended: a command the owner types in a terminal counts as a step; what cannot be tried is explained with captures and links and said to be "not tried"; an environment that does not start is said at once, and the merge ask does not wait for it. The alternative is no demo without a screen.
- **Q20. Does a release CR on top of the stack hold the offer back?** It is prepared only once the CRs under it are ready, so it counts as "to come" at that moment. Recommended: no, the offer comes when it is the only CR left, and the demo covers the CRs under it, recorded on the highest of them. Otherwise the demo comes after the release is prepared, when a remark costs a redone release.
- **Q21. How far back does the end-of-batch demo go?** "Everything delivered" may mean this batch, or everything since the last release, earlier closed batches included. Recommended: since the last release, less what the notes say was shown; with no earlier release, this batch only.
- **Q22. What counts as demonstrated?** Recommended: only the CRs the owner was really shown. Those skipped, or of a declined demo, stay "not demonstrated"; they are offered once more at the end of the batch, then only named at the close, never asked again.
