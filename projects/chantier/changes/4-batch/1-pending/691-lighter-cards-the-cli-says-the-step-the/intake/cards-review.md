# Review of chantier's role cards (2026-12-12)

Read-only review at main `61c21dbc`. Paths are relative to `skills/chantier/` unless they start
with `cli/` (= `skills/chantier/scripts/cli/src/chantier/`). Sizes are bytes with LF line ends (the
way `test_the_cards_stay_within_their_totals` counts), measured with Python, not estimated.

## 1. Answer in short

- **Goal of the role**: every one of the 21 cards states its goal in its first one to three lines.
  None fails this.
- **Common organisation**: mostly held by the floor (in every brief), `routing.md` and the host
  rows. Seven gaps are listed in section 5 (a command a card uses that `roles.yaml` does not list,
  a starter that differs between card and data, a card that never names `next`).
- **Detail that could be the CLI's**: the cards are already thin; the big procedure moved to
  topics. What is left in the cards is about 15.5 KB of listed passages (section 4; under half of it marked sure) out of
  72.2 KB of role cards (22 files, `review-step.md` included), plus about 1.8 KB in `cr-path.md`. Most of it is of three kinds: (a) the "Rare cases" lists that copy
  `topics.json`'s triggers, (b) the context-maximum procedure copied in five Driver cards, (c)
  lines that restate what a `next:` line or a refusal already prints.
- **No room left**: `references/` is 688,485 bytes for a ceiling of 688,500, and
  `references/topics/` 367,939 for 368,000 (`cli/../tests/test_help_topics.py:33-34`, test at
  `:195-209`). Any card line added today needs a figure raised or text removed.

## 2. What the CLI already says (checked in the code)

| Fact | Where |
| --- | --- |
| `next <cr>` walks the Driver's ten steps in order (round, in-round, dirty, chain, gate, push, ship, ci, verdict, handback), with the command and `--lease` filled in | `cli/core/driver_steps.py:28-68`, `cli/status/advice.py:170-178` |
| A plain study's two steps, the second: `remove your worktree, then handback … --no-pr --lease {n}, then send its line to {to}` | `cli/core/driver_steps.py:84-88` |
| `help --for <role>` prints the role's commands, then `topic: trigger` for each of its topics | `cli/commands/help.py:157` |
| `foreman set` prints `next: $CHANTIER brief foreman --batch … --epoch …` | `cli/commands/seat.py:59-62` |
| `issues budget` prints the `next:` line for `budget-80`, `budget-limit`/`spend-unread`, `raised` and `go on` | `cli/commands/issues_budget.py:17-27` |
| `verdict VERIFIED` refuses, naming `verify.md` and its `Head: <full SHA>` line | `cli/commands/delivery.py:73-77` |
| A ready hand-back refuses with the exact form for `draft on <base>: waits for <what>` and `gaps: <gap>; <gap>` | `cli/commands/handback_text.py:53-62` |
| The round limit refuses: `round limit N reached; hand back blocked, only the user grants more` | `cli/rails.py:389-393` |
| A stale Foreman is refused: `stale Foreman … stop now` (exit 3) | `cli/core/batch.py:263-270` |
| `take` prints `workers: $CHANTIER brief <role> <cr> --batch <batch>` and a `brief:` line | `cli/commands/facts.py:156`, `:176` |

What the CLI does **not** say today (so a card cut would need a CLI line first):

- The `context:` line ends `; maximum reached` and nothing more: no step is named
  (`cli/commands/context_size.py:94-95`).
- `foreman set` has no check that the session is in a worktree: no `git-common-dir` read anywhere
  under `cli/commands`, `cli/rails*.py`, `cli/lifecycle` (grep, no hit).
- No CLI line prints `git worktree add --detach` (a study's or QA's worktree); the only
  `worktree add` text is the CR's branch form in a refusal (`cli/commands/crs.py:48-52`).
- The stack chain check (`merge-base --is-ancestor`) exists in code (`cli/core/git.py:75-81`,
  `cli/commands/driver_checks.py:46-71`); I did not check whether `stack`/`next stack` prints its
  result per CR.

## 3. Card by card

Sizes: bytes (LF), lines. "First screen" = the title and the first paragraph.

### chief-of-staff.md: 9,004 bytes, 54 lines
Goal (L3): "You alone open and run batches, with the user"; keeps the backlog, grills, starts one
Foreman per batch or steers itself. First screen says it, and "The CLI words, refuses and prints
`next:`; you judge."
CLI-like passages:
- L7-12 (1,189 b) "A refused `git push --force-with-lease` of a `chantier/*` branch": the list of
  four things it settles alone is authority (keep); the command forms (L9 "`git -C <worktree> fetch
  <remote>`, then `git -C <worktree> rebase <base>`") are repeated word for word in
  `topics/refused-rebase-chief.md:3`, and L8/L12 in `topics/refused-push-chief.md:3-6`, both named
  on L7. Could live: the topics only. About 300 b of forms.
- L25 (586 b), second half "An agent's prompt is the output of `$CHANTIER brief <role>` above
  `=== start`, passed unchanged": same rule in `foreman.md:13`, `stack-driver.md:10`,
  `topics/cr-path.md:9-10`. Could live: the `brief` output itself (its `=== start` block). NOT
  SURE: I did not read what `brief` prints around that block.
- L44 (505 b) "claim your Foreman number (`foreman set … --epoch <n>`…), run `$CHANTIER brief
  foreman`": `foreman set` already prints that `next:` (seat.py:61); `open --direct` prints only
  "steer it yourself" (`cli/commands/opening.py:345`). Could live: `open --direct`'s `next:` line.
- L54 (551 b) the list of 24 topic names with no trigger: `help --for chief-of-staff` prints them
  (but prints 149 topics, 9,375 b: far more than the line). NOT SURE it is a gain.

### foreman.md: 5,434 bytes, 39 lines
Goal (L3): "You steer one batch for the Chief of Staff until paused; the CLI limits, words,
refuses; you judge." First screen says it, with the goal "fewest questions to the user".
CLI-like passages:
- L7 (212 b) "`git rev-parse --git-dir --git-common-dir`: if they differ, take no CR": a
  precondition a rail could refuse in `foreman set`. NOT SURE: the CLI has no such check today,
  and a refusal there would be new CLI surface without a measured cost.
- L8 (174 b) "`$CHANTIER foreman set <session id> --epoch <n>`, `foreman transcript …`": a fixed
  sequence; could live in the Foreman's brief facts or `foreman set`'s `next:` (which today names
  `brief foreman`, not `foreman transcript`).
- L13 (577 b) "run the `brief:` command of `take`… pass its output above `=== start` unchanged":
  same text as chief-of-staff L25 (see there).
- L23 (721 b) "a Driver's refused push or rebase of its `chantier/*` branch, checked": the
  conditions are spelled in `help refused-push` and `refused-rebase`, both named in the line.
  About 350 b could be the topics' alone. The first sentence ("Code, review, commit…") is the
  role's limit: keep.
- L27 (53 b) "Go on after exit 3: another Foreman has it; stop": the refusal says "stop now"
  (batch.py:267). Could live: nowhere.
- L34-37 (153 b) the three reply lines: also in `routing.md:11`.

### griller-skill.md (role `griller`): 5,660 bytes, 43 lines
Goal (L3): "you keep the inbox and the backlog with the user, beside the Chief of Staff". First
screen says it.
CLI-like passages:
- L37 (473 b) "pass `--unpublished` to `file`, `triage` and `summary set`, run no `sync now`": a
  flag rule tied to a printed state (`writer: not running`). Could live: the refusal of `file`
  with the writer off. NOT SURE: I did not read that refusal.
- L21 (251 b) "run `$CHANTIER summary lint <folder>` before you end your turn, then fix it with
  `summary set`": could be a `next:` of `summary lint`. NOT SURE (not checked).

### griller.md (role `board-griller`): 2,097 bytes, 21 lines
Goal (L5-7): headless, one run per message, grills one CR only. First screen says it.
- L11 (542 b) restates `griller-skill.md` L17-23 (answers recorded at once, restatement, study
  question) and then points at that section. About 300 b repeated; could live: the pointer alone.
  The rest of the card is the role's limits (AGENTS.md's fourth exception): keep.

### issue-griller.md: 4,421 bytes, 41 lines
Goal (L3): "the issue Griller for one GitHub issue and one CR". First screen says it.
CLI-like passages:
- L17-19 (897 b) "`budget-80`: send `[issue-griller→chief-of-staff] #<n> budget-80`…": a state
  machine whose three states each have a `next:` line in `issues_budget.py:17-27`, and L16 already
  says "do what its `next:` line says". What the CLI does not print: the ask's exact wording
  (L18) and "none when the latest chantier comment on the issue is already one". About 500 b
  could go.
- L12 (497 b) "the author is `issues.owner`…; never edited (`updated_at` equals `created_at`)":
  the hub applies the same filter before it writes `issue-comment@1` (AGENTS.md, the hub's issue
  read). NOT SURE: at its start the Griller reads the whole thread itself (L8), where no hub line
  has filtered anything; the list may be needed for that first read.

### cr-driver.md: 4,997 bytes, 32 lines (+ `topics/cr-path.md`, 10,297 bytes, 68 lines, which L3 tells it to read before its first step)
Goal (L3): "Take one CR from its specification to a green PR proved at its pushed head, then hand
it back." First screen says it, and "`next` … give the step; this card holds what no command
carries."
CLI-like passages in the card:
- L32 (1,016 b) "Rare cases: `$CHANTIER help <topic>`: `session-shell` (chaining or `X=1 cmd`…":
  16 topics with a trigger each; 9 triggers are byte-identical to `topics.json`, 7 are a shorter
  wording of it. `help --for cr-driver` prints the same list (help.py:157). See change 1 for the
  cost of that.
- L14 (499 b) "ends `; maximum reached`, `$CHANTIER note <cr> "<state>" --lease <n>`, then
  `$CHANTIER handback <cr> blocked context:`": a fixed two-command sequence triggered by a CLI
  line; repeated in four other cards and in `cr-path.md:61`. Could live: the `context:` line
  itself.
- L28 (207 b) "then `$CHANTIER handback <cr> ready <link>`": the `handback` step of `next`
  (driver_steps.py:68) says it with the lease and `--no-gate`. What `next` does not say: stop the
  background tasks first. About 120 b.
In `cr-path.md` (the Driver's real procedure page):
- L46 (200 b) "in this order: the rebase, the checks before the first push, the long gate…":
  the order is `DRIVER_STEPS`. But `next` has no step for "the checks before the first push" nor
  for the closing: NOT SURE the line can go whole.
- L18 second half (about 150 b) "Refused past the limit (exit 5): hand back `blocked rounds:`":
  rails.py:391 says "hand back blocked" but not the word `rounds:`.
- L66 and L68 (about 560 b) the forms of `gaps:` and `draft on <base>`: the refusal prints both
  forms (handback_text.py:53-62).
- L61 (243 b): the context procedure again.
- L9-10 (612 b): the brief-unchanged rule again (see chief-of-staff L25).

### stack-driver.md: 5,431 bytes, 35 lines
Goal (L3): "Keep the batch's native stack on the forge ready to merge". First screen says it.
- L35 (1,155 b) Rare cases, 18 topics (13 triggers identical to `topics.json`).
- L10 (418 b) "Run `$CHANTIER brief <role> <cr> --batch <batch>` for each worker…": as
  chief-of-staff L25.
- L14 (271 b) context maximum.
- L7 (209 b) "`git -C <worktree> merge-base --is-ancestor <head below> <head>` (exit 0 based, 1
  restack…": an exit-code table for a check the CLI codes itself (core/git.py:75). NOT SURE
  `next stack` prints it per CR (not checked).

### release-driver.md: 4,871 bytes, 31 lines
Goal (L3): "Run one release CR by the project's own procedure, adding nothing from habit." First
screen says it.
- L31 (1,097 b) Rare cases, 18 topics (13 identical).
- L13 (376 b) context maximum.
- L8 (266 b) "`handback <cr> blocked <reason> --wait pipeline[=<sha>] --lease <n>`, or… `wait <cr>
  add pipeline --ref <sha> --link <PR link> --note`": two exact flag forms. Could live: `help
  release-merged` (already named in the line). NOT SURE.

### study-driver.md: 2,730 bytes, 25 lines
Goal (L3): "Answer the study's question as its specification asks, and hand back a report." First
screen says it.
- L9 (601 b) "`git -C <main checkout> worktree add --detach <path> <default branch>`… `worktree
  remove <path>`": exact commands. No CLI line prints them: NOT SURE; they stay unless `take`'s
  facts print the command.
- L21 (316 b) "`$CHANTIER handback <cr> ready "04-study-report.md" --no-pr --lease <n>`": word for
  word the `STUDY_HANDBACK` step of `next` (driver_steps.py:85-88). About 200 b.
- L5 (343 b) lease commands and context maximum.
- L25 (307 b) Rare cases.

### qa-driver.md: 1,973 bytes, 21 lines
Goal (L3): "Use the project as its user would, at the head of its default branch, and report what
breaks." First screen says it.
- L21 (366 b) Rare cases (4 of 4 identical to `topics.json`).
- L19 (340 b) end and context maximum: this role has no `handback`, so the reply forms are its
  contract (also in `routing.md:17`); only the context half is CLI-like.

### verifier.md: 5,812 bytes, 52 lines
Goal (L3): "Prove, at the pushed head…, that the CR meets its specification." First screen says it.
- L11 (319 b) "`VERIFIED` is refused (exit 2) until `verify.md`'s `Head:` names that SHA: fix the
  note, rerun": the refusal says it (delivery.py:74). About 110 b.
- L50 (239 b) Rare cases (3 of 3 identical).
- L16-25 (1,561 b), the description audit, and L29, the look: long, but this is what the role
  judges (which fault changes the verdict). Not CLI-like. Keep.

### inspector.md: 3,242 bytes, 29 lines
Goal (L3): "Review the round's diff… Write nothing: your reply is the output." First screen says it.
Nothing CLI-like: the card is judgement and the reply's format. One misplaced line: L9 (79 b) "A
diff touching `hooks/` needs `just mod` in the gate record" is chantier's own project rule
(AGENTS.md says it), in a card every project's Inspector reads.

### coder.md 1,905 b / 28 l; debugger.md 1,487 / 18; conflict-resolver.md 1,741 / 21; investigator.md 1,738 / 21
Goals, each on L3: "Implement one CR round in its worktree, fast gates green"; "Find why a check is
red… A diagnosis, not a fix"; "Rebase the CR's branch on its base and resolve the conflicts so
both sides' intent survives"; "map the code the CR touches and name the smallest change". All on
the first screen. They run no chantier command but `help`. Nothing CLI-like. Shared lines: see
section 4, "Repeated lines". `coder.md:14`, `debugger.md:14` and `verifier.md:35` ("the board's
write paths at the live planning folder") are chantier's own project rule, like inspector L9.

### spec-writer.md 1,893 / 17; spec-critic.md 1,682 / 19; retro-critic.md 1,667 / 16; study-reviewer.md 1,053 / 18; demo-explorer.md 1,779 / 18; review-step.md 1,595 / 18
Goals on L3 of each ("Write one CR's Change Specification from its grill"; "Check one CR's Change
Specification before it is final"; "Judge a list of changes chantier proposes on its own"; "Review
one study's whole report"; "Study a stack that is ready to merge and write the demo"; "A review
the project added to the team"). All on the first screen. Nothing CLI-like but the shared `Shell:`
line. `spec-writer.md:7` "(`$CHANTIER summary lint <the CR's folder>`, then `summary set`)" is the
one command pair: fine.

### Not role cards, read because cards lean on them
`floor.md` 641 b / 14 l (ceiling 1,200, `tests/test_brief.py:23`); `routing.md` 5,086 / 36;
`pr-audit.md` 1,155 / 15.

## 4. Ranking by bytes of CLI-like passages

Sum of the passages listed above (whole lines; "sure" excludes the ones marked NOT SURE).

| Card | Listed | Of which sure | Share of card |
| --- | --- | --- | --- |
| chief-of-staff.md | 2,831 | about 800 | 31 % |
| cr-path.md (topic, cr-driver's first reading) | about 1,765 | about 950 | 17 % |
| stack-driver.md | 2,053 | 1,844 | 38 % |
| foreman.md | 1,890 | about 750 | 35 % |
| release-driver.md | 1,739 | 1,473 | 36 % |
| cr-driver.md | 1,722 | 1,722 | 34 % |
| study-driver.md | 1,567 | 966 | 57 % |
| issue-griller.md | 1,394 | about 500 | 32 % |
| qa-driver.md | 706 | about 540 | 36 % |
| griller-skill.md | 724 | 0 | 13 % |
| verifier.md | 558 | 349 | 10 % |
| griller.md | about 300 | about 300 | 14 % |
| the 10 worker and critic cards | 0 | 0 | 0 % |

Repeated lines (not CLI-like, but the same text in several cards; whole-line bytes):
- the `Shell:` line: 13 cards, 3,177 b;
- "write scripts/kept files in temp/scratchpad… secrets or personal data": 11 cards, 1,335 b;
- `git stash` lines: 13 cards, 1,753 b;
- context maximum: 5 cards, 1,824 b;
- "Read the project's first instruction file whole…" paragraph: 3 Driver cards, 1,542 b;
- "image showing the username or home folder": 6 cards, 440 b, and it is floor 8, which every
  brief already carries;
- "comment on, close or reopen an issue": 6 cards, 772 b;
- `stop hold:` answer: 3 Driver cards and `routing.md:15`, 768 b.
A brief holds one card, so cutting a repeat lowers the folder's total, not what one agent reads
at its start, unless the line is dropped from the card and not re-added by `brief`.

## 5. The other way: a common rule a card should state and does not

1. `cr-driver.md`, `release-driver.md`, `study-driver.md` never name `msg steering` (grep: no
   hit; nor in `topics/cr-path.md`). `stack-driver.md:5` does. The three reach it only through
   `help steering-messages`, a "rare case", though `msg` is in each one's `commands`
   (`roles.yaml:29`, `:48`, `:103`).
2. `study-driver.md` never names `next`, though `roles.yaml:103` lists it and the CLI has a
   study's two steps (driver_steps.py:84-88). `release-driver.md` neither, and `roles.yaml:48`
   does not list `next` for it although `cr_step` answers for a release (advice.py:186-187).
3. `verifier.md:22` uses `$CHANTIER log <cr>`; `roles.yaml:213` lists `gate, verdict, handoff,
   help`: `log` is missing, so `help --for verifier` does not print it.
4. `foreman.md:30` uses `inbox --epoch <n>`; `roles.yaml:395` lists `msg --read`, not `inbox`
   (`inbox` is a command, `cli/cli.py:79`).
5. `spec-writer.md:3` says "The Chief of Staff or a Griller starts you" and
   `griller-skill.md:5` has the Griller start it; `roles.yaml:223` says `started_by:
   [chief-of-staff]` and `agents/spec-writer.md:3` "Started by the Chief of Staff".
6. `griller-skill.md` never tells the Griller to read the project's rules (`$CHANTIER rules`),
   though `roles.yaml:357` lists `rules` and the board's Griller card names the command
   (`griller.md:9`). Grep of `griller/SKILL.md` finds no `rules` command either (file not read
   whole).
7. `chief-of-staff.md` uses `seat`, `issues`, `judge`-like asks and `models` through topics;
   `roles.yaml:339` lists none of `seat`, `issues`, `file`, `summary`, `models`, `retro`. NOT
   SURE this list is meant to be complete.

## 6. The five changes I would make first

1. **The context-maximum procedure, out of five cards and `cr-path.md:61`.** Saves about 1,450 b
   in the cards (cr-driver L14, stack-driver L14, release-driver L13, study-driver L5 second
   half, qa-driver L19 second half) and 243 b in the topic. CLI line needed first:
   `context_size.py:94-95` appends only `; maximum reached`; it would have to add the step (the
   `note`, then `handback <cr> blocked context: …`; for the stack and QA drivers their own reply
   line). It does not today. Risk if cut before: a Driver past the maximum goes on. Also keep
   somewhere "Never say `context:` otherwise" (cr-driver L14): no CLI line can say that.
2. **`issue-griller.md` L17-19 down to what `issues budget` does not print.** Saves about 500 b.
   The `next:` lines exist (issues_budget.py:17-27). Risk: the ask's wording to the user and "no
   second blocked comment" are not in the `next:` line; they stay in the card or move to `help
   issues`, which the `next:` line already names.
3. **`cr-path.md` L66, L68 and half of L18: the hand-back forms the refusal prints.** Saves about
   700 b of the cr-driver's first reading. Lines exist: handback_text.py:53-62. Risk: the Driver
   learns the form from a refusal, one wasted call per hand-back with gaps; and rails.py:391 says
   "hand back blocked", not `blocked rounds:`, so that word would have to enter the refusal first.
   L67 (`--no-gate` replaces the long gate check only) is judgement: keep.
4. **`study-driver.md` L21 and `cr-driver.md` L28: the end command `next` already gives.** Saves
   about 320 b. Lines exist: driver_steps.py:68 and :85-88. Risk: "stop your background tasks"
   is in neither step; it must stay in the card (or enter the step's words). And the study card
   must then name `next` (section 5, point 2).
5. **The command forms of `chief-of-staff.md` L8-9 and `foreman.md` L23 that their topics
   repeat.** Saves about 650 b. No CLI line needed: `help refused-push-chief`,
   `refused-rebase-chief`, `refused-push` and `refused-rebase` hold them and the cards name them.
   Risk: the Chief of Staff acts on a refused push without opening the topic; the rail sentence
   (chief-of-staff L12, "never the default or a protected branch… never `--force`") must stay.

Not in the five, on purpose: **the "Rare cases" lists** (4,180 b in six cards, the largest single
block). `help --for <role>` prints the same list from `topics.json` (help.py:157), and
`foreman.md:39` already relies on it. But its output is larger than the card line: 1,993 b for
the cr-driver against 1,016, 1,555 against 1,155 for the stack driver, 1,696 against 1,097 for
the release driver (it prints every topic of the role, 29 against the 16 the card names). So the
cut lowers the start reading only if the Driver runs `help --for` when a rare case starts, not at
each start; and a Driver that does not know a topic exists cannot know a rare case has one. I
would not make this change without a measure from a batch.

Also not proposed: any new CLI tool. Changes 1 and 3 are words added to an existing line or
refusal; whether that counts as "CLI surface from measured cost" is the owner's call. Change 1's
measure exists in the cards themselves (the same 250 to 500 b read by every Driver at every
start).

## 7. What I did not read

- The 208 topic pages, but `cr-path`, `refused-push-chief`, `refused-rebase-chief`,
  `steering-messages` and `lease`. So "repeated in a topic" is claimed only for those five.
- `concepts.md`, `status-layout.md`, `init.md`, `configure.md`, `sync-checkout.md`, the
  templates, `references/hosts/*`, `references/forges/`, the five `SKILL.md` files (grep only),
  the agent wrappers of both hosts (one line of `agents/spec-writer.md`).
- In the CLI: `brief`'s output and its `=== start` block, `stack`/`next stack`'s rows, `status/due.py`
  (the Foreman's due list), `now_next` (a release's step), the refusals of `file`, `triage`,
  `summary`. I ran no chantier command: the `help --for` sizes are computed from `topics.json`
  with the format string of help.py:157.
- No batch record or transcript: nothing here measures what an agent really read or how often a
  refusal was met.
