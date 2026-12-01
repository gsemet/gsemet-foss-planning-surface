## Summary

chantier's agents read short role cards and, when a rare case comes up, a help page loaded on demand (`chantier help <topic>`). The pages for the Chief of Staff's side (the session that keeps the backlog, grills requests and opens batches) had grown to 33 pages that an earlier review judged dead weight: tips, worked examples, text said twice and instructions for cases the command line now handles itself. Every page costs reading time and tokens, and a rule hidden in one is easy to lose.

This change deletes those 33 pages (git history keeps them). Before any page goes, each rule in it that protects the user (never stop a process by PID, never retry a refused push another way, publish nothing without a yes, and so on) is written into a place that stays: a role card, a page that is kept, the floor, or a refusal the command line already prints. Every pointer to a deleted page or topic name is fixed, and a new test stops a later deletion from leaving a dead pointer.

## Deliverables

What `chantier help` shows, before and after:

| | before | after |
|---|---|---|
| first line of `chantier help` | `topics: 240; …` | `topics: 224; …` |
| help pages in `skills/chantier/references/topics/` | 301 | 268 |
| `help sync-offer`, `help asks`, `help board-lines` and the 13 other removed names | print the page | `error: no topic <name>; …; help lists them all` (14 of the 16 names add a `did you mean` suggestion) |
| dead `help <name>` pointers in the shipped cards and pages | none (413 pointers) | none; a test now fails with file, line and name when one appears |

Where the rules went (the full table, every statement with its quoted home, is in Details):

```mermaid
flowchart LR
  A[asks, ready-asks, qa-order] --> B[chief-of-staff.md, status-layout.md, ask-lines.md]
  C[refused-forge-chain, refused-push-chief-more-p2] --> D[chief-of-staff.md Rail, refused-push-chief-more-p1.md]
  E[sync-offer-p1/p2, session-start-surface-p2] --> F[sync-checkout.md]
  G[board-lines, board-p2, watcher-board-p2, watcher-events-p2] --> H[board-p1.md, watcher-events-p1.md]
  I[orders-queue, wakes-p1] --> J[foreman.md, wakes-p2.md]
  K[ticket-summary-post-p1, demo-p2, retro-lines, batch-close-p2] --> L[ticket-summary-post-p2.md, demo-p1.md, retro.md, batch-close-p1.md]
  M[foreman-start-more, allow-rules-more-p2, grill-specify-p2, first-turn-p2] --> N[foreman-start-p2.md, allow-rules-more-p1.md, grill-specify-p1.md, first-turn-p1.md]
```

The size limits of the two longest cards (Chief of Staff 24,500 bytes, Foreman 22,700 bytes, measured on the whole brief) are not raised; the added rules fit by tightening single words of other lines, no rule dropped:

```text
brief-bytes role=chief-of-staff  before 24476  after 24497  ceiling 24500
brief-bytes role=foreman         before 22692  after 22700  ceiling 22700
```

Choices that matter:

- The moved sentences are the smallest form of each rule, in English, with the kept page's other text untouched.
- A board page no longer tells the reader to stop the board by its PID: it contradicted the card's rule (never stop a process by name, pattern or PID); stopping the board sooner is `serve --restart` on the user's yes.
- The stop rules for a held checkout sync (own board and watcher only, on the user's yes, never by PID) now live in one place, `sync-checkout.md`, with the exact phrases the tests pin.

## Blast radius

Grade: 2. Cards and help pages are read live by every Chief of Staff and Foreman session, so a rule lost or misplaced changes their behaviour at once; a revert restores everything (no code path changes), and each moved rule is quoted at its new home in Details.

## Autonomous decisions

- Moved 13 groups of rules the specification's table did not list (found by reading each page at the base): the watcher-stop condition, the limits of the sync offer, the "no tool call" lines for board and watcher events, the replies after a refused-push question, the Foreman's watcher outliving the heartbeat, and others; each is named in the table in Details.
- Removed the dead `help ready-asks` pointer from the Foreman card (its meaning is now in `ask-lines.md`), which also freed bytes.
- Kept the pointers that made three kept topics reachable (`batch-close-stopped`, `grill-critic`, `wakes-forge`) by ending the page that now holds the neighbouring rule with them.
- Dropped two test pins on a deleted page ("the session's project being chantier" read from a surface page); the same words stay pinned in `AGENTS.md`, `CONTRIBUTING.md`, `SKILL.md` and the Claude Code host page.
- Gave the new pointer test a floor of 380 pointers so its pattern cannot silently match nothing (413 at the base).

## Known gaps

- Text of the deleted pages kept nowhere, by the owner's choice to delete everything: tips and compaction advice, the GitLab permission probes, worked examples, the born-paused batch wording, the retro tag rules ("an escalation takes the tag of its cause", "an untagged line of an earlier pause reads project", "a release retro is named, not copied"), "what you can do yourself you do or say you cannot, never hand it to a user with no shell", "a tip never names a command the host refuses here", "name each parked or blocked CR with what it waits for". None is a floor rule.
- **UNVERIFIED:** that an agent follows a moved or shortened sentence as it followed the page it came from; no eval runs in this change.
- Kept pages still carry "(part 1 of 2)" or "(part 2 of 2)" in their titles where the other half is deleted; renaming pages is out of scope.
- The two longest cards have 3 bytes (Chief of Staff) and 0 bytes (Foreman) of room left, so the next addition to either card needs a matching cut or a page.
- The end-to-end scenario run is not run on this change alone; it runs once on the last change of its stack.

<details>
<summary>Details</summary>

## Changes

- 33 help pages deleted; `topics.json` loses 16 topic names and the deleted page from 21 others (240 → 224 topics).
- `chief-of-staff.md`, `foreman.md`, `griller-skill.md`, `status-layout.md`, `sync-checkout.md`: dead pointers dropped, rules added (see the table).
- 20 kept pages receive the moved sentences; `docs/protective-rules.md` keeps all its lines and names new homes in the 11 that cited a deleted page; `evals/ticket-summary/RUNBOOK.md` follows the page change.
- Tests: `test_card_homes.py`, `test_command_names.py`, `test_launch_modes.py` and `test_event_audience.py` follow the moved text (the end-rule test of a deleted page is gone); `test_help_topics.py` gains a test that every `help <name>` pointer in the shipped cards and pages names a topic of `topics.json`, with a second test that proves a dead name is reported with its file and line.

Protective statements of the deleted pages and where they live now (files under `skills/chantier/references/`):

| deleted page | statement | home at the head (file:line) and quote |
|---|---|---|
| `asks` | `--read all` never clears the list | chief-of-staff.md:39 "`--read all` never clears the list"; also status-layout.md:14 "`--read all` only once every unread ask listed was relayed or acted on" |
| `asks` | a refused send is reported, never sent another way | held: floor.md:13 "Report a refusal with its exact text" |
| `refused-forge-chain`, `refused-push-chief-more-p2` | once, unchanged, never `--force`, another form, a permission change | chief-of-staff.md:10 "never `--force`, another form or a permission-settings change"; "run it once on the yes" (same line) |
| `refused-forge-chain` | forge command only on a PR the record holds for this batch; a second refusal with its exact text | held: chief-of-staff.md:5 ("Settles alone"), floor 9 |
| `refused-push-chief-more-p2` | on the yes once, unchanged; refused again: exact text and command, no second try; on the no: their reason | topics/refused-push-chief-more-p1.md:4 "On the yes: run it once, unchanged; accepted: answer `pushed <branch>`. Refused again: record it, show the user the exact text and the command so they can run or allow it, answer `push refused <branch>: <exact text>`, no second try. On the no: answer with their reason." |
| `board-lines`, `board-p2` | the board is stopped only by `serve --restart` on a yes, another session's board is the user's | held: chief-of-staff.md:28 "a board another session serves is the user's to stop", topics/board-restart.md:4-5 |
| `board-lines`, `board-p2` | link is no readiness proof; never blocks a session, preflight, batch or report; each line once; a board started by hand runs in the background | topics/board-p1.md:8 "Pass each `board` line on once, as printed. An announced link is no readiness proof (only a successful probe such as `GET /api/board` is; say none ran otherwise); on a `board: listens on the local network (...)` line, say LAN reach is untested. A board started by hand runs in the background, never the foreground. The board never blocks a session, a preflight, a batch or a report." |
| `board-lines` | LAN reach untested, said on a board that listens on the local network | board-p1.md:8 (same); held chief-of-staff.md:29 "or as fact what the host marks unproved" |
| `sync-offer-p1/p2`, `session-start-surface-p2` | stops none but this session's own board and watcher, on the yes, by the host's stop of the task, never by PID; a `webui` server named with its stop command for the user | sync-checkout.md:13 "A server `webui` started (no `--seat`) still listed is named with its stop command ... for the user to run by hand: chantier neither stops it nor offers to. You stop none but your own board and watcher, on the user's yes"; :15 "by the host's stop of their background task, never by PID" |
| `sync-offer-p1/p2` | own watcher/board definition; 3 minutes is a turn, not a timer; one chat line and at most one more; once per pending sync; no offer while another holder or a gate; no third line; the offer stands for a later yes; the cost said first in two parts; a still-listed holder waited on, never killed; after a no, ask no more | sync-checkout.md:13 (own board: `--seat <this session's id>` and no `board already running`; own watcher: "a `watch` of this project while this session holds its watcher task and the seat"; "a turn, not a timer: no sleep, monitor or wake for it"; "once per pending sync"; the cost in two parts); :15 ("No offer while another holder is listed or a gate runs", "no third line", "the offer stands for a later yes while the conditions hold", "A holder still listed is waited on, never killed (pass on a `board already running` line of the restart)", "After a no, do not ask again: the **For you** item names the holders only, plus "a later yes still counts"") |
| `watcher-board-p2` | "rescan" decides nothing | held: floor.md:11 "Only the user starts work" |
| `watcher-board-p2`, `watcher-events-p2` | `specifying.parallel` / role-key line: a few words, no tool call, no action; `tracker saw`: no tool call, record nothing; other `board wrote` lines: one line, no tool call; `batch.slots`: offered as `order slots --note <new>`, sent only on the user's word | topics/watcher-events-p1.md:6 "A `specifying.parallel` or role-key line: one line of a few words, no tool call, no action. `tracker saw`: no tool call, record nothing. ... A `batch.slots` change: offer `order slots --note <new>` for the running batch, send nothing before their word."; :7 "Another `board wrote` line that sets no destination (`help watcher-board` for those that do): one line, no tool call, no action." |
| `ticket-summary-post-p1` | publish on the yes only, Chief of Staff only, texts from files; refused or failed post: exact text, stop; artifact fails: no comment; read back; record | topics/ticket-summary-post-p2.md:3 (step 7: "if an artifact fails, the comment is not posted", "where no demo can be posted, the plan goes in the comment, no demo, and the ask says so"), :4 (step 8), :5 (step 9) |
| `demo-p2` | fixture outside tracked files, removed at the end; guide one change at a time | topics/demo-p1.md:5 "Prepare any fixture outside the repository's tracked files and remove it at the end. ... guide one change at a time and wait for the user's result; they try each change themselves." |
| `demo-p2` | a problem found is the user's decision | topics/demo-p1.md:6 "A problem the demo finds is the user's decision: `order note <cr>`, a round of fixes, or the inbox." |
| `demo-p2` | the subagent never commits, pushes or writes in a CR worktree | held: topics/demo-p1.md:3 "It never starts an implementation"; demo-explorer.md |
| `allow-rules-more-p2` | `unreadable` file not written; refused edit: exact text, no other file, tool or retry; the "Allow rules to add" command, needs the user at that computer | topics/allow-rules-more-p1.md:5 |
| `config-p2` | invalid layer shown, never fixed; a generic role runs with the caller's tools | held: chief-of-staff.md Asks first 1; topics/config-p1.md; the playbook's own output |
| `orders-queue` | start every CR `take` accepts, up to the free slots | foreman.md:13 "start every CR `take` accepts, up to the free slots" |
| `orders-queue` | a cancelled dependency never frees; a waiting CR is not started | held: `take`'s refusals (CLI), topics/chain.md |
| `wakes-p1` | the Foreman starts its watcher with the command printed, as is; never a `watch:` line in a Driver's prompt; no heartbeat while paused with no CR | foreman.md:13 "never a `watch:` line"; :16 "start `watch: not running`'s command as is; paused with no CR, no heartbeat" |
| `wakes-p1` | the watcher runs in the background by the host row `run-watcher`, restarted when ended, outlives heartbeat and pause, the row's word on expiry wins | topics/wakes-p2.md:3 "your watcher aside: it outlives the heartbeat and the pause", :5 "Your watcher (`$CHANTIER watch`): ... What the row says of an expiry or an end wins over this."; :7 `help wakes-forge` |
| `retro-lines` | never rewrite an earlier retro section | topics/retro.md:4 "(never rewrite an earlier one)" |
| `retro-lines` | which problems; a refused command's line; one untagged line when none | topics/retro.md:6, :7, :8 |
| `batch-close-p2` | `close --yes` only on the yes; refusal reported | held: chief-of-staff.md Asks first 4, floor 9 |
| `batch-close-p2` | a held CR: offer wait or send out, act on the answer only; a running held agent: wait for its hand-back, never a timer | topics/batch-close-p1.md:5 (ends "More: `help batch-close-stopped`") |
| `batch-close-stopped-p2` | a trashed CR returns only on the user's word | held: chief-of-staff.md Never ("`abandon`, `restore` ... but on the user's word") |
| `pr-template-own` | the user's own PR template is a CR by a Driver's PR | held: pr-template.md "A customised version", linked from chief-of-staff.md:41 |
| `foreman-start-more` | no way around suggested; an allowed workaround is passed in their words, never made a rule | topics/foreman-start-p2.md:3 "suggest no way around; one the user allows for that batch only is passed to the Foreman in their words, never made a rule" |
| `griller-cost`, `grill-specify-p2` | the Griller's and the spec agents' cost is in no batch | held: griller-skill.md:29 "Your cost is in no batch", status-layout.md "Cost" |
| `grill-specify-p2` | no `triage` for a CR marked for the running batch; `specified` sent once | held: griller-skill.md:29 |
| `grill-specify-p2` | writer and critic take no slot or budget; `3-ready` keeps no priority, `triage --priority Pn`; no live Chief of Staff: `running batch:` line; `help grill-critic` | topics/grill-specify-p1.md:8, :10 |
| `ready-asks` | send the line `judge`/`asks` prints first, never an earlier ask; after `release done:` judge and ask anew | topics/ask-lines.md:16 |
| `qa-order` | on `qa done`: `order done` and the ask `qa <folder> <n> findings` | topics/ask-lines.md:17 |
| `asks`, `ready-asks` | at each report every unread ask is relayed or acted on that turn; `--read` the same turn | status-layout.md:14; chief-of-staff.md:39 |
| `first-turn-p2` | the fork, auto mode, no worktree: explained, never done by the session | topics/first-turn-p1.md:6 |
| `forge-permissions-gitlab` | GitLab: no probe written, say the permissions were not checked | topics/forge-permissions-p2.md:6 |
| `retro-lines`, `compacting-*`, `cost`, `options` | pointers only | Rare cases and pointers removed (chief-of-staff.md:41), the test blocks any dead pointer |

## Human decisions

- Delete all the dead pages now, history keeps them, and put each protective rule in a place that stays before its page goes.
- The card sizes stay under their existing limits; the limits are not raised.

## Impacts

Agents that read the Chief of Staff or Foreman cards find the same rules in fewer, shorter places. People reading the help index see 224 topics instead of 240. No visual change.

## Test plan

- [x] New or changed tests (the new pointer test fails on the previous cards, proved in a recorded run: 20 dead pointers found, each with file, line and name)
- [x] Local gates at `5c2c122`: `just check` passes (2971 passed; the rebase onto CR-528's tip `6c7d03f` to `b27aca7` is a clean carry, same patch)
- [x] Evidence: before at `5776b30`, after at `5c2c122`: `chantier help` first line, `help <removed name>`, a search for the 33 file names and 16 topic names, `grep -n PID` on `board-p1.md`, the brief-byte lines
- [x] Review: approved at `5c2c122`
- [x] Verified at `5c2c122`, carried to `b27aca7` (clean rebase)
- [x] CI green at `b27aca7`

## Internal references

CR-516 cards-delete-pages-chief (batch-33, stack). Specification: `03-change-spec.md`; investigation: `work/investigator/investigation.md`; coder's round 1: `work/coder/r1.md`; recorded run of the new test on the base's cards: `evidence/pointer-test-dead-proof.txt`. The full scenario run is waived here and validated by the last CR of the stack (CR-521).

</details>
