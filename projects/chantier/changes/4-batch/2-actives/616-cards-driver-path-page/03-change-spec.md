# Change Specification: the CR Driver's path in one page

## Goal

Simpler cards and less context (the user, 2026-12-10: « S'il reste du nettoyage il faut le lancer
maintenant »). In the cost eval's run 11 (`evals/results/cost-real-foreman-2026-12-09-run11.json`)
each CR Driver read about 9 pages of the same path (rounds, ship, CI, closing, hand-back), about
44,000 characters of help per Driver: `cr-rounds` 6 times, `cr-ship` 6, `closing` 7,
`cr-workers` 5, `cr-handback` 4. That text is the Driver's ordinary path, not a rare case, and
part of it says again what `$CHANTIER next <cr> --lease <n>` and the `next:` lines already print.
This CR makes the seven pages of that path one page, without what the commands already say.

Scope: the section "CR B" of `intake/fable-recheck.md` (answer cards-path-Q1), nothing more.

Expected gain (estimate, to be confirmed by the batch's closing cost eval): about 15 `help`
calls fewer per run for 5 Drivers, about 8 KB fewer read per Driver, and the Driver's brief
about 0.25 to 0.5 KB smaller (a shorter topic list in its card).

## What changes

All paths are under `skills/chantier/` unless named otherwise. Sizes today (git, LF):
`topics/cr-rounds.md` 2,720, `topics/cr-ship.md` 3,528, `topics/cr-handback.md` 1,877,
`topics/closing.md` 1,911, `topics/cr-workers.md` 1,801, `topics/cr-prompt.md` 1,410,
`topics/cr-review-step.md` 895: 14,142 bytes in seven pages under seven topic names.

### 1. One page: `references/topics/cr-path.md`, topic `cr-path`

- A new page `references/topics/cr-path.md` holds every rule of the table below whose new home is
  `cr-path`, under short headings in the path's order: workers and their prompts; a round (with
  the review step's prompt); commit, push, PR and `ship`; the closing; the ready hand-back.
- It opens with one sentence: `next <cr> --lease <n>` and each command's `next:` line give the
  order of the steps; this page holds what they do not say.
- It drops what the CLI or the card already says (the table names each such line and where it
  is said). A rule is never dropped because it is long: it may be shortened, not weakened; every
  span the tests or `docs/protective-rules.md` quote is kept word for word (below).
- Target: about 6 KB for `help cr-path` as printed (the recheck's aim), the commit rule of
  section 2 included. Ceiling, checked by a test: under 7,000 bytes printed (`help cr-path --host
  claude`, LF).
- `references/topics.json`: the seven entries `cr-workers`, `cr-rounds`, `cr-review-step`,
  `cr-ship`, `cr-handback`, `closing`, `cr-prompt` are removed; one entry `cr-path` is added,
  readings `["topics/cr-path.md", "topics/commits.md"]`, roles `["cr-driver"]`, trigger naming
  the path (for instance "your path: workers, a round, a review step, the commit, the PR and
  `ship`, the closing, the ready hand-back").
- The seven page files are deleted. No old name is kept as an alias (an alias would reprint the
  page and keep seven names in `help --for cr-driver`).

### 2. The commit-message rule: its own short page, `references/topics/commits.md`, topic `commits`

- `cr-ship` is read today by three roles: the CR Driver for the whole page, the Stack Driver and
  the Release Driver only for "a commit message" (their cards' `cr-ship` entry says so). The
  commit-message bullet of `topics/cr-ship.md` (line 4: "Commits: a PR merges by rebase with every
  commit, …") moves, unchanged in substance, to a new page `references/topics/commits.md`.
- `topics.json` gains `commits`, readings `["topics/commits.md"]`, roles `["stack-driver",
  "release-driver"]`, trigger "a commit message". The CR Driver reads it through `cr-path`'s
  second reading, so the rule is written once.
- `references/stack-driver.md` and `references/release-driver.md`: the entry `` `cr-ship` (a
  commit message) `` of their `Rare cases:` line becomes `` `commits` (a commit message) ``.
  Nothing else in those two cards changes (the two names have the same length: their briefs do
  not move).

### 3. The CR Driver's card, `references/cr-driver.md`

- The six entries `cr-workers`, `cr-review-step`, `cr-rounds`, `cr-ship`, `cr-handback` and
  `closing` leave the `Rare cases:` line; the other fourteen stay as they are (`session-shell`,
  `ci`, `conflicts`, `retake`, `handback-other`, `trouble-worker`, `trouble-remote`,
  `trouble-gate`, `trouble-git`, `restart`, `lease`, `refused-push`, `steering-messages`,
  `pr-extras`, the last with its exact text `` `pr-extras` (a prototype above 1 MB, an image to
  attach) ``, which `test_help_topics.py` pins).
- One sentence is added near the top, not under "Rare cases": read `$CHANTIER help cr-path` once,
  before your first step (it is your path; `next` gives its order). The topic list goes from 20
  names to 14.
- No rule of the card changes. The card keeps the rules the table below marks "card".
- Whether the Driver reads `cr-path` again after a compaction: see question Q2; the card's
  compaction line is not changed unless the Chief of Staff answers yes.

### 4. The pointers to the old names

- `references/concepts.md` line 84: `help cr-review-step` becomes `help cr-path`.
- `scripts/cli/src/chantier/commands/handback_text.py` line 1 (docstring): `topics/cr-handback.md`
  becomes `topics/cr-path.md`.
- `docs/protective-rules.md` row A21: the home `topics/cr-handback.md` "replaces the long gate
  check only, never the head, clean, pushed and verdict checks" becomes `topics/cr-path.md` with
  the same span (kept word for word in the page). No other row names the seven pages.
- `references/topics/restart.md` names `resume: closing`, a note, not the topic: unchanged.
- No CLI line prints `help <one of the seven>` today (`test_every_topic_a_line_names_exists`
  reads the source): nothing to change there, unless question Q1 adds one.

### 5. Tests and the scenario

- `scripts/cli/tests/test_help_topics.py`:
  - `_FIGURES`: remove `closing`, `cr-workers`, `cr-rounds`, `cr-review-step`, `cr-ship`,
    `cr-handback`, `cr-prompt`; add `cr-path` and `commits` at their printed size (the existing
    rule: a figure set in the same PR);
  - a new assertion, read at the head under test: `TOPIC_BYTES["cr-path"] < 7_000`, and none of
    the seven old names is a topic or a file under `references/topics/`;
  - a new test: each rule of the table below whose home is `cr-path` or `commits` is found in that
    page by its pinned phrase (one phrase per line of the table, read from the shipped file).
- `scripts/cli/tests/test_card_homes.py`: line 78, `cr-handback` becomes `cr-path` in
  `test_stack_chain_cards`'s topics; line 372, `STARTERS`' `"topics/cr-workers.md"` becomes
  `"topics/cr-path.md"` (the page keeps "brief … unchanged" in one sentence, as the regex
  `brief[^.]*unchanged` needs, and copies no line from `playbook`).
- `scripts/cli/tests/test_step_folds.py`: line 197, `"topics/cr-prompt.md"` becomes
  `"topics/cr-path.md"` (no `phase gate|pr|ci`, no list of those steps on a `phase` line); line 211,
  `["topics/cr-prompt.md", "topics/cr-ship.md"]` becomes `["topics/cr-path.md"]` (every `gate <cr>`
  the page names carries `--lease <n>`, and at least one is named).
- `scripts/cli/tests/test_brief_bytes.py`: `cr-driver` (8,400) set to its new measure, rounded up
  to the next 100; `stack-driver` and `release-driver` unchanged unless their measure moved.
- `scripts/cli/tests/test_help_pages.py`: `MIN_POINTERS` (360) needs no change (CR-614's spec
  counts 479 today; this CR removes about a dozen). If the measure falls under it, the figure and
  its comment follow the measure.
- `scenario/run_scenario.py` line 7312: the Driver's texts read `("cr-driver.md",
  "topics/closing.md", "topics/handback-other.md", "topics/restart.md")`; `topics/closing.md`
  becomes `topics/cr-path.md`. The page keeps word for word the spans that check reads:
  `` `context: closing: ``, `` `; maximum reached` ``, `` `closing: body posted at <sha7>` ``,
  `` `closing: description pass VERIFIED at <sha7>` ``, `` `closing: PR ready` ``,
  `` `closing: PR kept draft on <base>` ``, and no context figure (`\d{2,3}[,_]?000`).

## Each line of the seven pages and its new place

"cr-path" keeps the rule in the new page (shortened where the CLI says part of it); "card" means
`cr-driver.md` already says it, unchanged; "CLI" names the command line or refusal that says it,
and the page drops it; "commits" is section 2's page. Each "cr-path" or "commits" line gets one
pinned phrase in the new test.

| page, line | rule | new place |
|---|---|---|
| cr-workers 3 | `handoff <cr>` (counts nothing) and `log <cr>` say where the CR stands; the prompt's `Note:` says why it is with you; a round only for what the notes ask | cr-path |
| cr-workers 4 | `round … --note … --lease <n>` before each Coder only | cr-path (and CLI: the `round` step of `next`) |
| cr-workers 4 | past the limit (exit 5): hand back `blocked rounds: <what is still wrong>`; budget spent: `blocked budget: …` | cr-path (the refusal says "hand back blocked", not the form the Foreman reads, `help rounds-exception`, `escalation`) |
| cr-workers 4 | refused, exit 2, nothing happened since the last round | CLI: `rails_round.py`'s refusal names the three ways out (start that round's coder, `handoff`, note why) |
| cr-workers 5 | run `brief <role> <cr> --batch <batch>` for each start (`--offered`, `--provider` on T3 Code); start with the `=== start` block's agent, model and effort as printed (`(its file's)`, no effort, `(generic)`, the host rows) | cr-path, shortened; the `workers:` line of `take`, `round` and `handoff` gives the command |
| cr-workers 5 | the prompt is `brief`'s output, passed unchanged, follow-ups too; run `brief` again after a rebase, a restack or a restart; never edit or cut a line (`head` included); then `Note:`, and `Needs:` for a role with skills or tools; a `Needs:` you cannot meet is a `note` | cr-path (pinned by `STARTERS`) |
| cr-workers 6 | worktree: `git -C <main checkout> fetch <remote> <default branch>`, then `worktree add -b <branch> <path> <base>` (from the clone `take` names with a planning surface); an earlier Driver's worktree used as it is; workers create none but the Verifier's detached one; never `git branch -a`, nor `git status` outside your worktree | cr-path |
| cr-workers 7 | "More: `help cr-prompt`" | dropped (same page) |
| cr-prompt 3 | `round`, `gate`, `push`, `ship` record their step; before any other, `phase <cr> <step> [detail] --lease <n>`, `--note`, `--hold` before a worker; a stack or QA driver records none | cr-path (pinned by `test_step_folds.py`) |
| cr-prompt 4 | `note <cr> "<one sentence>"` when no `phase` follows; `note --draft <path>` for a file the user reviews in place | cr-path |
| cr-prompt 5 | your `writes:` is your CR folder (plus the archive path `take` printed); a raw log in `work/gates/` or a `*.log`, never in a published file; a CI artifact under `<CR folder>/work/scratch/artifacts-<run id>/`, only the small proof into `evidence/`; a brief that asks a worker to read it names that folder | cr-path |
| cr-prompt 6 | check each reply against its card's format before acting (Inspector and review steps: the JSON alone, `verdict` exactly `APPROVE` or `FIX-REQUIRED`, `head` a SHA; Coder, Investigator, Debugger: the output file with each gate's command and result, a Coder's `Notes:` naming `r<n>.md`; Conflict resolver: `help conflicts`); failures: `help trouble-worker` | cr-path (the Verifier's reply rule now points within the page) |
| cr-prompt 7 | "The record and a round: `help cr-workers`, `help cr-rounds`" | dropped (same page) |
| cr-rounds 3 | before round 1, when the code is unfamiliar, an `investigator`; its report ends in the evidence plan, which you validate and correct (none: you write it; no host and default matrix while the CR plainly depends on them: you add one); a matrix gives the checklist one line per cell from round 1, and the Inspector's prompt carries the whole matrix every round; your own reading of the code is an `investigator` or a `debugger`, never you | cr-path (the card keeps "The evidence plan is yours") |
| cr-rounds 4 | each round: a `coder` with the brief and the checklist ("What changes" edits, one line per edit, in the prompt only); from round 2, only items `r<n>.md` marks `open` or leaves unmarked, plus those a review sent back; then `pr-body.md`, then an `inspector` on the round's diff (uncommitted and untracked files included) and `pr-body.md`, then each review step of `Team:` in order | cr-path (the `in-round` step of `next` says only "the round's Coder, then its reviews") |
| cr-rounds 5 | a CR on the board's write paths: the coder card's scratch-folder rule in each Coder's brief, the `scratch:` folder and the verifier card's rule in each Verifier's; the evidence plan names each role's scratch folder | cr-path |
| cr-rounds 6 | `FIX-REQUIRED` is the next round, but blocking items all on `pr-body.md`: fix it, new `inspector` in the same round, no `round`, no `coder`; a blocking item on code or another project file, from any review, goes to a `coder` in a round, never your edit; a `minor` item on `pr-body.md`: you apply it, no new `inspector`, its `APPROVE` recorded first | cr-path |
| cr-rounds 7 | every `APPROVE` recorded at once, before any other step, in its form (`r<n> inspector approved at <head>`, `r<n> body re-inspection approved at <head>`, `r<n> <review step> approved at <head>`, `move <old7>..<new7> (<kind>) inspector approved at <head>`, `head` from the JSON); a `FIX-REQUIRED` needs none | card ("Every `APPROVE` is noted at once with its head"); the forms: cr-path |
| cr-rounds 8 | note first, then the box: a Review box filled only from a recorded note citing its SHA (`committed as <sha>`, the move's head); no recorded pass, unchecked; carried over a clean rebase: `at <head7> (carried from <sha7>)` | card ("a box of `pr-body.md` cites only a recorded note"); the SHA forms: cr-path |
| cr-rounds 9 | never discard the worktree's work: no `git reset --hard`, `checkout -- <path>`, `restore`, `clean`, no deleted file; `git rebase --abort` is allowed | floor 5 and the card's `Never:` (`git reset --hard`, "anything that discards the worktree's work"); cr-path keeps the one line naming `checkout -- <path>`, `restore`, `clean`, a deleted file, and `git rebase --abort` allowed |
| cr-review-step 3 | each review step `Team:` lists after the `inspector`, in order; the CLI writes no brief for it; its agent may be the user's own: your prompt is all it knows | cr-path |
| cr-review-step 5-13 | the prompt's text block (`chantier <review name> for …`, `Read <skill>/references/review-step.md;`, the rules line, `CLI ($CHANTIER):`, the specification, worktree, base and work folder, `Note:`, `Your review:`) | cr-path, whole (it is a template, not prose) |
| cr-review-step 15-17 | no `writes:` line; record its `APPROVE` at once in its form; its `FIX-REQUIRED` is a round; `phase <cr> review <review step> --hold --lease <n>` before it, `--note` the last `APPROVE` | cr-path, one line |
| cr-ship 3 | all approved: check nothing changed since the review (`status --porcelain`, `diff --stat`; a file touched after the review means a new `inspector` before the commit); commit by name (`git -C <worktree> add -- <paths>`, never `-A` or `.`); `diff --stat <commit> -- <paths>` against the reviewed state empty, the tree clean; the next `--note` is `r<n> approved at <head>, committed as <sha>` | cr-path (the card forbids `git add -A` and `git add .`; the check and the note's form are the page's) |
| cr-ship 4 | commits: each commit has a message in the project's commit style (else a Conventional Commit subject) saying what it holds; never `wip`, "pending", "checkpoint", a round or review state, a CR number, a batch or a role; a commit a procedure names keeps its message; once pushed, or not the head, never a rewrite for a message alone | commits |
| cr-ship 5 | the matrix probe while a CR with a matrix has never been pushed: `phase <cr> verifier matrix probe --hold --lease <n>`, a `verifier` whose `Note:` says `matrix probe`; its reply (`Head:` the committed head, `Proof:` `<work folder>/verifier/matrix-r<n>.md`, no `verify.md`, no `verdict`); the note `matrix probe <VERIFIED|NOT VERIFIED> at <sha7>`; `NOT VERIFIED` is a round with the failed cells (past the limit, `blocked rounds:`); later verifiers get the last `matrix-r<n>.md` | cr-path |
| cr-ship 6 | the order: rebase, checks before the first push, long gate, push, PR, `ship`, CI, verifier | CLI: `next <cr>`'s steps (`chain`, `gate`, `push`, `ship`, `ci`, `verdict`, `handback`, `core/driver_steps.py`); dropped from the page |
| cr-ship 6 | `phase <cr> rebase --lease <n>` first: a `chain base:` it prints replaces the base `take` printed, for the rebase and the PR; fetch, `rebase <base>`; a conflict is a `conflict-resolver`; never stop a process by name, `kill` yours by id; a command the host may refuse runs alone | cr-path (floor 10 also holds the process rule) |
| cr-ship 6 | the long gate `gate <cr> <name> --lease <n>`; a failure is a round | CLI (`gate` step of `next`: "the long gate failed at {h}: fix it in a new round"); cr-path keeps one `gate <cr> <name> --lease <n>` mention (pinned by `test_step_folds.py`) |
| cr-ship 7 | before the first push, the fast gate and each pre-push check the rules name (`$CHANTIER rules`), at the rebased committed head, yourself, one command per call, never through `gate`; rules making CI the pre-push gate: no such run, but a pre-push check they still name | card ("Run yourself, never through `gate`: …"); cr-path keeps the note `before first push at <sha7>: <command>: pass`, one per command, a failure is a round, none to run: no note |
| cr-ship 8 | push with `chantier push <cr> --lease <n>` (`help refused-push`) | card ("publish except by `$CHANTIER push <cr> --lease <n>`"); dropped |
| cr-ship 8 | open the PR yourself as a draft (`gh pr create --draft --body-file <work folder>/pr-body.md`, `glab mr create --draft`), title and body from the project's PR template, else the shipped one; `## Issues References` for `issue:` lines only; before each post, read `pr-body.md` once against the template's audit list (internal references and Known gaps first) and fix it; it replaces neither the Inspector's audit nor the Verifier's pass; the PR's base is the `base` `take` printed, never another | card ("Open the PR as a draft from the template; the body is a file"); the command forms, the audit read before each post and the base rule: cr-path |
| cr-ship 9 | `ship <cr> <pr link>` reads the base and draft state, records the PR at this head, says what is off; a change of base or draft state on the forge is followed by `ship` | CLI (`ship` step of `next`, `ship`'s own lines); cr-path keeps "a change of base or draft state on the forge is followed by `ship`" |
| cr-ship 10 | the `verifier` at the pushed head, given the plan, and the previous `verify.md` after the first; `NOT VERIFIED` is a round | CLI (`ci` and `verdict` steps of `next`); cr-path keeps "given the plan, and the previous `verify.md` after the first" |
| cr-ship 10 | "Before the hand-back: `help closing`, `help handback-other`" | dropped (same page); the card keeps `handback-other` |
| closing 3 | carry the closing out yourself, one note as each step ends; a fresh Driver resumes at the first step with no note | cr-path |
| closing 4-7 | the four steps and their notes: evidence and Test plan boxes (an unproved claim `UNVERIFIED` or narrowed first), the pre-post audit, the `Wording:` lines applied, the post (`gh pr edit --body-file`), `closing: body posted at <sha7>`; a short `verifier` pass on the posted description (`VERIFIED` with `Wording:` lines: apply, post again, no new pass; `NOT VERIFIED`: fix, new short `verifier`, never a message to the one that replied), `closing: description pass VERIFIED at <sha7>`; the PR ready when its base is the default branch, `closing: PR ready` (`closing: PR kept draft on <base>`), then `ship <cr> <link>`; `handback ready <pr link>` with the Known gaps | cr-path, word for word for the four note forms (pinned by the scenario) |
| closing 9 | the one note after `VERIFIED` (unless the log holds `closing: VERIFIED at`): `closing: VERIFIED at <sha7>; PR <link>; base <branch>; pr-body.md posted at <sha7 or not yet>; evidence: …; UNVERIFIED: …; next: …`; a matrix probe's `VERIFIED` and a carried verdict need none | cr-path |
| closing 11 | past the maximum, or when the host asks: `handback <cr> blocked context: closing: <last step done>; next: <what is left>`, and end; a fresh Driver starts with `resume: closing` | cr-path (pinned by the scenario: `` `context: closing: ``, `` `; maximum reached` ``) |
| closing 13 | the last edit of the PR body comes before the description pass; a later edit runs the pass again before the PR turns ready, never in the same command; except the edit that only changes SHA marks to `at <head7> (carried from <sha7>)` after a carried verdict, and the edit that only applies that pass's `Wording:` lines | cr-path |
| cr-handback 3 | the list of `handback ready` refusals (no PR, no passed long gate, no `VERIFIED` at the PR's head, head not `ship`'s, dirty tree, not pushed, the draft text, `gaps:`) | CLI (one refusal line per cause); dropped as a list |
| cr-handback 3 | for the draft text and `gaps:` alone, complete the text and hand back again, with no new `ship`, gate or `verifier`; for any other, fix the cause, `ship`, run the missing gate or a new `verifier`, hand back again | cr-path |
| cr-handback 4 | `--no-gate "<rule>"` replaces the long gate check only, never the head, clean, pushed and verdict checks, and only where the project's rules declare none, exempt this CR, or name a pipeline job as the long gate; it quotes the rule (`help handback-gate-draft`) | cr-path, the span "replaces the long gate check only, never the head, clean, pushed and verdict checks" word for word (`docs/protective-rules.md` A21; the `handback` refusal also holds it) |
| cr-handback 5 | turn the PR ready just before (`gh pr ready`, `glab mr update --ready`) if its base is the default branch, then `ship` again; on another base it stays a draft: `handback <cr> ready <link> draft on <base>: waits for <what>` | cr-path, merged with closing step 3 (the card keeps "never turn a PR ready on a base that is not the default branch") |
| cr-handback 6 | the `gaps:` text: each gap the first sentence of its bullet as written in the posted body, in order, none added, none missing; the forms with `draft on` and `--no-gate`; quote the text in the shell, it holds `;` | cr-path (the refusal gives "each bullet's first sentence, in order"; the page keeps "as written in the posted body, none added, none missing", the combined forms and the quoting) |
| cr-handback 7 | the CLI prints the state the CR is in | CLI; dropped |
| cr-handback 8 | a CR that opens no PR: `help no-pr-handback` | card ("no PR: `help no-pr-handback`"); dropped |
| cr-handback 9 | blocked: `note` first when your context is ending, then `handback <cr> blocked <reason>`, forms in `handback-other`; then end, ending frees your slot | card (its compaction line and "Your end"); dropped |

## Out of scope

- The other recheck CRs: the worker pages into their cards (CR A, CR-614 in batch-35), the size
  totals and the `review_by` mark (CR C, `cards-total-size-guard`), `pr-template.md`'s split
  (CR D, `cards-split-pr-template`).
- The fourteen other topics of the CR Driver's card (`ci`, `conflicts`, `retake`, the `trouble-*`
  pages and the rest): unchanged in text. `conflicts` and `retake` are changed by
  `owed-local-long-gate` (CR-607); this CR only keeps their names on the card's line.
- `handback-other`, `handback-refused`, `handback-gate-draft`, `no-pr-handback`, `restart`: unchanged
  (the last names `resume: closing`, a note, which stays true).
- Any code change but the docstring of `handback_text.py`, unless question Q1 is answered with a
  `next:` line, in which case its code and the AGENTS.md line follow that answer.
- `chief-of-staff.md`, `foreman.md` and any steering card: not touched.
- The agent files under `agents/` and `com.github.copilot/agents/`: unchanged (the cards are
  references).
- The Driver's first-call cost on T3 Code (about 51,600 tokens): it comes from the host, not the
  cards (the recheck, section 1).

## Evidence

- `just check-changed <base>` and the PR's `check` jobs green, `test_help_topics.py`,
  `test_help_pages.py`, `test_card_homes.py`, `test_step_folds.py` and `test_brief_bytes.py`
  included; each reads the shipped files at the head under test.
- The new test of section 5 proves each "cr-path" and "commits" line of the table is in its page,
  that the seven old names are no topic and no file, and that `help cr-path` prints under 7,000
  bytes.
- `chantier help --for cr-driver` lists `cr-path` and none of the seven old names;
  `chantier help --for stack-driver` and `--for release-driver` list `commits` and not `cr-ship`;
  `chantier help cr-path` prints the page and the commit rule, each under its own header.
- In the PR: the printed size of the seven old topics (the `_FIGURES` measure before) against
  `help cr-path`, and the CR Driver's brief size before and after (`brief-bytes role=cr-driver
  bytes=…`, printed by `test_brief_bytes.py`).
- A change to the cards: the long gate `scenario` before the PR (AGENTS.md), whose closing check
  now reads `topics/cr-path.md`.

## Questions for the Chief of Staff

- Q1. The recheck says "`take` names the page on its `next:` line". `take` is run by the steering
  session, and its `next:` line tells that session how to start the Driver ("run it; pass its
  output above `=== start`, unchanged, …"), not the Driver; a Driver's own `next:` lines come from
  `round`, `gate`, `push`, `ship`, `verdict`, `handback` and `next <cr>` (AGENTS.md lists them).
  This specification puts the page's name in the Driver's card (section 3), which its brief
  carries, and changes no CLI line. Should the CLI also name it, and where: (a) no CLI change (this
  specification); (b) the `round` step's words in `core/driver_steps.py`, at round 1 only
  ("`round … --lease <n>` before the round's Coder; your path: `help cr-path`"), a code change
  read by `next <cr>` and the Driver's first `next:` line; (c) `take`'s `next:` line, telling the
  steering session to add nothing (the brief already names it)?
- Q2. After a compaction the card says "reread this brief whole"; today it says nothing of the
  help pages read before. Should the card's compaction line also say "and `help cr-path`" (about
  25 bytes in the brief), or leave it as it is (this specification)?
