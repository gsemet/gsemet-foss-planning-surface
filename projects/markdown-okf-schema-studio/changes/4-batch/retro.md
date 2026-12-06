## 2026-12-01: CR-521, CR-522, CR-523 (critic: kept 13, dropped 1)

- [project] CR-521 ran past its 3 rounds: from round 3 to round 6 each review ended on another unrecognised or newly broken failing-diagram case in the built-in engine's error-picture / source recognition (asks A-3 to A-6), and each time the ask's other ways out (another approach, accept the gap) lost to one more round: decide "this diagram failed" from a signal the renderer reports, or specify the finite list of supported failure cases and state the rest as a known gap in the requirement; after two rounds in a row that end on a new case of the same class, the Chief of Staff picks another approach or a known gap instead of one more round.
  - home: requirement SwRS-MDOKFSTUDIO-DIAG-032 and the renderer's failure detection
  - count: 4 rounds (3 to 6)
  - why not code: it is the project's design choice
- [chantier] CR-521 rounds 8 and 9 were documents only (false claims in the PR body and in SwRS DIAG-032, then one log line naming one of two new rows), each costing a full round with its own ask or grant: a documents-only finding of the Verifier or Inspector is fixed and re-reviewed inside the same round.
  - home: CLI
  - count: 2
- [chantier] The user marked PR 553 ready during round 9 and merged it at 31251f7, last verdict NOT VERIFIED; the round's document fixes stayed uncommitted in the worktree: `order merged` on a CR whose worktree is dirty or whose last verdict is not VERIFIED names what stayed out and files it as a follow-up inbox item.
  - home: CLI
  - count: 1
- [project] main holds the two SwRS DIAG-032 statements (lines 127 and 145) that the round 7 Verifier found false; their fix is uncommitted in the CR-521 worktree: a follow-up change that commits it.
  - home: follow-up change request
  - count: 2 statements
  - why not code: a requirement text correction
- [chantier] A batch opened on host `claude` was run by a Foreman on T3 Code: no Foreman watcher could run, the delegated Drivers' and their workers' spend was not counted (CR-521 stayed at $23.34 from round 4 to round 9, so the $60 budget did not bound it), and their context was not measured: support the host the Foreman really runs on, or refuse the Foreman start with the reason.
  - home: CLI
  - count: 1 batch
- [chantier] Foreman n°1 left CR-523's agent id recorded after its Driver ended, so the pause kept CR-523's merged worktree until Foreman n°2 cleared it and removed it: at a Foreman relay the CLI lists the recorded agent ids that are dead and has the new Foreman clear those of merged CRs.
  - home: CLI
  - count: 1
- [chantier] Driver leases lapsed during long waits (late by 24, 37, 29, 17 and 28 minutes): the lease covers a worker's run, or the wait renews it.
  - home: CLI
  - count: 5 of 17 minutes or more
- [chantier] Drivers handed back blocked for context three times near the end of a CR (CR-523, CR-521, CR-522), each needing a new Driver: the Driver is told its context room early enough to finish ship and hand-back, or the closing steps need less of it.
  - home: CLI
  - count: 3
- [chantier] A Verifier was started before its brief was generated, twice; each did nothing and was started again: the worker's start prompt exists only as the output of the command that writes the brief, and a start without it is refused.
  - home: refusal
  - count: 2
- [chantier] Workers left their write folders: a Verifier wrote /tmp/head.diff outside them and the write guard then refused its removal ('refused: a shell write to /tmp/head.diff is outside the folders this agent may write in'); a second Verifier made a file in the temp folder: the guard refuses the outside write itself, not only the removal.
  - home: refusal
  - count: 2
- [chantier] The round 5 coder handed back while its background `just check` still ran, with no Round, Notes, Gate or Open lines; the check log stops mid-run and no gate process ran: a worker's end is refused while its background command runs.
  - home: refusal
  - count: 1
- [chantier] CR-522 ask A-1: the specification (no script, preload=none) contradicted the owner's "Au clic", found only while coding: the Spec critic checks that each stated behaviour is reachable under the stated constraints.
  - home: card line
  - count: 1
  - why not code: whether a behaviour is reachable is a judgment on the specification
- [chantier] Drivers' spend is mostly cache writes (67%), with 24 of 224 timed calls after the cache expired, from waiting on workers: Drivers write a cache that outlives a worker's run, or wait in a way that stays within its lifetime.
  - home: CLI
  - count: 24 of 224 calls

Escalations (one line each):

- [project] CR-521 escalation to round 4 (answer to A-3, Chief of Staff): EBNF error pictures counted as drawn: as the first line above.
- [project] CR-521 escalation to round 5 (O-10, user's answer to A-4): another unrecognised failure form: as the first line above.
- [project] CR-521 escalation to round 6 (O-11, user's answer to A-5): unparsable JSON or YAML with a style counted as drawn: as the first line above.
- [project] CR-521 escalation to round 7 (O-12, user's answer to A-6): a regression on suffixed start words: as the first line above.
- [chantier] CR-521 escalation to round 8 (O-13, Chief of Staff's decision on A-7): documents only: as the second line above.
- [chantier] CR-521 escalation to rounds 9 and 10 (O-14, Chief of Staff's decision on A-8): one log line: as the second line above.

## 2026-12-02: CR-524, CR-526, CR-527, CR-528, CR-529, CR-530, CR-531, CR-532, CR-533, CR-534, CR-535, CR-536, CR-537 (critic: kept 3, dropped 7)

- [chantier] A one-line CHANGELOG "PR #NNN" commit needs a round: a Driver edits no project file and the PR number exists only after `ship`, so CR-536 (round 4, A-14/O-44) and CR-528 (round 5, A-20/O-49) each took a round past the cap by ask to the Chief of Staff; one Driver predicted the number from the forge stack's numbers (568, 569), which are stack objects, not PRs, and the line was wrong: a round that carries only the PR-number line is not counted, or `ship` writes the number.
  - home: CLI
  - count: 2
  - why not code: n/a (a CLI rule on rounds)
- [chantier] Drivers ended their turn on a background command: CR-529 twice (two Drivers died with no hand-back) and the first CR-537 Driver (`gh run watch` in the background), although the take note carried the foreground rule; each needed a restart: a Driver's end is refused while a command it started runs, as for a worker.
  - home: refusal
  - count: 3
- [project] `requirements/tiers/log.md` conflicted at every restack of CR-530 and CR-534 (two moves, each sent to a conflict-resolver and an inspector), because every CR appends a dated entry at the same place of one file; CR-528 and CR-535 also took the same DIAG requirement id (DIAG-138) in parallel: write the log's entries and new requirement ids so that parallel CRs do not touch the same lines (a union merge attribute or one file per entry; an id check across open branches in `requirements-lint`).

Escalations (one line each):

- [chantier] CR-536 escalation to round 4 (A-14/O-44, Chief of Staff): the PR-number changelog line: as the first line above.
- [chantier] CR-528 escalation to round 5 (A-20/O-49, Chief of Staff): the PR-number changelog line: as the first line above.

## 2026-12-02: CR-537, CR-538, CR-539, CR-540 (critic: kept 4, dropped 1)

- [chantier] The uvx-cached chantier build lagged the checkout under the same label 0.15.1: `release go` answered "no: the release PR is the user's to merge" and `brief cr-driver` refused "roles.yaml: role cr-driver: unknown field commands; the plugin files are out of step"; only the live `uv run --no-sync --project` form unblocked it: the CLI prints a build id (commit or file hash) in `--version`, and `take`/`handoff`/briefs print the live form.
  - home: CLI
  - count: 3
  - why not code: n/a (a CLI output rule)
- [chantier] Two sessions recorded `order merged CR-538` (O-63 Foreman, O-64 Chief of Staff) and the second re-queued the CR under a new Release driver: `order merged` refuses a CR already recorded merged (it did so for CR-540: "already merged").
  - home: refusal
  - count: 1
- [chantier] A release Driver ended its turn on the heavy-CI wait because `handback --wait pipeline=<sha>` refused "CR-540 has no recorded PR" (the wait comes before the release PR exists), costing a Driver restart and the Foreman's foreground watch: let a wait on a default-branch pipeline be recorded without a PR link.
  - home: CLI
  - count: 1
- [project] Main's classic branch protection (required `checks`, strict) was read as "no branch rules" from `rules/branches` only; during the GitHub Actions outage no pull_request run started, PR 596 and release PR 597 were BLOCKED for about 30 minutes, and a hand-dispatched run did not clear `checks`: `ci.guidelines.md` names the protection API (`gh api repos/<repo>/branches/main/protection`) as the place to read the required checks and says a dispatched run does not satisfy `checks`.

## 2026-12-06: CR-540, CR-541, CR-542, CR-543, CR-544, CR-545, CR-546, CR-547 (critic: kept 10, dropped 18)

- [chantier] Storyboard approvals of the clips came as eight blocked hand-backs (A-26, A-27, A-29, A-30, A-31, A-36, A-41 and the refused-limit A-28), each trial take burning a round: a clip's trial takes should not count as rounds (only code changes do), and one storyboard question should carry all open choices.
  - evidence: events.jsonl 2080-2172, 2383, 2655; 3-done/541-clip-draw-io-and-excalidraw-drawn-from-a/work/clip
  - home: CLI
  - count: 8
- [chantier] `handback --wait approval` was refused for CR-541 with "CR-541 has no recorded PR" (the storyboard comes before the PR): same refusal as the 2026-12-02 `--wait pipeline` point, so let any wait be recorded without a PR link.
  - evidence: events.jsonl 2080
  - home: refusal
  - count: 1
- [chantier] A Driver's chantier lease showed "not confirmed" while its host task was running with a worker (CR-543, CR-545 several times, CR-547 after the reboot: 2125 minutes), and `next` asked each time to check the host and offered `take --reclaim`: have `next` read the host's task state first and say "alive" instead of due.
  - evidence: `next` output at 2026-12-04 15:28Z, 18:04Z and 2026-12-06 08:56Z; task_status of the CR-545 and CR-547 Drivers (running, pending child runs)
  - home: next: or state line
  - count: 4
- [chantier] The CR-545 r6 coder's fix-and-sweep loop ran for more than two hours; order O-122 ("cut short", the owner's word) did not stop it, the owner had to order the kill of the Driver and the coder (O-125), a fresh Driver was started on the uncommitted tree, and a `just check` the old run had started kept running in the worktree after the stop: give a coder round a stop condition in its brief (no open-ended sweep) and let the Foreman stop one worker by its id with a recorded order.
  - evidence: events.jsonl orders O-122 and O-125, CR-545 log 15:18Z and 16:00Z, 04-leftovers.md
  - home: card line
  - count: 1
- [chantier] `next` kept printing "restack owed: CR-545 moved across CR-546 (`order after`)" (twice, then "stood on CR-546's branch") after the stack plan was dropped with CR-544, while no native stack existed and CR-545's live Driver held its branch: print the restack line only when a native stack or a stack Driver exists, otherwise say a rebase note to the Driver is enough.
  - evidence: `next` output at 2026-12-04 16:00Z, 16:19Z and 2026-12-06 08:56Z; help stack-merge
  - home: next: or state line
  - count: 3
- [chantier] An ask line with 3,400 characters of gaps (A-43, A-44) has to be retyped by hand into the message to the Chief of Staff, because the printed line cannot be piped into a thread send, and for CR-545 `next` asked for `stack-ready-to-merge` while `judge` printed a `ready-to-merge` ask: offer `asks --out <file>` or a send form, and make `next` and `judge` name the same ask kind.
  - evidence: events.jsonl asks A-43, A-44 (2948, 2983); `next` and `judge CR-545` output of 2026-12-04 20:5xZ
  - home: CLI
  - count: 2
- [chantier] Refused commands this batch: `refused: C:/Users/gaeta/AppData/Local/Temp/claude/…/scratchpad/r7edit.py is a script in the scratchpad, and a script is CR work; write it in a folder this agent may write in (…)` (round 7 coder, round 8 re-inspector, script in the scratchpad); `No such tool available: Edit. Edit is not among the tools available here` (the Verifier's description pass, Edit missing from its tools); `Claude V2 adapter has no active turn for this tool request.` (the old Driver's round 5 coder): name the writable folder for scripts in the worker briefs, and give the Verifier the Edit tool or tell it to use Write.
  - evidence: CR-545 hand-back text of 2026-12-04 19:08Z and 2026-12-04 hand-back "refusals and slips" (events.jsonl 2947)
  - home: refusal
  - count: 3
- (release) [project] The changelog's performance line stayed folded without figures (the spec allowed no performance claim, the guideline asks a highlight with figures): record the measured figures with a performance change when it merges, so the release can state them.
- (release) [project] The guideline asks to poll both registries about once a minute and gives no command, while an agent may not write a sleep loop; Open VSX served 1.15.0 about 9 minutes and 1.15.1 about 13 minutes after the publish step (a 404 up to 15 minutes is normal): add the one-command form to step 6, `curl -sS -f -o /dev/null --retry 14 --retry-delay 60 --retry-all-errors <url>`, say to run it twice because the shell tool's 10 minutes cap one call, and say a 404 up to 15 minutes is normal.
- (release) [chantier] A `gh run watch` of a CI run longer than the shell tool's 10 minutes is moved to the background or returns by timeout, where the card asks for a foreground wait, so a wait had to be stopped and started again in both releases: give the card the loop-free repeat (`lease hold`, then one bounded watch, then the list of jobs) as the wait to use when a pipeline outlasts the tool's timeout.
