# Finish a CR that opens no PR, and archive it with its justification

## Goal

Some CRs open no pull request by nature: an analysis CR, or a QA CR whose output is a set of
findings. Today chantier cannot finish one. `handback <cr> ready` refuses without a link
(`handback <cr> ready <pr link, release link or tag>`, then `<cr>: ready means a PR recorded`),
and no order moves a CR to done without a merge. The only way out is `order drop`, which shows
the CR as dropped (cancelled).

The user's words (2026-12-08): « il faut rajouter une capacité de pouvoir faire des CR sans PR.
Par exemple une CR d’analyse ou une CR de QA, sa sortie c’est un ensemble de findings trouvé.
Donc oui il faut cette possibilité de passer une CR depuis l’étude (grille) en archive avec
justification et explication ».

After this CR:

- **(a)** in a batch, an analysis or QA CR ends **done** with its findings instead of a PR link,
  then is archived;
- **(b)** a CR whose grill is enough to answer goes straight to the archive with a justification,
  with no batch;
- **(c)** the findings of an analysis or QA CR become items of the inbox.

"Done" is a result of its own, with its own word: never shown as merged, never as cancelled or
dropped.

## Decisions from the grill

- **no-pr-Q1:** all three cases (a), (b) and (c) are covered.
- **CR-580:** it waits in batch-34, on hold (blocked, not dropped, not cancelled), and is ended
  with this capability once this CR is merged.
- **no-pr-Q2:** this CR goes to the running batch, batch-34.
- Spec critic: yes (it changes the CR lifecycle and what the CLI refuses).

Points the grill did not settle are Q1 to Q3 at the end. The text marked "(Q<n>)" shows the
recommended answer and changes with the user's.

## What changes

Paths are under `skills/chantier/`; `cli/` stands for `scripts/cli/src/chantier/`.

### A. In a batch: the ready hand-back with no PR

- `handback <cr> ready <verdict file> --no-pr --lease <n>` (`cli/declare/driver.py`,
  `cli/commands/driver.py`, `cli/commands/driver_checks.py`) (Q1). In place of a link it names
  the CR's verify note, `work/verify.md`.
- It is refused, one line per cause, changing nothing, when:
  - no verdict `VERIFIED` stands at the worktree's head, or the named file is not the CR's
    verify note naming that head (the check `verdict` makes today, `cli/commands/delivery.py`);
  - a PR is recorded on the CR;
  - the worktree has uncommitted changes or untracked files;
  - the CR's branch holds a commit of its own: its head is contained neither in the remote
    default branch nor in the recorded head of another CR of the batch. A CR with code to ship
    ships a PR; nothing here may lead to discarding work;
  - the CR is a release or a fix CR.
- It needs no `ship`, no long gate, no CI and no `--no-gate`: nothing of the project changed.
  The head, clean-tree and verdict checks stay. A `blocked` CR with its Driver still recorded is
  accepted, as for any ready hand-back.
- The CR is then `ready`, recorded as having no PR. Everywhere a ready CR is worded (the
  hand-back line, `status`, STATUS files, the `handed back:` line, `next`, `judge`, `asks`) it
  reads **findings ready**, never "ready to merge", "PR in draft" or "ready locally"
  (`cli/stack_words.py`, `cli/status/`, `cli/rails_release.py` readiness keys). `judge` words the
  ask to the user: the findings, where they are in the CR's folder, and the order that accepts
  them.
- It takes no place in a stack or a series (`cli/stacks.py`, `in_order`): no CR starts on its
  branch, restacks on it or waits for it to leave draft, `forge-stack` and `take stack` do not
  list it, and a release's branch check asks it for no head (`check_release_branch`).
- A CR that depends on it is met as for any ready CR. A release waits for it as for any CR: in a
  parallel batch until it ends.
- The user not satisfied: the steering session takes it back (`take <cr> --note "…"`), or the
  user drops it, as today.

### B. In a batch: the order that ends it

- New order: `order accept <cr> --note "<the user's words>"` (`cli/declare/orders.py`,
  `cli/commands/orders.py`, `orders_apply.py`, a handler of its own). It is the user's word: no
  `--epoch` form, and `--note` is required.
- It takes only a CR handed back ready with no PR. Refused otherwise, naming the state; for a CR
  with a PR it points to `order merged`. `order merged` on a CR handed back with no PR refuses
  and points to `order accept`.
- Effect: the CR ends **done** (a new ended status beside merged, cancelled and abandoned,
  `cli/core/ended.py`); its folder goes to `4-batch/3-done/` with all its work and findings, its
  links removed as at a merge; `delivery.md` is written (in a surface and in-project) with
  `- PR: none`, `- Result: done without a PR`, the time and the user's words.
- It prints the line to relay to the Foreman, like any order. When it ends the batch's last CR,
  the batch cleans and pauses as at a merge.
- At the end-of-batch cleanup (`cli/commands/tidy.py`), a done CR's worktree and branch are
  removed like a merged CR's, without `--force` (Q3). `close` lists what is left, as today.
- `close` moves it to `5-archives/<YYMMDD-HHMM>-<number>-<slug>/`, stamped with the time of the
  acceptance. The batch record keeps `result: "done"` with the user's words; `batch-NN.md`'s
  Completion table shows `done`, PR `-`, and the words under the table; the `last closed:` line
  counts done CRs apart (`cli/history.py`, `cli/commands/close_archive.py`).

### C. With no batch: from the grill to the archive

- New form: `triage <item> --done --note "<justification and explanation>"`, `--note @<file>`
  for a long text (`cli/declare/intake.py`, `cli/commands/intake.py`).
- It takes an item of `1-inbox`, `2-backlog/P1`…`P4` or `3-ready`, a QA folder included; it needs
  no specification. It runs only on the user's word.
- Refused: an empty note, a CR of a batch (`order accept` there), an item already claimed by a
  batch.
- Effect: the folder moves, whole, to `5-archives/<YYMMDD-HHMM>-<slug>/` (a former batch CR keeps
  its number in the name); `delivery.md` records `- PR: none`, `- Result: done without a PR`, the
  time and the justification; a running-batch mark is cleared. A former CR with a branch or a PR
  keeps both: the command names them and touches neither.
- No batch record is written or changed.

### D. Findings become inbox items

- No new command: each item is filed with `file`.
- After `order accept` (and after a `triage --done` whose folder holds findings), the Chief of
  Staff lists the CR's findings to the user and files in the inbox those the user keeps, one item
  per finding, each naming the CR and the archived file it comes from (Q2).
- A program or ranked list the CR delivered (CR-580's `experiments/04-program.md`) is findings in
  this sense.

### E. Every reader of a CR's end

Each place that reads "ended" or "merged" is checked and shows **done** as its own state:

- the rails and the end of a batch (`cli/core/ended.py`, `cli/rails.py`);
- dependencies: an archived or `3-done` CR that ended done satisfies a `depends.json` that names
  it (`archived_merged`, `cli/commands/opening.py`). The state is read from a published file
  (`delivery.md` or the batch record), not only from `STATUS.json`, which a surface may ignore in
  git: today an archive with no readable state reads as merged;
- STATUS pages, counts, icons, `status`, `cost` (`cli/status/`);
- the web board: dashboard, batch views, history (`cli/board/`, `cli/clients/web/`, after reading
  its `DESIGN.md` and keeping it true, French and English words alike);
- `live` (`cli/clients/tui/`) and the CR board pane (`hooks/register.tsx`);
- `validate`: the archives written by A to C raise no finding.

### F. Cards, topics and documents

- `references/cr-driver.md` and `topics/cr-handback.md`: a CR whose specification says it opens
  no PR ends with `handback ready <work/verify.md> --no-pr`, once a Verifier has recorded
  `VERIFIED` (Q1); it commits nothing and writes its findings in the CR's folder.
- `references/verifier.md` and `references/release-driver.md`: only what the above needs (a
  verdict with no pushed head; a release treats a done CR as ended, with nothing to ship).
- `references/spec-writer.md` or its topic: a specification of an analysis or QA CR says in words
  that it opens no PR.
- `references/concepts.md`: the status "done", the word "findings ready", the CR folder's two new
  ways to the archive.
- `topics/order-verbs.md` (`order accept`), the Chief of Staff's and Foreman's cards or their
  topics (the ask, the acceptance, filing the findings), `references/griller-skill.md` (the offer
  of `triage --done` when the grill has answered the request; a board Griller never runs it).
- The rare case goes in a topic wherever it can, so the cards read at every CR do not grow more
  than needed.
- `AGENTS.md`: the batch-end cleanup's named exception reads "merged or done CRs" (Q3); any other
  named behaviour this changes.
- `docs/`: the text of the lifecycle where it states how a CR ends.

### CR-580 once this is merged

CR-580 (`580-cr-dev-speed`, batch-34) stays blocked until then. Its worktree head
(`132e222bc9e60b9259810d08ecd1a79f31e6c87d`, contained in the default branch) has a recorded
`VERIFIED` verdict and a `work/verify.md`. The steering session then has it handed back with
`--no-pr` (its recorded Driver, or one that takes it back), and the user's word runs
`order accept CR-580`. Its program entries 1 to 4 are already ordered: they are not filed twice.
Ending CR-580 is a step of batch-34 after the merge, not part of this CR's PR.

## Out of scope

- `order qa` and the QA driver: unchanged. Its folder in the inbox can be archived with
  `triage --done` once triaged.
- A new button or drag on the web board to accept or archive; the board Griller's limits.
- A PR or a report committed to the code repository for a no-PR CR.
- Release CRs and fix CRs ending with no PR; `order abandon`; `order drop`.
- Changing CRs already dropped or archived (the first case, in `intake/request.md`, is not moved
  back).
- The docs diagrams (SVG), which another CR of batch-34 redraws.
- The History page's source: it lists batch records, so a CR archived by `triage --done` appears
  among the dashboard's archives only.

## Evidence

- Tests in `skills/chantier/scripts/cli/tests/` (few, parametrized, on a prepared state):
  - each refusal of `handback ready --no-pr`, of `order accept`, of `order merged` on a no-PR CR
    and of `triage --done`; a refusal changes nothing;
  - the accepted path: status done, folder in `3-done` then `5-archives` after `close`,
    `delivery.md`, the record's `result: "done"`, the Completion table;
  - a stack batch: a no-PR CR handed back is out of the chain, and the PR above it is not held in
    draft by it;
  - the cleanup removes a done CR's worktree and branch, and the hand-back refuses a branch with a
    commit of its own;
  - a dependency on a done CR is met, read with no `STATUS.json`;
  - a done CR is counted and shown neither as merged nor as dropped.
- A check that guards a card or topic reads that file at the head under test.
- `just check` (Linux, macOS, Windows) and `just eval-dry-run` at the pushed head.
- `just scenario (ubuntu-latest)` green at the PR's head; the local `scenario` gate as the
  project's rules ask it of a stack (the top of the stack, or of its part).
- `just mod` (the pane under `hooks/` changes), and, per the project's rules, one screenshot of
  the pane from a real Claude Code session at the PR's head, else the Known gaps line.
- Web board: the done state seen on the real board, in both languages.
- Host matrix: none. The commands do not depend on the host.
- Planning mode: the archive and `delivery.md` checked in-project and in an external surface.

## Questions for the Chief of Staff

**Q1. How does chantier know that a CR is allowed to open no PR?**
- **A (recommended).** The specification says it in words; the Driver hands back with `--no-pr`.
  The CLI refuses a branch with commits of its own, and the user's `order accept` is the check.
  Any grilled CR can end this way, CR-580 included, with nothing more to declare.
- B. The CR is declared "no PR" at the grill, in a form the CLI reads; the CLI refuses `--no-pr`
  for any other CR. Safer against a Driver that skips a PR; one more step at the grill, and a way
  to declare CR-580 after the fact.

**Q2. How do the findings become inbox items?**
- **A (recommended).** The Chief of Staff lists them and files the ones the user keeps.
- B. Every finding is filed in the inbox at the acceptance, and the user triages them there.
- C. The CR's Driver files them itself before its hand-back.

**Q3. What happens to a done CR's worktree and branch (they hold no commit of their own)?**
- **A (recommended).** Removed with the merged CRs' at the batch's end, without `--force`. This
  widens the cleanup the project's rules name.
- B. Kept; `close` names them and the user decides.
