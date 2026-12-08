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

- **Cases (no-pr-Q1):** (a), (b) and (c) are all covered.
- **Destination (no-pr-Q2):** the running batch, batch-34.
- **Guide, do not constrain** (the user, 2026-12-08: "il faut guider l agent pas trop le
  contraindre"). It governs the warnings below: the CLI says what it sees and what to check, and
  the user decides.
- **How a CR may open no PR (no-pr-Q3):** the specification says so and the Driver passes
  `--no-pr`; the user's acceptance is the check.
- **A branch with commits of its own at that hand-back ("Prévenir aussi"):** no refusal. The CLI
  lists the commits, the user sees them before accepting, and the branch is kept.
- **A PR recorded on a batch CR ending with no PR, even closed ("Prévenir"):** no refusal. The
  CLI names the PR, the user sees it before "done"; chantier never closes it.
- **No `VERIFIED` verdict, `NOT VERIFIED` or cannot be verified ("Prévenir"):** no refusal. The
  verdict is shown clearly before the user's "done"; the user decides.
- **Stack, a CR above carrying these commits ("Prévenir"):** the warning names the CR above; only
  the CRs below are left out of the count of own commits.
- **Release CRs** (the user): a release CR may have no PR, for instance when a tag alone triggers
  the release and the CR only follows that it goes well. It can end with no PR; its irreversible
  actions still wait for the user as today.
- **Findings (no-pr-Q4):** the Chief of Staff lists them and files the ones the user keeps.
- **Cleanup (no-pr-Q5):** a done CR's worktree and branch are removed with the merged CRs' at the
  batch's end, without `--force`; with a commit of their own they are kept and named in a `kept:`
  line.
- **`triage --done` with a recorded PR, open or closed, or a branch with unmerged commits
  ("Prévenir et archiver", replacing the refusal of no-pr-Q6):** the CLI names the PR or the
  branch, says what to check, archives and keeps the trace. The branch is not deleted.
- **Diagrams (no-pr-Q7):** this CR updates the lifecycle and folder diagrams of the docs, on top
  of CR-583 (`diagrams-retro-loop`; `depends.json` names it).
- **CR-580 (no-pr-Q8, replacing the earlier "on hold, in the stack"):** the Foreman parked it on
  2026-12-08, waiting for the merge of this CR's PR; it is then taken back, on top of the stack,
  and ended with this capability.
- Spec critic: yes (it changes the CR lifecycle and what the CLI refuses).

## What changes

Paths are under `skills/chantier/` unless they start at the repository root; `cli/` stands for
`scripts/cli/src/chantier/`.

### A. In a batch: the ready hand-back with no PR

- `handback <cr> ready <note> --no-pr --lease <n>` (`cli/declare/driver.py`,
  `cli/commands/driver.py`, `cli/commands/driver_checks.py`). In place of a link the note names
  where the result is: the CR's verify note `work/verify.md` when it has one, else the findings
  file.
- It needs no `ship`, no long gate, no CI and no `--no-gate`: nothing is delivered to the code
  repository.
- It is refused, changing nothing, only when the worktree has uncommitted changes or untracked
  files (the line says: commit them, which is then only listed, or move the findings to the CR's
  folder). The refusals every hand-back has stay (an empty note, the lease, a held or parked CR,
  no Driver holding it). A `blocked` CR with its Driver still recorded is accepted, as for any
  ready hand-back.
- Everything else is a **warning**: the hand-back is recorded, and its output says what was seen
  and what to check, and to show it to the user before the acceptance.
  - **The verdict.** The last verdict at the worktree's head is read from the log. `VERIFIED` is
    said as such. Otherwise the warning says `NOT VERIFIED` at that head, or no verdict at that
    head (naming the head of an older `VERIFIED` when there is one). `verdict` already records at
    the worktree's head with no `ship`. A Verifier that cannot verify leaves `NOT VERIFIED` or no
    verdict; the Driver's hand-back note says why.
  - **Commits of its own.** A commit is the branch's own when it is contained neither in the
    remote default branch nor in a CR below it: the CRs under it in a stack or series, and the
    CRs it depends on. Each one is listed (short SHA and subject) with the branch: none is shipped
    by this hand-back; the branch and worktree will be kept; if this code should ship, take the CR
    back and have it open a PR.
  - **A CR above holding them.** Another CR whose recorded head or local branch holds one of those
    commits does not remove it from the list. The warning names that CR: its PR would deliver
    these commits; check that this is wanted, else rebase it without them.
  - **A recorded PR**, open or closed. The warning gives its link: chantier does not read its
    state and never closes it; check it on the forge, and close or merge it there as wanted.
- The hand-back records the head it checked and what it warned about: the verdict, the own
  commits (empty for most), the CRs above that hold them, the PR link. The CR is then `ready`,
  recorded as ending with no PR.
- **The user sees all of it before accepting:** `judge`'s ask carries the verdict in clear and
  each warning, from that record (`judge` runs no git, reads no forge). The `handed back:` line
  and `status` give the verdict, the number of commits, the CRs above and the PR. `order accept`
  prints them again.
- Everywhere a ready CR is worded (the hand-back line, `status`, STATUS files, the `handed back:`
  line, `next`, `judge`, `asks`) it reads **findings ready**, followed by `NOT VERIFIED` or
  `no verdict` when that is so; never "ready to merge", "PR in draft" or "ready locally"
  (`cli/stack_words.py`, `cli/status/`, `cli/rails_release.py` readiness keys). `judge` words the
  ask: the findings, where they are in the CR's folder, the verdict, the warnings, and the order
  that accepts them. It words this ask in a stack batch too.
- It takes no place in a stack or a series (`cli/stacks.py`, `in_order`): no CR starts on its
  branch afterwards, restacks on it or waits for it to leave draft, `forge-stack` and
  `take stack` do not list it, even with a recorded PR, and a release's branch check asks it for
  no head (`check_release_branch`).
- A CR that depends on it is met as for any ready CR. A release waits for it as for any CR: in a
  parallel batch until it ends.
- The user not satisfied: the steering session takes it back (`take <cr> --note "…"`), or the
  user drops it, as today.

#### Release CRs and fix CRs

- **A release that published with no PR** (a tag alone triggers it, and the CR follows that it
  goes well) already ends with no PR: `handback <cr> ready <release link or tag>` with no PR
  recorded. It is unchanged: no `--no-pr`, no acceptance, recorded as released as today. Each
  irreversible action still takes `release go`.
- **A release CR with `--no-pr`** (it ends having published nothing) follows section A like any
  CR and ends done on `order accept`. The form taken is the simplest one, no kind of CR is
  refused. One more warning line says: a release that published ends with
  `handback <cr> ready <release link or tag>`, without `--no-pr`; check which one is meant. It is
  read before the release's own hand-back branch, so a recorded release PR is warned about as
  above.
- **A fix CR of a release** (no answer names it; the form taken is the same one):
  `handback --no-pr`, then `order accept`. One more warning line names the release it fixes: once
  accepted, the release no longer waits for this fix (`pending_fixes`), and no code was fixed by
  it; check that the defect is handled. The release grant does not accept it: `release go` on
  such a fix answers no, since there is nothing to merge, and names `order accept`, the user's
  word.

### B. In a batch: the order that ends it

- New order: `order accept <cr> --note "<the user's words>"` (`cli/declare/orders.py`,
  `cli/commands/orders.py`, `cli/commands/orders_apply.py`, a handler of its own). It is the
  user's word: no `--epoch` form, and `--note` is required.
- It takes only a CR handed back ready with `--no-pr`, whether or not a PR is recorded on it.
  Refused otherwise, naming the state; for a CR with a PR it points to `order merged`.
  `order merged` on a CR handed back with `--no-pr` and no recorded PR refuses and points to
  `order accept`. With a recorded PR, `order merged` stays as today: if the user merged it on the
  forge, that is what is recorded.
- Effect: the CR ends **done**, a new ended status beside merged, cancelled and abandoned
  (`cli/core/ended.py`). Its folder goes to `4-batch/3-done/` with all its work and findings, its
  links removed as at a merge, and `delivery.md` is written (section C, "delivery.md").
- Its output repeats the verdict and every warning of the hand-back, then the line to relay to
  the Foreman, like any order. When it ends the batch's last CR, the batch cleans and pauses as
  at a merge.
- Cleanup (`cli/commands/tidy.py`, today `clean_merged` for `merged` only): a done CR's worktree
  and branch are removed with the merged CRs', on the same conditions (its agent no longer held),
  without `--force`.
  - A done CR's worktree and branch are both kept when the hand-back recorded commits of its own,
    or when the branch's head is no longer the one the hand-back recorded. A `cleanup:` line names
    them and why, and the `kept:` line follows. This check comes before any removal, because the
    cleanup deletes a branch with `git branch -D`.
  - The test is what the hand-back recorded, not the default branch at cleanup time: in a stack
    the head may be the head of a CR below, which a merge by rebase rewrites.
  - `close` never puts such a kept worktree or branch in the list of leftovers to remove on the
    user's word (`_to_remove`, `cli/commands/closing.py`): it names them on a `kept` line of their
    own.
- `close` moves it to `5-archives/<YYMMDD-HHMM>-<number>-<slug>/`, stamped with the time of the
  acceptance, and lists what is left, as today. The batch record keeps `result: "done"` with the
  user's words (`cli/history.py`, `cr_entry` and `_fate`, which today call every other status
  "dropped"); `batch-NN.md`'s Completion table shows `done`, PR `-`, and the words under the
  table; the `last closed:` line counts done CRs apart (`cli/commands/close_archive.py`).

### C. With no batch: from the grill to the archive

- New form: `triage <item> --done --note "<justification and explanation>"`, `--note @<file>` for
  a long text (`cli/declare/intake.py`, `cli/commands/intake.py`). It is exclusive with the other
  destinations of `triage`.
- It takes an item of `1-inbox`, `2-backlog/P1`…`P4` or `3-ready`, a QA folder included; it needs
  no specification. It runs only on the user's word.
- Refused, one line naming the cause and the way out, changing nothing:
  - an empty note;
  - a CR of a batch (`order accept` there, or `order drop` first), or an item already claimed by
    a batch.
- Effect: the folder moves, whole, to `5-archives/<YYMMDD-HHMM>-<slug>/` (a former batch CR keeps
  its number in the name); `delivery.md` is written; a running-batch mark is cleared. It touches
  no branch and no worktree. No batch record is written or changed.
- **A recorded PR or an unmerged branch is a warning, never a refusal.** The item is archived by
  the same call, and the output adds, for each that applies:
  - the PR's link: chantier does not read its state (no forge call); check it on the forge, and
    close or merge it there if it is still open;
  - the branch's name, when it holds commits not contained in the remote default branch: it is
    kept; check that nothing in it is still wanted (a branch merged by rebase can read as
    unmerged) before removing it by hand. A branch that no longer exists gives no warning.
- The branch and PR of a former batch CR are those its folder's `formerly.json` records
  (`cli/lifecycle/moveout.py`) or that the open batch's record gives for it. A folder restored
  from `6-trash` with only its "formerly CR-n of batch-NN" line is checked against the local
  `chantier/batch-NN/cr-n-*` branches.

**`delivery.md`** (after `order accept` and `triage --done`, in a surface and in-project):
`- Result: done without a PR`, the time it was ended, `- Archive in the PR: no (no PR)`, and the
user's words or justification. Its `- PR:` line says `none`, or, for a recorded PR, the link with
"recorded, not delivered by this CR". After `order accept` it also has the verdict as the
hand-back saw it. It keeps the trace of what was warned about: the kept branch with its head, the
listed commits and the CRs above that held them. A CR with no PR gets no archive copy in the code
repository, whatever the project's `Archive in the PR` says.

### D. Findings become inbox items

- No new command: each item is filed with `file`.
- After `order accept` (and after a `triage --done` whose folder holds findings), the Chief of
  Staff lists the CR's findings to the user and files in the inbox those the user keeps, one item
  per finding.
- Each filed item names the CR (its number, or its slug when it has none) and the file's path
  inside the CR folder, for instance `experiments/04-program.md`. It does not name an archive
  path: that folder does not exist until `close`.
- A program or ranked list the CR delivered is findings in this sense.

### E. Every reader of a CR's end

Each place that reads "ended" or "merged" is checked and shows **done** as its own state:

- the rails and the end of a batch (`cli/core/ended.py`, `cli/rails.py`);
- dependencies: an archived or `3-done` CR that ended done satisfies a `depends.json` that names
  it (`archived_merged`, `cli/commands/opening.py`). The state is read from a published file
  (`delivery.md` or the batch record), not only from `STATUS.json`, which a surface may ignore in
  git: today an archive with no readable state reads as merged;
- a done CR's recorded PR is no longer waited for or read: the interests, the forge hub, the
  server's read of a batch's PRs, the watcher's "batch still open" test, `conflicts`;
- STATUS pages, counts, icons, `status`, `cost` (`cli/status/`);
- the web board: dashboard, batch views, history (`cli/board/`, `cli/clients/web/`, after reading
  its `DESIGN.md` and keeping it true, French and English words alike);
- `live` (`cli/clients/tui/`) and the CR board pane (`hooks/register.tsx`, repository root);
- `validate`: the archives written by A to C raise no finding.

### F. Cards, topics and rules

- `references/cr-driver.md` and `references/topics/cr-handback.md`: a CR whose specification says
  it opens no PR runs its Verifier as usual and ends with `handback <cr> ready <note> --no-pr`. It
  writes its findings in the CR's folder and is expected to commit nothing; for each warning the
  hand-back prints, its hand-back note says why it stands.
- `references/verifier.md`: only what the above needs (a verdict with no pushed head).
- `references/release-driver.md` and the release topics: the two ways a release ends with no PR
  (published: the release link or tag; nothing published: `--no-pr`); a done CR is ended, with
  nothing to ship; a fix that ends done is no longer waited for, and nothing was fixed in the
  code.
- `references/spec-writer.md` or `references/topics/spec-writer-extras.md`: a specification of an
  analysis or QA CR says in words that it opens no PR.
- `references/concepts.md`: the status "done", the words "findings ready", the CR folder's two new
  ways to the archive.
- `references/topics/order-verbs.md` (`order accept`); the Chief of Staff's and Foreman's cards or
  their topics (the ask, the acceptance, filing the findings); `references/griller-skill.md` (the
  offer of `triage --done` when the grill has answered the request; a board Griller never runs
  it).
- The same cards say what to do with the warnings: the steering session or the Chief of Staff
  shows the user the verdict, the commits, the CR above and the PR with the ask, before
  `order accept`; the session that ran `triage --done` relays the PR and branch it named. No
  session closes a PR or deletes a branch on its own.
- The rare case goes in a topic wherever it can, so the cards read at every CR grow no more than
  needed.
- `AGENTS.md`: the batch-end cleanup's named exception covers merged **and done** CRs, a done CR's
  worktree and branch with a commit of their own (recorded at the hand-back, or made after it)
  being kept; `order accept` joins the commands that can end a batch's last CR; the lists of ended
  states ("merged, cancelled or abandoned") gain done; any other named behaviour this changes.

### G. Documents and diagrams

- `docs/*.md`: the text where it states how a CR ends.
- The lifecycle and folder diagrams, drawn on top of CR-583's version of them:
  `docs/cr-folder-lifecycle.svg`, `docs/cr-lifecycle.svg`, `docs/cr-lifecycle-simple.svg`,
  `docs/cr-lifecycle-line.svg` and `docs/batch-lifecycle.svg`, each with its `<desc>` and its
  `*-texts.md`.
  - They show, where each diagram covers it: the CR with no PR ending "findings ready", accepted
    by the user, done in `3-done`, then archived at `close`; the way from `1-inbox`, `2-backlog`
    or `3-ready` straight to `5-archives` (`triage --done`); the findings the user keeps going
    back to the intake.
  - Every sentence made false is corrected (for instance "every CR has ended (merged, cancelled
    or abandoned)", and "`close` moves each merged CR").
  - Same visual language as the diagram has; text stays inside its box and nothing overlaps.
    What CR-583 drew stays.

### CR-580 once this is merged

A step of batch-34 after the merge, not part of this CR's PR.

- CR-580 (`580-cr-dev-speed`) is parked, its Driver ended, its wait being the merge of this CR's
  PR. Once the wait is cleared, the Foreman takes it back on top of the stack
  (`take CR-580 --note "wait cleared: <what>" --epoch <n>`), a new Driver.
- Its recorded `VERIFIED` and `work/verify.md` are at
  `132e222bc9e60b9259810d08ecd1a79f31e6c87d`. When the head moves at the take-back, a new Verifier
  run records a new `VERIFIED` at the new head, with `work/verify.md` naming it.
- The Driver then hands it back with `--no-pr`, and the user's word runs `order accept CR-580`.
- Its program entries 1 to 4 are already ordered: they are not filed twice.

## Out of scope

- `order qa` and the QA driver: unchanged. Its folder in the inbox can be archived with
  `triage --done` once triaged.
- A new button or drag on the web board to accept or archive; the board Griller's limits.
- A PR, a report or an archive copy committed to the code repository for a CR with no PR.
- A change to the release hand-back with a release link or tag, to `release go` on a release CR,
  to `order abandon` or to `order drop`.
- chantier closing a PR, or deleting a branch that holds commits of its own.
- Changing CRs already dropped or archived (the first case, in `intake/request.md`, is not moved
  back).
- Diagrams other than the five of section G; new diagrams.
- The History page's source: it lists batch records, so a CR archived by `triage --done` appears
  among the dashboard's archives only.

## Evidence

- Tests in `skills/chantier/scripts/cli/tests/` (few, parametrized, on a prepared state; refusals
  and readers only):
  - each refusal of `handback ready --no-pr`, of `order accept`, of `order merged` on a CR with no
    PR, of `release go` on a fix with no PR and of `triage --done`; a refusal changes nothing;
  - `judge` and `status` show each recorded warning and the verdict;
  - a dependency on a done CR is met, read with no `STATUS.json`;
  - a done CR is counted and shown neither as merged nor as dropped, and its PR is not an
    interest.
- The accepted paths, in `just scenario`, each with its bullet and `(unit: <name>)` in the
  coverage list of `scenario/README.md`:
  - hand-back with no PR, `order accept`, the folder in `3-done`, `close`, the folder in
    `5-archives`, `delivery.md` with its `Archive in the PR` line, the record's `result: "done"`,
    the Completion table;
  - the cleanup removes a done CR's worktree and branch, and keeps and names those handed back
    with commits of their own and those whose head moved after the hand-back; `close` lists
    neither among the leftovers to remove;
  - in a stack, the CR with no PR is out of the chain and holds no PR above it in draft;
  - the warnings, which refuse nothing: `handback ready --no-pr` with no verdict and with
    `NOT VERIFIED`, with commits of its own, with a CR above holding them (named, the commits
    still listed), with a recorded PR, on a release CR and on a fix CR; each is recorded;
  - `triage --done` from the inbox to the archive, and on an item with a recorded PR and an
    unmerged branch: archived, both named, written in `delivery.md`, the branch left;
  - the release with no release PR, already covered by the scenario, passes unchanged.
- A check that guards a card, topic, diagram or text file reads that file at the head under test.
- `just check` (Linux, macOS, Windows) and `just eval-dry-run` at the pushed head.
- `just scenario (ubuntu-latest)` green at the PR's head; the local `scenario` gate as the
  project's rules ask it of a stack (the top of the stack, or of its part).
- `just mod` (the pane under `hooks/` changes), and, per the project's rules, one screenshot of
  the pane from a real Claude Code session at the PR's head, else the Known gaps line.
- Web board: the done state seen on the real board, in both languages.
- Diagrams: each changed SVG, read at the head under test, parses as XML and is rendered in a
  browser, looked at for clipped or overlapping text; one image of each in the PR's Deliverables,
  with no username or home folder.
- Host matrix: none. The commands do not depend on the host.
- Planning mode: the archive and `delivery.md` checked in-project and in an external surface.

## Open questions for the Chief of Staff

None. The refusals this capability keeps or adds each name a way out: an empty or missing note
(give one); uncommitted or untracked files at the hand-back (commit them, which is then only
listed, or move the findings to the CR's folder); `triage --done` on a batch's CR
(`order accept`, or `order drop` first); `order accept` and `order merged`, which point to each
other; `release go` on a fix with no PR (`order accept`).
