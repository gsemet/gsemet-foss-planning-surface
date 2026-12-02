# The main checkout's lag behind its remote is never silent

Short name: `main-checkout-lag`. Destination: running batch batch-33. Every path below is relative to the chantier repository (`skills/chantier/` unless it starts otherwise) and was read at `origin/main` (5776b305 and the 35 commits after the main checkout's own head), because the main checkout itself was 35 commits behind when this was written.

## Goal

When merges are recorded in a batch, the main checkout of chantier (the dev-mode plugin: what runs the cards and the CLI, what the eval campaigns and the release are cut from) must not fall behind its remote's default branch without anyone being told. Two things change: `status` states the lag in one line whenever there is one, and the cards that own the post-merge step say plainly that the step is run after every recorded merge, that a skip carries its reason, and that the project's "during an eval" rule stops it only while an eval runs. The CLI does not fast-forward anything itself.

## What was found (answer main-checkout-lag-Q4)

Facts, each with its source; what is not found is said as unknown.

1. **The lag was real and silent.** The batch's record (`4-batch/events.jsonl` of the planning folder, 1,709 lines on 2026-12-02) holds 29 `order merged` events, all by the Foreman, in five bursts (2026-12-01 21:48Z, 23:15Z; 2026-12-02 06:39-06:46Z, 10:58Z, 13:59Z; the intent counted 28). No event of the record is a note starting `main checkout:`. Only two events contain the words at all: a Driver's `msg` of 2026-12-01 20:55Z (it ran one `git fetch` in the main checkout) and the Foreman's `take` note of CR-549 on 2026-12-02 11:53Z (an instruction to that Driver). At the time of writing the main checkout is on `main`, 35 commits behind `origin/main` (`git rev-list --left-right --count main...origin/main` gives `0 35`).
2. **The step was not attempted, and no reading shows a skip for a reason.** The Foreman's session is the one that wrote the merges' reports; its transcript is `8aaa539b-5564-4588-8826-c233313dc405.jsonl` (the first of the batch's `foreman_transcripts`; claimed 2026-12-01 18:43:37Z, still writing at 2026-12-02 15:07Z). In it: `help main-checkout` was run once, at 18:49:41Z, at the batch's start, while the Foreman read it as "the sync rule" it might own at a batch's start; no `help merge`, `help stack-merge` or `help wakes-forge` was ever run (the only `help` topics it ran: `direct-mode-switch`, `wakes`, `main-checkout`, `ask-lines`, `take-back`); no `git merge --ff-only` and no `main checkout:` note appear; and the texts it wrote at each merge turn (21:48, 23:16, 06:40, 06:42, 06:46, 10:58) speak of the restack notes `merged: <cr>` to the stack driver and nothing of the checkout or of a rule forbidding it. The only mention of an eval is its own note to CR-549's Driver at 11:52Z ("the main checkout does not change during an eval"), after four of the five bursts.
3. **Why the cards did not bring the step up on this path.** At the batch's start the cards named the step in three places only: the last sentence of `references/topics/merge.md` ("Then `help main-checkout`"), `references/topics/direct-mode-p2.md` (the Chief of Staff's own), and `references/foreman.md`'s "Never" 3, where it is a permission ("Only git: the `--no-overwrite-ignore` fast-forward of a clean main checkout after a merge you handle"), not a duty: the "You own" list of the card does not name it. `help merge` is reached from `references/topics/wakes-forge.md` ("`order merged <cr> --epoch <n>` and its follow-up (`help merge`)"), and `merge.md` sends a stack batch to `help stack-merge`, which does not name the step. The CLI says nothing about it: `order merged` prints the `next:` line of `commands/next_lines.py`, which comes from `status/advice.py`'s `first_due`, and no command prints a lag.
4. **The candidate cause (a session read the project's "during an eval" rule as always forbidding the step) has no support** in the transcript above: no text of the Foreman at a merge turn reads the rule. It is not excluded for the Chief of Staff's session (`cb74b05b-7c7d-4397-b59b-4a0745847cf1`), whose transcript was not read here: **unknown**.
5. **What is unknown:** why the Foreman, having read the page once at the batch's start, did not come back to it at a merge; the record keeps no reason. The finding the change rests on is the one above: the step sits at the end of a page that a stack batch's merge path does not reach, and nothing shows its absence.

## What changes, by area

### 1. `status` states the lag (answer Q1)

One new line, in the two forms of `status` (the full one, `commands/batch_status.py`, and `--since`, `commands/batch_status_since.py`), printed right after `watch_lines(repo, d)` in each:

`main checkout: <n> behind <remote>/<default>`

- New module `src/chantier/commands/checkout_line.py` (under `skills/chantier/scripts/cli/`), one function, `main_checkout_line(repo, d) -> list[str]`, returning the line or `[]`.
- The checkout is the one the post-merge step uses: `repo.clone` for a project with an external planning surface, else `repo.root` (the pattern of `commands/closing.py`). `<remote>` and `<default>` are the batch's (`d.remote`, `d.default_branch`, as `open` recorded them), `<default>` falling back to `core/git.py`'s `default_branch(root, remote)`.
- Reads only, through `core/git.py`'s `git(..., check=False)`: `git rev-parse --verify --quiet refs/remotes/<remote>/<default>`, then `git rev-list --count HEAD..<remote>/<default>`. No fetch, no network, no write; the number is the lag as of the remote-tracking ref as it stands (the step's own `git fetch` refreshes it).
- Prints nothing when the count is 0, when the ref, the remote, the default branch or the folder cannot be found, when git fails, or outside the dev mode (`plugin_files.is_dev_mode(repo)`) and for a project whose main checkout the CLI cannot name. It never raises and never changes `status`'s exit code.
- Every steering session sees it at every `status`: the Foreman's and the Chief of Staff's, since both call the same functions.
- Not changed: `STATUS.json`, `STATUS.md`, the board pane (AGENTS.md's screenshot rule is not triggered), `next`, what a merge records.

### 2. The step is a duty after every recorded merge (answer Q2)

Cards (hand-written; the two hosts' agent files are not touched: a role's contract lives in the cards):

- `references/topics/main-checkout.md`: the opening paragraph says the step is run after every `order merged` the session records, on every path (a stack batch's included, whether the user merged or the forge showed it), that it is a convenience and still skips with no workaround, and that **a skip with no `<why>` is itself a defect**: a session that does not run the step notes `main checkout: not fast-forwarded: <why>` with the true reason, not nothing. Step 1 is reworded: the project's rule "during an eval the main checkout does not change" (AGENTS.md) stops the step only while an eval runs; read as an always-on prohibition it is a misreading. Step 1's `the project's rules forbid it: <rule, quoted short>` is therefore written only for a rule that applies now. The existing three `<why>` forms stay as they are.
- `references/foreman.md`, "You own": one new line naming the step ("After each merge you record: the main checkout, `help main-checkout`; a `main checkout: <n> behind …` line in `status` means it was not run"), so the duty is in the card the Foreman always reads. "Never" 3 keeps its permission wording.
- `references/topics/merge.md`: the closing sentence "Then `help main-checkout`" says it applies in every mode, the stack path included; `references/topics/stack-merge.md` gets the same one-line pointer. `references/topics/direct-mode.md` (the Chief of Staff's own step) says the note is written even for a skip.
- `references/topics/steering-reports.md` (and `references/status-layout.md`'s Notes line, if its text names the `main checkout:` note): the Chief of Staff's report carries a `main checkout: <n> behind …` line from `status` next to the latest `main checkout:` note of a merged CR, and a lag over a merge with no note is told as a skipped step, not as nothing.
- `references/topics.json`: the `main-checkout` trigger gains `a main checkout: <n> behind line`; no new topic.
- The card test `tests/test_card_homes.py` and the brief-size figures in `tests/test_brief_bytes.py` are kept true: if the Foreman's brief grows past its rounded figure, the figure is raised in the same PR, with the byte count in the PR body.

### 3. The CLI does not fast-forward (answer Q3)

No new git write. AGENTS.md's list of the CLI's git exceptions is unchanged; the new line is a read (`rev-parse`, `rev-list`), which that list does not govern. No change to AGENTS.md.

## Out of scope (answer Q5)

Anything but `status`'s line, the `main-checkout` topic and the Foreman and Chief of Staff cards that reach it, and tests. In particular: no change to what a merge records, to `order merged`'s `next:` line, to `STATUS.json`, to the board, to the two hosts' agent files; no automatic fast-forward, no fetch by the CLI; no change to the project's "during an eval" rule in AGENTS.md; no re-run of the step on batch-33's merges (the lag is cleared by the step itself, on the steering session's word).

## Evidence that proves it

1. `tests/test_main_checkout_line.py`, few and parametrized, on a prepared repository with a bare remote and the CLI called in-process: (a) a checkout 3 commits behind its tracking ref prints exactly `main checkout: 3 behind origin/main` in the full `status` and in `status --since`; (b) a level checkout, a missing tracking ref, a missing remote, a folder that is not a checkout, and git failing each print nothing and leave the exit code unchanged; (c) outside the dev mode nothing is printed; (d) with an external planning surface the count is read in the project's clone, not the surface's checkout; (e) no `git fetch` or write command runs (the store spy of `tests/store_spy.py`, or a git wrapper recording its arguments, sees only `rev-parse` and `rev-list`).
2. A structure test (in `tests/test_structure.py`, or `tests/test_card_homes.py`): `help main-checkout` prints the sentence that a skip with no reason is a defect and the "only while an eval runs" wording; `foreman.md`'s "You own" names `help main-checkout`; `merge.md` and `stack-merge.md` name it.
3. `just check` passes on the three systems; `just eval-dry-run` passes (a change under the CLI's `src/`); the pipeline's `just scenario (ubuntu-latest)` is green at the PR's head, and the scenario's `fast_forward` step (`scenario/run_scenario.py`) still follows the card's steps 2 to 5.
4. By hand at the head: on a clone left one commit behind its remote, `$CHANTIER status` prints the line; after the step's fast-forward it prints none.

## Questions for the Chief of Staff

1. **Which condition for the line?** Q1 says "in the dev mode and for a project whose main checkout the CLI can name". The spec reads it as both at once (the line is printed only in chantier's dev mode, where the checkout is the plugin itself). If it should be either (every project's session also sees its own main checkout's lag, in the plugin mode too), say so: the change is one condition in `checkout_line.py`.
2. **The count's reference.** The line reads the remote-tracking ref without fetching (Q3 forbids a new git write), so it states the lag as of the last fetch and can understate it, and it counts from `HEAD` (what the plugin runs), so a checkout left on another branch prints its lag from that branch. Keep Q1's wording exactly, or add ` (as of the last fetch)`? Both choices are the Chief of Staff's.
3. **How does a session know an eval runs?** Q2 says the rule stops the step "only while an eval runs", and the cards today say nothing on how the Foreman learns it. The spec states the condition but invents no signal; name one (a line in the Chief of Staff's brief, the user's word, a CR of the eval kit in flight), or leave it to the session's judgment as the card does.
4. **Cards only, or also `order merged`'s `next:` line?** The finding (item 3) is that the step is not on the stack path and the CLI is silent at `order merged`. Q5 limits the change to `status` and the cards; the line makes a skip visible at the next `status` but does not prompt the step at the merge itself. Is a `next:` mention in a later CR, or none?
