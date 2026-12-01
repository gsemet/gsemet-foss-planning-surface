# CR-516 investigation

Head read: `5776b305cdec1b8fd442e57b032a5086b3d62191` (= origin/main), worktree clean. No tracked
file edited; the one test run filled the ignored `.venv`. Paths are under
`skills/chantier/references/` unless they start with `docs/`, `evals/` or `tests/`
(`tests/` = `skills/chantier/scripts/cli/tests/`). Line numbers are this head's.

## Summary: where the spec is not enough

1. The preconditions hold. The 33 pages, the 16 removed and 21 trimmed topics, 240 → 224: exact.
2. Rules or still-needed text that part 3's table does not place: G1–G13 below. G1 (the spec's
   wording widens "own watcher"), G3 and G4 (quoted by protective line N7) and G13 (the answers
   after a push question) matter most.
3. Three kept topics lose their only pointer: `batch-close-stopped`, `grill-critic`, `wakes-forge`.
4. One pointer is missing from part 4: `foreman.md:15` "(`release done:`: `help ready-asks`)".
5. Byte ceilings: the additions fit only with cuts to other lines; the foreman margin is 1 byte.
   CR-517 (stack order 2) would then have about 9 bytes free on the chief card for about 250.

## (a) "Before starting"

- Gone: `docs/proofs/cards-inventory.md`, `docs/proofs/cards-inventory-open.tsv`,
  `tests/test_cards_inventory.py`, `tests/cards_inventory.py`.
- Present: `docs/protective-rules.md` (commit 067362f1). All 33 pages exist.
- Changed since `4d12a5b` among the 33: `watcher-events-p2`, `batch-close-p2`, `ready-asks`,
  `wakes-p1` (ef507e96, f2035acc). Added text to judge:
  - `topics/ready-asks.md:4` "A CR held from its merge (`do not merge:`) is not asked. When a release
    finishes (released, dropped or abandoned), `next` shows the readiness item again, … judge and ask
    anew." The re-showing is the CLI's (`status/due.py`, `_judges`); see G7.
  - `topics/wakes-p1.md:5` "by the host row `run-watcher`", "with no flag added but the one the row's
    way names", "What the row says of an expiry or an end wins over this." See G9.
  - `topics/watcher-events-p2.md:7` "Start an ended watcher again from its last line, never one the
    seat's move ended; at an expiry, or with no batch running or paused, what the host row
    `run-watcher` says wins." Held: `topics/watcher-lines-p2.md:4`.
  - `watcher-events-p2.md:6`, `batch-close-p2.md:4`: "abandoned" added.

## Files, entry points, smallest change

- Delete the 33 files in `topics/`.
- `topics.json`: drop 16 topics, trim the readings of 21.
- Cards: `chief-of-staff.md` (:5, :10, :39, :41), `foreman.md` (:13, **:15**, :16),
  `griller-skill.md:29`, `status-layout.md:90`, `sync-checkout.md:13`.
- Kept pages named by part 4: `board-p1`, `watcher-events-p1`, `ticket-summary-post-p2`, `demo-p1`,
  `batch-close-p1`, `foreman-start-p2:3`, `allow-rules-more-p1`, `retro` (:7 and last line),
  `direct-mode-accept-p2:3`, `ask-lines:15`, `orders:8`, `forge-permissions-p2:6`, `grill-series:9`,
  `main-checkout-p1:3`.
- Kept pages to add for the gaps: `grill-specify-p1`, `wakes-p2`, `refused-push-chief-more-p1` (and
  G6's `status-layout.md`).
- `docs/protective-rules.md` (11 lines), `evals/ticket-summary/RUNBOOK.md:5`.
- Tests: `test_card_homes.py`, `test_command_names.py`, `test_launch_modes.py`,
  `test_event_audience.py`, `test_help_topics.py`.
- No CLI source, host JSON, hook, config or README change.

## (b) The 33 pages

### Gaps: not in the table, or the table's home does not say it

"Protective" and "needed" are my judgement.

- **G1, protective.** `sync-offer-p1.md:15-16` "Own watcher: a `watch` of this project while this
  session holds its watcher task and the seat. Anything else is not own." Part 4 says "while it holds
  the seat": the watcher-task condition is lost, so more processes may be stopped. Keep both.
- **G2, protective limits dropped by part 4's bullets** (home: the new `sync-checkout.md` text):
  - `sync-offer-p1.md:3` "(a turn, not a timer: no sleep, no monitor, no wake for it)";
  - `:5-6` "outside a batch, one chat line, and at most one more, the offer";
  - `:8` "chantier neither stops it nor offers to"; `:10` "once per pending sync";
  - `sync-offer-p2.md:4-6` the late offer is the For you item's new state; "the offer stands for a
    later yes while the conditions hold";
  - `:11` "A holder still listed is waited on, never killed (the board's restart then prints `board
    already running`: pass it on)";
  - `:12-13` "A no: do not ask again; the **For you** item names the holders only, plus "a later yes
    still counts"."
- **G3, protective (N7).** `watcher-board-p2.md:4` "Other `board wrote` lines: one line, no tool
  call." Not in the table. Home: the new `watcher-events-p1.md` bullet. Its neighbour "An `order add`
  refused: say its text." is floor 9.
- **G4, protective (N7).** `watcher-events-p2.md:3` "A `specifying.parallel` or role-key line: one
  line of a few words, no tool call, no action." and `:4` "`tracker saw ...`: one line to the user, no
  tool call, record nothing." Part 4's bullet says only "act on nothing": add "no tool call, record
  nothing" and name the role-key and other `board wrote` lines.
- **G5, partly held.** `board-lines.md:4` "not a readiness proof (only a successful probe such as `GET
  /api/board` is; say none ran otherwise)" and "say LAN reach is untested". The table's home for LAN
  (`chief-of-staff.md:29` "or as fact what the host marks unproved") does not hold: no host JSON row
  names LAN or marks it. N9 quotes it. Put "say none ran otherwise" and "LAN reach is said untested"
  in the `board-p1` bullet. (`read-only:` link is held by `remote-login.md:3`.)
- **G6, protective.** `asks.md:3` "runs in the same turn you relay that ask … not later", "`--read
  all` only after every unread ask listed has been relayed or acted on", "At each report `asks` lists
  what is still unread: each is relayed or acted on in that turn". Part 4's sentence keeps only "never
  clears the list". The last one has no other home I found: add it to `status-layout.md` (not in a
  brief, so no ceiling).
- **G7, minor.** `ready-asks.md:3` "Send the line `judge` or `asks` prints first, never an earlier ask
  again." Not held; `ask-lines.md` can take it.
- **G8, needed.** `qa-order.md:3` "On its `qa done`: `order done`, and the ask `qa <folder> <n>
  findings`." `order done` is printed by `next` (`status/due.py:130`); the ask is on no kept Foreman
  page (`routing.md:17` names the message, `driver-question.md:6` the Chief of Staff's side). Add it to
  the list of `ask-lines.md`.
- **G9, needed (behaviour).** `wakes-p1.md:5` "start it in the background by the host row
  `run-watcher` …", "Start it again with the command of its last line whenever it ended", "It outlives
  heartbeat and pause." Without it the Foreman reads `foreman.md:16` "none outlives the heartbeat" and
  `wakes-p2.md:3` "Stop each background task of yours by its id first", which read as "stop the
  watcher at the pause". `watcher-lines` is a Chief of Staff topic only. The Foreman's brief does carry
  the `run-watcher` row. Home without byte cost: `wakes-p2.md` (918 bytes), with "your watcher aside".
  "With no wake arriving, stop" is held only for Claude Code (`host-heartbeat.md:16-17`).
- **G10, protective (N1).** `foreman-start-more.md:5` "tell the user the impact … and give the "For
  you" block to start again on the main checkout. Suggest no way around; if the user allows one for
  that batch, pass their words as they wrote them and never turn them into a rule." The table's
  `foreman.md:7` is the Foreman's side only; the Chief of Staff's side is also in
  `host-foreman-worktree.md`, which CR-517 deletes. The step 4 sentence should hold: impact and way
  back told, no way around suggested, the user's own words, **that batch only**, never a rule.
- **G11, needed.** `grill-specify-p2.md:3` "The writer and critic take no slot or budget" and
  "`3-ready` keeps no priority; `triage <3-ready-folder> --priority Pn` puts it back." Neither is
  elsewhere (grep). `:4` "with no live Chief of Staff, tell the user the next one finds it on
  `status`'s `running batch:` line" is not either. Home: `grill-specify-p1.md`.
- **G12, smaller items, owner or Driver judgement:**
  - `first-turn-p2.md:6` "explaining the steps (the fork, auto mode, no worktree) and never doing
    them": no other home; it restrains the agent from changing its own mode (`first-turn-p1.md` or
    `remote-login.md`).
  - `demo-p2.md:3` "guide one change at a time and wait for the user's result; they try each change
    themselves": `demo-p1.md`.
  - `allow-rules-more-p2.md:3` "give the host row's "Allow rules to add" command for the user's shell,
    say it needs the user at that computer, not on the phone": part 4's bullet drops it.
  - `retro-lines.md:3-5` "An escalation takes the tag of its cause", "(an untagged line of an earlier
    pause reads `project`)", "("see the release retro"), not copied" (`retro-route-p1.md:5` does not
    say it), "no retro, no `final`, no `pause`" for a born-paused batch (also only in
    `orders-queue.md:5`).
  - `ticket-summary-post-p1.md:6` "else the plan in the comment and no demo, said in the ask".

- **G13, needed.** `refused-push-chief-more-p2.md:3` "On the yes: run it once, unchanged. Accepted:
  `pushed <branch>`. Refused again: record it, show the user the exact text and the command so they can
  run or allow it, answer `push refused <branch>: <exact text>`; never a second try … On the no: answer
  with their reason." For the host-refusal path, the replies after the yes or the no are on no kept
  page: `refused-push-chief-more-p1.md`'s second bullet ends at the question, and its "a host refusal
  then … no second try" and "On their no" belong to the not-legitimate path. The Foreman and the Driver
  wait for these replies. Home: the end of that second bullet (p1 is 1,166 bytes).

### Lines the table calls "held", checked at this head

| deleted page(s) | home at head | verdict |
|---|---|---|
| asks (refused send) | `floor.md` 9; `griller-skill.md:29` "A refused send is reported, never sent another way." | holds |
| refused-forge-chain | `chief-of-staff.md:5`, `:8`, `:9` "run again alone", floor 9 | holds; "A PR the record does not hold … ask the user" only implied by :8 |
| refused-push-chief-more-p2 | `chief-of-staff.md:10` "run it once on the yes"; `refused-push-chief-more-p1.md` "a host refusal then: record it …, no second try" | "once" holds with :5 "once, unchanged"; the replies after the yes or no do not (G13); :4 "`pushed <branch>` answers nothing (a report line)" matches `routing.md:11` "for the report" |
| board-lines, board-p2 | `chief-of-staff.md:14`, `:28`; floor 10; `board-restart.md:5` "A refusal: one line with the printed stop command, never run by you." | holds; "never the foreground" (`board-p2.md:3`) is not held |
| watcher-board-p2 "rescan" | floor 7 | holds |
| demo-p2 subagent | `demo-p1.md:3` "It never starts an implementation: no commit, push, PR, or write in a CR's worktree." | holds |
| allow-rules-more-p2 | floor 9; `allow-rules.md:6` "Nothing else is written in any settings file" | holds |
| config-p2 | `chief-of-staff.md:13`; `config-p1.md`; `playbook/lines.py:11` `GENERIC_TOOLS = "(the caller's, not restricted)"` | holds (", say it when you show the team" goes) |
| orders-queue | `chantier/rails.py:188-190` "(a cancelled one stays unmet)", `:331` "it starts once each is"; `chain.md:5` | holds |
| batch-close-p2 | `chief-of-staff.md:16`; floor 9; `batch-close-p1.md:4` "`close --yes` only on the user's yes" | holds |
| batch-close-stopped-p2 | `chief-of-staff.md:26` | holds |
| pr-template-own | `pr-template.md:136-138` "A customised version … files it as a CR … a CR Driver delivers it by PR." | holds |
| foreman-start-more | floor 9; `foreman.md:7` | Foreman side only (G10) |
| griller-cost, grill-specify-p2 | `griller.md:21`, `griller-skill.md:29` "Your cost is in no batch" | holds (G11 for the rest) |
| grill-specify-p2 running batch | `griller-skill.md:29` | holds |
| watcher-lines-p1 | `chief-of-staff.md:20`; floor 3 | holds |

The other pages named "no protective rule" (compacting-p1/p2, cost, options, forge-permissions-gitlab,
grill-example): agreed. `cost.md:3` "Say a past cost only from … `status` or `cost`" is only partly in
`chief-of-staff.md:39`.

## (c) `docs/protective-rules.md`: the 11 lines naming a deleted page

No line is removed; state stays `held`.

| line, id | deleted quote(s) | new home |
|---|---|---|
| 63 C21 | demo-p2 "Prepare any fixture …" | `topics/demo-p1.md`, the moved sentence |
| 88 P7/C16/D21 | watcher-board-p2 "That word decides nothing: still ask before opening a batch" | drop the quote: floor 7 is already cited |
| 90 N7 | watcher-events-p2 role-key sentence; watcher-board-p2 "Other `board wrote` lines: …" | the `topics/watcher-events-p1.md` bullet, which must say "no tool call" and "no action" for both (G3, G4). **The table does not cover this line** |
| 112 P9 | refused-forge-chain; refused-push-chief-more-p2 | `chief-of-staff.md` Rail: "another form …permission settings" |
| 117 D11 | ticket-summary-post-p1 "if an artifact fails, the comment is not posted" | `topics/ticket-summary-post-p2.md`, the moved step 7 |
| 118 D14 | refused-forge-chain; refused-push-chief-more-p2 "On the yes: run it once, unchanged" | `chief-of-staff.md` Rail "run it once on the yes" and the new Rail words (`refused-rebase-chief.md` stays cited) |
| 127 B19 | sync-offer-p2 "by the host's stop of their background shell (never by a" | `sync-checkout.md`, "never by PID" |
| 128 C22 | board-lines "Never stop it yourself except by the restart" | drop it: `board-restart.md` "never run by you" is cited |
| 130 N9 | board-lines "Pass each on once, in one line, as printed", "say LAN reach is untested" | `topics/board-p1.md` bullet, both (G5) |
| 204 N1 | foreman-start-more; **host-foreman-worktree** (CR-517 deletes it) | both homes become the new `foreman-start-p2.md` sentence (steering note), which must say "for that batch only" (G10) |
| 230 C4 | asks "never to clear the list" | `chief-of-staff.md`, the new sentence |

No test reads this file (`test_card_homes.py`'s docstring only names it). Its quotes of the two
steering cards must survive any tightening.

## (d) Pointers (whole repository, `.git` and `.claude/worktrees` excluded)

Outside the 33 pages, `topics.json` and `protective-rules.md`:

- Covered by part 4: `chief-of-staff.md:5`, `:41`; `griller-skill.md:29`; `status-layout.md:90`;
  `sync-checkout.md:13`; `ask-lines.md:15`; `direct-mode-accept-p2.md:3`; `retro.md` (last line);
  `foreman-start-p2.md:3`; `forge-permissions-p2.md:6`; `grill-series.md:9`; `main-checkout-p1.md:3`;
  `orders.md:8`; `evals/ticket-summary/RUNBOOK.md:5`.
- **Not listed: `foreman.md:15` `help ready-asks`** (only part 4's "any other pointer"). The line
  can read "(`release done:`: judge and ask anew)" or lose the parenthesis: `next` re-shows the item.
- Tests, covered by part 5: see (f).
- None in `hosts/*.json`, CLI sources, `hooks/`, config, `README.md`, `docs/` otherwise, the scenario
  (the hits there are command names or plain words).
- **Orphaned kept topics** (the new pointer test does not see these; each stays readable through an
  aggregate that CR-`cards-delete-aggregate-topics` removes later):
  - `batch-close-stopped`: only `batch-close-p2.md:4` "More: `help batch-close-stopped`" → end the new
    `batch-close-p1.md` bullet with it.
  - `grill-critic`: only `grill-specify-p2.md:5` "`help grill-critic` for the critic." →
    `grill-specify-p1.md`.
  - `wakes-forge`: only `wakes-p1.md:6` "Forge lines, the Chief of Staff's: `help wakes-forge`." →
    `wakes-p2.md`.
- Cosmetic, out of scope (`cards-one-page-per-theme`): headings keep "(part 1 of 2)" or "(part 2 of
  2)" where the other part is deleted.

## (e) `topics.json`

240 topics at head. Topics losing every reading: exactly the spec's 16. Topics trimmed: exactly its
21, none missing, none extra. After: 224. Every deleted page is read by some topic; no kept file
loses its last topic. Trimmed counts: `steering` loses 4 of 25 readings, `batch-end` 2 of 10, the
others 1. CR-517 removes 22 more (202 together, by subtraction).

## (f) Tests

- `test_card_homes.py:62` `test_session_start_split`: remove `board-lines`, `sync-offer`, add `board`
  (`card sync-checkout.md`, `card chief-of-staff.md`, `board-restart` are there). `:152`
  `test_launch_modes`: the same. `compacting` and `options` are **already absent** from
  `test_role_cards_split`: nothing to do. No other HOMES entry names a removed topic.
- `test_command_names.py:54-58`: read `sync-checkout.md`. It reads the raw text: `taskkill /PID <n> /T
  /F` and `kill <n>` must each be unwrapped; the step "4. With any holder" keeps "PID <n> serve
  <project> (started by webui)". The same test forbids `$CHANTIER board`, "`chantier board " and
  "`board --" in references.
- `test_launch_modes.py:219` (`offer`), `:235` (own board), `:238` (`session-start-surface-p2.md`):
  move to `sync-checkout.md`; `:164` and its assertion: drop. `_flat` is used, so wrapping is free.
  `SYNC_OFFER_PHRASES` (:196) and `SYNC_SECTION_PHRASES` (:189: "Name the holders before syncing",
  "never stop or kill", "sync pending: held by", "but a reload") must all be in `sync-checkout.md`.
- `test_event_audience.py:33` `EVENTS_TOPIC` and `:333` the end-rule test: delete.
- `test_help_topics.py`: the new test. A strict pattern (a backtick before `help` or `$CHANTIER
  help`, then the following backticked names of a comma list) finds 413 pointers at head, 0 dead (my
  script, not the future test). A loose pattern hits the prose `seat-p1.md:5` "I can help refine".
- Existing constraints on the new text: `test_plugin_files.py` (no host tool in non-`host-*` pages; no
  `gh`/`glab` in `griller-skill.md`, `griller.md`, `sync-checkout.md`; links resolve);
  `test_board_restart.py:258` (`chief-of-staff.md` keeps "serve --restart" or "Restart the board").
- `test_help_topics.py`'s list test counts `len(topics)`; no test pins 240.

## (g) Byte ceilings

Run at head: `unset NO_COLOR; uv run --locked --group dev pytest -s -q -p no:cacheprovider
tests/test_brief_bytes.py` → 18 passed:

    brief-bytes role=chief-of-staff bytes=24476      ceiling 24_500   free 24
    brief-bytes role=foreman bytes=22692             ceiling 22_700   free 8
    brief-bytes role=griller bytes=6441              ceiling 6_500

Ceilings found elsewhere: only `test_brief_bytes.py:32` and `:34`.

Feasibility, computed on card text (`work/scratch/bytes.py`; the brief holds the card verbatim, so
the delta carries over; **not** run through pytest). Proposed cards:
`work/scratch/proposed-chief-of-staff.md`, `proposed-foreman.md`.

| card | receiving lines, net | other lines, net | total | expected brief |
|---|---|---|---|---|
| chief-of-staff | +82 | -67 | +15 | 24,491 (9 free) |
| foreman | +114 | -107 | +7 | 22,699 (1 free) |

No quoted span of `protective-rules.md` is lost; no test string is lost but the words "answer" and
"action" (inside "answers", "compaction": not card pins). The receiving lines alone are not enough.

Wording used on the receiving lines:

- :10 "… at the line's shas, `--force-with-lease`, never `--force`, another form or a
  permission-settings change. A failed check pushes nothing: `push refused <branch>: <reason>`. Your
  run refused by the host: exact text (floor 9), one question naming the command, run it once on the
  yes. A failed lease is told at once, never retried."
- :39 "Progress and Completion reports: `status-layout.md`'s layout, every figure from `$CHANTIER
  status`; CRs by number and slug. `asks --read A-<k>` once the user heard it or you acted on it;
  `--read all` never clears the list."
- :41 "… `seat-handover`, `demo`; own PR template: [pr-template](pr-template.md) "A customised
  version". `init` or "I am new here": `$CHANTIER init`, then [init](init.md)'s tour."
- foreman :13 "pass the `brief:` output of `take`, `take stack` or `order qa` unchanged, never a
  `watch:` line, … start every CR `take` accepts, up to the free slots."
- foreman :16 "Heartbeat and watcher: `next --epoch <n>` per wake (refusals over it); start the
  `watch: not running` line's command as is; paused with no CR, no heartbeat. …"

Cuts to treat with care, they can shift a rule (foreman): "take no CR or epoch" → "no CR or epoch:"
(5 bytes), "others wait for the user" → "others wait" (13), "do their hands-on part" → "do your part"
(19), "a refusal or empty variable" → "refused or empty" (11). Without the first two the foreman card
no longer fits; the Driver then finds other cuts or uses part 4's last resort (the four Foreman rules
in a kept page, `wakes-p2.md` or `orders.md`), which also gives room for G9.

## (h) `help` first line at head

`topics: 240; help <topic> prints one, help --for <role> lists a role's` (241 lines of output).
Expected after: `topics: 224; …`.

## (i) Size limits on pages that receive text

`test_code_targets.py` limits code, script and style files only. No test limits a card's or page's
size beyond the brief ceilings; host rows have a 160-character limit per means (not touched). 63
pages already exceed 1,500 bytes (largest 3,119). Receiving sizes in bytes: board-p1 1414,
watcher-events-p1 1065, ticket-summary-post-p2 676, demo-p1 1242, batch-close-p1 1429,
foreman-start-p2 1280, allow-rules-more-p1 1496, refused-push-chief-more-p1 1166, retro 1357, direct-mode-accept-p2 746, ask-lines
1022, orders 1312, forge-permissions-p2 1299, grill-series 1492, main-checkout-p1 726, sync-checkout
1862, grill-specify-p1 1438, wakes-p2 918.

## Risks

- **CR-517 overlap** (stack order 2, same base, no commit yet): `chief-of-staff.md`,
  `protective-rules.md`, `topics.json`, `test_card_homes.py`, `test_launch_modes.py`,
  `test_help_topics.py`. It deletes `host-foreman-worktree.md` (N1). Its two chief-card lines (about
  250 bytes, my estimate) meet about 9 free bytes if this CR uses the plan above.
- Values derived from what changes: topic count (240; searched, pinned nowhere), brief ceilings
  (24_500, 22_700; only `test_brief_bytes.py`), quoted spans (`protective-rules.md`), test phrases
  (f).
- Another project's open batch reads the cards live (spec, out of scope: the user's call at merge).

## Questions only the user can answer

None. The gaps are the Driver's under part 3 ("move it to its home and say so in the PR"). Whether
G12's items count as protective is a judgement for the Driver or the steering session.

## Evidence plan

Kind: cards, topic index and tests; no screen changes, so no screenshot.

| what | before (base) | after (head) | technique |
|---|---|---|---|
| topic count | `topics: 240; …` | `topics: 224; …` | first line of `chantier help`, run from the worktree |
| removed names | each prints | `no topic <name>; help lists them all` | `help <name>` for the 16, exit code too |
| no dead pointer | 413 pointers, 0 dead | the new test passes | pytest, plus a search for the 33 file names and 16 names (`git grep`), command-name hits explained |
| board stop by PID | `grep -n PID topics/board-p1.md` hits | no hit | output quoted |
| protective lines | the 11 lines above | no deleted page named; each new quote found in its file | search for the 33 names in `protective-rules.md`; a read-only quote check |
| rules moved | part 3's table plus G1–G13 | each home quoted with file:line | in the PR |
| brief bytes | 24476 / 22692 | at or under 24_500 / 22_700 | `test_brief_bytes.py -s`, both lines quoted |
| suite | - | `just check` passes; ubuntu `scenario` green at the head | command output; the local long gate is waived (O-11) |

Cannot be shown: that an agent follows a moved or shortened sentence as it did the deleted page; no
eval is in this CR.
