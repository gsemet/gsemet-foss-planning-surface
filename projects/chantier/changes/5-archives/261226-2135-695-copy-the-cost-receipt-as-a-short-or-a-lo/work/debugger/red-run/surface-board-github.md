# chantier scenario, unit surface-board on github: 406/413 checks passed

- Run: 2026-12-26 19:19:54, 1704.3 s
- Workspace: `C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3` (removed)


## 16c. The remote board: the Chantier Web's server, behind a key
    $ chantier file Board working  → exit 0
      filed .agents/changes/1-inbox/board-working; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-working --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-working (P1)
    $ chantier file Board blocked  → exit 0
      filed .agents/changes/1-inbox/board-blocked; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-blocked --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-blocked (P1)
    $ chantier file Board queued <b>bold</b> title  → exit 0
      filed .agents/changes/1-inbox/board-queued-b-bold-b-title; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-queued-b-bold-b-title --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-queued-b-bold-b-title (P1)
    $ chantier file Board last  → exit 0
      filed .agents/changes/1-inbox/board-last; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-last --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-last (P1)
    $ chantier file Board backlog item  → exit 0
      filed .agents/changes/1-inbox/board-backlog-item; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-backlog-item --priority P2  → exit 0
      triaged .agents/changes/2-backlog/P2/board-backlog-item (P2)
    $ chantier file Board ready item  → exit 0
      filed .agents/changes/1-inbox/board-ready-item; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-ready-item --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-ready-item (P1)
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-ready-item --ready  → exit 0
      triaged .agents/changes/3-ready/board-ready-item
    $ chantier file Board inbox item  → exit 0
      filed .agents/changes/1-inbox/board-inbox-item; write the intent and grill the CR here
    $ chantier open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-working C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-blocked C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-queued-b-bold-b-title C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-last --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 4 CRs, 2 slots, parallel, steering direct
      next: complete the brief .agents/changes/4-batch/brief.md, then steer it yourself
      CR-101 Board working: 2-backlog/P1/board-working -> 4-batch/1-pending/101-board-working
      CR-102 Board blocked: 2-backlog/P1/board-blocked -> 4-batch/1-pending/102-board-blocked
      CR-103 Board queued <b>bold</b> title: 2-backlog/P1/board-queued-b-bold-b-title -> 4-batch/1-pending/103-board-queued-b-bold-b-title
      CR-104 Board last: 2-backlog/P1/board-last -> 4-batch/1-pending/104-board-last
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 13 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 13
    $ chantier seat take s-1 --env remote --title [Remote] 💬 Proj · CoS --link link-s1  → exit 0
      seat s-1
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 13 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 13
      another session wrote 1-inbox/board-working (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/board-working (moved from 1-inbox/board-working); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/board-blocked (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/board-blocked (moved from 1-inbox/board-blocked); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/board-queued-b-bold-b-title (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/board-queued-b-bold-b-title (moved from 1-inbox/board-queued-b-bold-b-title); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/board-last (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/board-last (moved from 1-inbox/board-last); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/board-backlog-item (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P2/board-backlog-item (moved from 1-inbox/board-backlog-item); for the Chief of Staff: tell the user, act on nothing
      and 3 more arrivals: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 10
    $ chantier foreman set uuid-chief --epoch 1  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier foreman transcript uuid-chief --epoch 1  → exit 0
      transcript uuid-chief
    $ chantier take CR-101 --epoch 1  → exit 0
      took CR-101 (1 of 2 slots held), lease 1 until 18:02:42 UTC
      CR-101 "Board working" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-101 branch chantier/batch-01/cr-101-board-working base origin/main; not created yet: a Driver creates it first
      PR: none; head -
      rounds: 0 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      lease: 1 (pass --lease 1 on your commands, each renews it; at a wake that runs none: lease CR-101 renew --lease 1)
      brief: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" brief cr-driver CR-101 --lease 1 --batch batch-01
      next: run it; pass its output above `=== start`, unchanged, as the Driver's whole prompt, and start it with the model and effort of the start block
    $ chantier agents set CR-101 agent-CR-101 --epoch 1  → exit 0
      CR-101 → agent-CR-101
    $ chantier brief cr-driver CR-101 --lease 1 --batch batch-01  → exit 0
      chantier cr-driver for CR-101 "Board working" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-101 branch chantier/batch-01/cr-101-board-working base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.git/chantier/briefs/proj/batch-01/CR-101-cr-driver.md whole, first.
      === start (not part of the prompt)
      agent: chantier:cr-driver
      model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      effort: medium
- [x] the `brief:` command `take CR-101` prints gives the cr-driver's short prompt and writes its brief in the git folder, with the card, the floor, the facts and the host rows
- [x] `take CR-101`'s cr-driver prompt is four lines, with the worktree line and one `writes:` line: the CR folder
- [x] `take CR-101`'s cr-driver prompt's brief holds the `Rewrites:` line with the CR's branch and lease, between `writes:` and `Steering:`
    $ chantier take CR-102 --epoch 1  → exit 0
      took CR-102 (2 of 2 slots held), lease 1 until 18:02:53 UTC
      CR-102 "Board blocked" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/102-board-blocked/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/102-board-blocked (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/102-board-blocked/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/102-board-blocked/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-102 branch chantier/batch-01/cr-102-board-blocked base origin/main; not created yet: a Driver creates it first
      PR: none; head -
      rounds: 0 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-102 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-102 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-102 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-102 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      lease: 1 (pass --lease 1 on your commands, each renews it; at a wake that runs none: lease CR-102 renew --lease 1)
      brief: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" brief cr-driver CR-102 --lease 1 --batch batch-01
      next: run it; pass its output above `=== start`, unchanged, as the Driver's whole prompt, and start it with the model and effort of the start block
    $ chantier agents set CR-102 agent-CR-102 --epoch 1  → exit 0
      CR-102 → agent-CR-102
    $ chantier brief cr-driver CR-102 --lease 1 --batch batch-01  → exit 0
      chantier cr-driver for CR-102 "Board blocked" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/102-board-blocked
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-102 branch chantier/batch-01/cr-102-board-blocked base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.git/chantier/briefs/proj/batch-01/CR-102-cr-driver.md whole, first.
      === start (not part of the prompt)
      agent: chantier:cr-driver
      model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      effort: medium
- [x] the `brief:` command `take CR-102` prints gives the cr-driver's short prompt and writes its brief in the git folder, with the card, the floor, the facts and the host rows
- [x] `take CR-102`'s cr-driver prompt is four lines, with the worktree line and one `writes:` line: the CR folder
- [x] `take CR-102`'s cr-driver prompt's brief holds the `Rewrites:` line with the CR's branch and lease, between `writes:` and `Steering:`
    $ chantier round CR-101 --note edit board1.py --lease 1  → exit 0
      round 1 of 3 for CR-101
      CR-101 "Board working" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes/4-batch/2-actives/101-board-working/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-101 branch chantier/batch-01/cr-101-board-working base origin/main
      PR: none; head -
      rounds: 1 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      context: not measured (no transcript found for agent agent-CR-101); autocompact 300000 (Claude Code compacts), maximum 400000
      next: the round's Coder, then its reviews; commit in C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj.worktrees\batch-01-CR-101; then the hand-back: chantier.yaml names no long gate: the hand-back takes --no-gate "<the project's rule>"
    $ chantier gate CR-101 tests  → exit 0
      pass "C:\Users\gaeta\Projets\chantier.worktrees\batch-37-CR-695\.venv\Scripts\python.exe" -m compileall -q . at 8dd67d8
      log C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\4-batch\2-actives\101-board-working\work\gates\20261226-185313.log
      next: `push CR-101 --lease 1` (origin/chantier/batch-01/cr-101-board-working is not pushed)
    $ gh pr create --base main…  → exit 0
    $ chantier ship CR-101 https://github.com/acme/demo/pull/40 --lease 1  → exit 0
      recorded https://github.com/acme/demo/pull/40 (base main, head 8dd67d8, out of draft)
      off: no state was recorded before this move (`phase <cr> rebase`): it is not proved clean; a delta inspection is owed
      next: CI on https://github.com/acme/demo/pull/40 at 8dd67d8: green, start the Verifier at 8dd67d8; red, a new round (`round CR-101 --lease 1`)
    $ chantier handback CR-102 blocked question: which colour? --lease 1  → exit 0
      [driver CR-102→foreman] hand-back blocked question: which colour?
      CR-102 blocked; the Foreman asks the Chief of Staff
      next: send the hand-back line above to the Chief of Staff; nothing else is due from you
      driver-hand-back: A Driver's final report to a Foreman's Desktop session (proved)
        For a steering session of Claude Desktop (id `local_…`), a Driver sends one message: its final report, by `SubagentHandback`, at its end.
        Before its end a background subagent has no means to reach that session, and `SendMessage` to `main` does not reach it.
        The report's first line is the hand-back line, then every other line due (`anomaly`, `push`), one per line, as the cards word them.
        An `anomaly` is recorded when it happens: `$CHANTIER note <cr> "anomaly: <text>"`.
      driver-messages-steering-direct: A Driver messages its steering session in direct mode (untested)
        Direct mode run from Claude Desktop: the final report only, as `driver-hand-back` says, once, at the Driver's end.
        Direct mode run from a terminal or VS Code: `SendMessage` to `main`, and the `Steering:` line names it.
        This path was never tried for real here.
    $ chantier status --refresh --epoch 1  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/2 queued 2 foreman uuid-chief e1 heartbeat 0 min spent $0.00, 0 min old
      batch: shape parallel; slots 1/2; steering direct (the Chief of Staff); rounds 3; budget none (spent $0.00); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 4 CRs: 1 working, 1 blocked, 2 queued; started 2 min ago; spent $0.00; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 working r1/3 https://github.com/acme/demo/pull/40 | long gate passed 8dd67d8 | step: CI | -
      CR-102 blocked r0/3 - | long gate - | step: waits for the user | blocked: question: which colour? | -
      CR-103 queued r0/3 - | long gate - | -
      CR-104 queued r0/3 - | long gate - | -
      activity CR-101 not measured
      spent $0.00
      another session wrote 1-inbox/board-ready-item (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/board-ready-item (moved from 1-inbox/board-ready-item); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/board-inbox-item (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 13 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 13
- [x] `board` on a loopback address with `--port 0` prints the picked port and the link with its key, then its file-watch line, and nothing else
- [x] the key is kept in the git folder's `chantier/board.json`
- [x] with no key `/`, `/api/board`, a static file and a file answer 401
- [x] `/?k=<key>` answers 303 with the cookie (HttpOnly, SameSite=Lax) and a relative `Location` with no `k`
- [x] a wrong key answers 401 and sets no cookie
- [x] the 303 is relative and keeps a query with spaces and non-ASCII letters, encoded
- [x] `DELETE` with the good key answers 405 and no cookie
- [x] `PUT` with only `?k` answers 401 (a write needs the cookie or the header) and no cookie
- [x] `PUT` with a bad key answers 401
- [x] the key in the `X-Chantier-Board-Key` header opens the API, with no cookie
- [x] `GET /` with the cookie is HTML in UTF-8, its policy `script-src 'self'` with no `unsafe-inline`, nothing sniffed
- [x] `js/main.js` answers as text/javascript with an ETag
- [x] the policy allows scripts, styles, images and fetches from `'self'` only
- [x] every module and stylesheet the page loads answers 200 with its JavaScript or CSS type
- [x] a static file asked again with its ETag answers 304
- [x] `board.get`: one project, `surface: false`, the seat counted
- [x] a board of an in-project folder has `plansync: {state: off}`, no `autosync` key, and runs no planning sync
- [x] `state` holds each CR of the batch with its `label` as STATUS.json says it, and the fields the views need
- [x] the read data names `phase` (`CI`, `waits for the user`) and `next_to_start` on the queued CR of the lowest order with nothing to wait for, and on none once the budget is spent
- [x] with the budget spent no CR is next to start
- [x] it holds the inbox, `P2` and `3-ready` items with their `grill`, and a title's markup comes back as text
- [x] a title written with a byte-order mark is cleaned of it
- [x] `project.state` asked again with its `rev` answers `changed: false` with the same rev
- [x] a stale `rev` gets the state again
- [x] `tree` lists a CR folder's files, nested ones included, and no lock
- [x] `file` gives the specification as text
- [x] `file` gives an image with its type
- [x] `file` answers 404 for a path outside the planning folder, an absolute one, a missing one and a lock file
- [x] `costs.recompute` answers 202
- [x] `costs.get` then gives a live figure equal to the one `status --refresh` recorded from the same transcripts
- [x] the live figure carries the receipt: its split adds up to `spent_usd` within a cent
- [x] a call with the cookie from a foreign `Origin` answers 401
- [x] a call with the key in the header from a foreign `Origin` is accepted
- [x] `PUT` answers 405
    $ chantier live --once  → exit 0
      Chantier Live  C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes  v0.19.0  ws  live  202…
      working 1  ready 0  held 1  done 0
      ╭─ ▸ Flow ─────────────────────────────────────────────────────────────────╮╭─ Ready ──────────────────────────────────╮
      │ Time           Who             Event                                     ││ PR CR State Age Title                    │
      │ 12-26 18:54:01 driver          handback CR-102 blocked question: which … ││ no PR ready                              │
      │ 12-26 18:53:51 driver          ship CR-101 https://github.com/acme/demo… │╰──────────────────────────────────────────╯
      │ 12-26 18:53:18 driver          gate CR-101 pass                          │╭─ Tasks ──────────────────────────────────╮
      │ 12-26 18:53:03 driver          round CR-101 r1 edit board1.py            ││ State    Task                            │
      │ 12-26 18:52:53 foreman         take CR-102                               ││ working  CR-101  Board working           │
      │ 12-26 18:52:43 foreman         take CR-101                               ││          lease 08:48  round 1/3  CI      │
      │ 12-26 18:52:21 chief-of-staff  open                                      ││ blocked  CR-102  Board blocked           │
      │ 12-26 18:52:21 chief-of-staff  add CR-104                                ││          question: which colour?         │
      │ 12-26 18:52:21 chief-of-staff  add CR-103                                ││                                          │
      │ 12-26 18:52:21 chief-of-staff  add CR-102                                ││                                          │
      │ 12-26 18:52:21 chief-of-staff  add CR-101                                ││                                          │
      ╰──────────────────────────────────────────────────────────────────────────╯╰──────────────────────────────────────────╯
      Ctrl-C to quit
- [x] `live --once` exits 0 and shows the working CR in Tasks and `working 1` in the header
    $ chantier live --once --transport http  → exit 0
      Chantier Live  C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/proj/.agents/changes  v0.19.0  http  live  2…
      working 1  ready 0  held 1  done 0
      ╭─ ▸ Flow ─────────────────────────────────────────────────────────────────╮╭─ Ready ──────────────────────────────────╮
      │ Time           Who             Event                                     ││ PR CR State Age Title                    │
      │ 12-26 18:54:01 driver          handback CR-102 blocked question: which … ││ no PR ready                              │
      │ 12-26 18:53:51 driver          ship CR-101 https://github.com/acme/demo… │╰──────────────────────────────────────────╯
      │ 12-26 18:53:18 driver          gate CR-101 pass                          │╭─ Tasks ──────────────────────────────────╮
      │ 12-26 18:53:03 driver          round CR-101 r1 edit board1.py            ││ State    Task                            │
      │ 12-26 18:52:53 foreman         take CR-102                               ││ working  CR-101  Board working           │
      │ 12-26 18:52:43 foreman         take CR-101                               ││          lease 08:44  round 1/3  CI      │
      │ 12-26 18:52:21 chief-of-staff  open                                      ││ blocked  CR-102  Board blocked           │
      │ 12-26 18:52:21 chief-of-staff  add CR-104                                ││          question: which colour?         │
      │ 12-26 18:52:21 chief-of-staff  add CR-103                                ││                                          │
      │ 12-26 18:52:21 chief-of-staff  add CR-102                                ││                                          │
      │ 12-26 18:52:21 chief-of-staff  add CR-101                                ││                                          │
      ╰──────────────────────────────────────────────────────────────────────────╯╰──────────────────────────────────────────╯
      Ctrl-C to quit
- [x] `live --once --transport http` exits 0 and shows the working CR in Tasks and `working 1` in the header
- [x] `live --once` wrote nothing: the planning folder's git status and its journal are unchanged
- [x] nothing was written in the planning folder, its files, sizes and times, nor its git status
- [x] `backlog.move` to P2 moves the folder and says so in the journal
- [x] `backlog.move` to 3-ready moves the folder and says so in the journal
- [x] `backlog.move` to inbox moves the folder and says so in the journal
- [x] a move to the item's own column writes nothing
- [x] a move of '4-batch-item', not in the backlog, is refused
- [x] a move of '../x', not in the backlog, is refused
- [x] a move of 'board-working', not in the backlog, is refused
- [x] the three moves made one `board@1` line each in the project's `forge-journal.jsonl` and the refused ones none; git ignores the file
- [x] `backlog.new` files the text byte for byte in 1-inbox
- [x] a second idea with the same slug is refused: already exists
- [x] `GET file` of a text file carries the SHA-256 of its bytes
- [x] `backlog.file` with the right hash writes the text and keeps CRLF
- [x] `backlog.file` with the old hash answers 409 and changes nothing
- [x] an edit of STATUS.md, `..`, a non-Markdown file, a batch CR or an archive slug is refused and writes nothing
- [x] `backlog.next_batch` writes next-batch.json with the sorted slugs of 3-ready
- [x] labels and a group show in the state, with the next batch and the journal count
- [x] a post-it moved alone leaves its group
- [x] the journal file is ignored by git
- [x] `journal.rescan` empties the journal
- [x] `backlog.move` to `running-batch` writes the mark naming the batch and moves no folder
- [x] it appends one `board@1` line with the action `running-batch`
- [x] `project.state` shows the item with `running_batch` naming the batch
    $ chantier status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/2 queued 2 foreman uuid-chief e1 heartbeat 1 min spent $0.00, 1 min old
      batch: shape parallel; slots 1/2; steering direct (the Chief of Staff); rounds 3; budget none (spent $0.00); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      running batch: 1 CRs marked, not joined: 2-backlog/P4/board-inbox-item (specifying)
      last closed: none
      forge reader: PID 33072, the Chantier Board, last read 2026-12-26T17:55:04Z
      figures: 4 CRs: 1 working, 1 blocked, 2 queued; started 3 min ago; spent $0.00; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 33072, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:49355/?k=G1oNFZsNlmlIZzuKHNIazFzIKuYn31FZIwKtXwZiiEc (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 working r1/3 https://github.com/acme/demo/pull/40 | long gate passed 8dd67d8 | step: CI | -
      CR-102 blocked r0/3 - | long gate - | step: waits for the user | blocked: question: which colour? | -
      CR-103 queued r0/3 - | long gate - | -
      CR-104 queued r0/3 - | long gate - | -
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 23 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 23
- [x] `status` lists the CR on its `running batch:` line
- [x] a CR whose grill has only answers is marked too, 200, and no folder moves
- [x] a drop of it on its own column clears the mark
- [x] the marked CR moved back to `P2` loses its mark
- [x] a write with no key answers 401
- [x] a write with the cookie from a foreign `Origin` answers 401
- [x] a write whose body is not JSON answers 415
- [x] `prs.get` with no key answers 401
- [x] a read of the PRs: nothing was written in the planning folder but `forge-journal.jsonl`, nor its git status
- [x] `prs.get` holds one row per CR with a PR, read on the forge, none with a PR missing
- [x] a row has the PR, its CR and its title, and is ready now only when the record says the CR is to review and the forge agrees
- [x] a second read: nothing was written in the planning folder but `forge-journal.jsonl`, nor its git status
- [x] a PR merged on the forge and not in the record says so, with the branch it went into
- [x] a conflicting PR, a draft and a PR with no check run yet are told apart; a check the forge has not computed is `being checked`, never `none`
- [x] the merge the board saw is one line of `forge-journal.jsonl`, once, never published
- [x] a second read of the same merge writes no second line
    $ chantier status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/2 queued 2 foreman uuid-chief e1 heartbeat 1 min spent $0.00, 1 min old
      batch: shape parallel; slots 1/2; steering direct (the Chief of Staff); rounds 3; budget none (spent $0.00); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      last closed: none
      forge reader: PID 33072, the Chantier Board, idle (no client subscribed); its last read of the forge is 2026-12-26T17:55:04Z, so a merge since then is not shown here
      figures: 4 CRs: 1 working, 1 blocked, 2 queued; started 3 min ago; spent $0.00; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 33072, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:49355/?k=G1oNFZsNlmlIZzuKHNIazFzIKuYn31FZIwKtXwZiiEc (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 working r1/3 https://github.com/acme/demo/pull/40 | long gate passed 8dd67d8 | step: CI | -
      CR-102 blocked r0/3 https://github.com/acme/demo/pull/902 | long gate - | step: waits for the user | blocked: question: which colour? | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/903 | long gate - | -
      CR-104 queued r0/3 https://github.com/acme/demo/pull/904 | long gate - | -
      forge saw merged: CR-101 https://github.com/acme/demo/pull/40 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 27 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 27
- [x] `status` prints the `forge saw merged` line for the Chief of Staff
    $ chantier status --refresh --batch batch-01 --epoch 1  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/2 queued 2 foreman uuid-chief e1 heartbeat 0 min (1 min since the last) spent $0.00, 0 min old
      batch: shape parallel; slots 1/2; steering direct (the Chief of Staff); rounds 3; budget none (spent $0.00); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      last closed: none
      forge reader: PID 33072, the Chantier Board, idle (no client subscribed); its last read of the forge is 2026-12-26T17:55:04Z, so a merge since then is not shown here
      figures: 4 CRs: 1 working, 1 blocked, 2 queued; started 3 min ago; spent $0.00; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 33072, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:49355/?k=G1oNFZsNlmlIZzuKHNIazFzIKuYn31FZIwKtXwZiiEc (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 working r1/3 https://github.com/acme/demo/pull/40 | long gate passed 8dd67d8 | step: CI | -
      CR-102 blocked r0/3 https://github.com/acme/demo/pull/902 | long gate - | step: waits for the user | blocked: question: which colour? | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/903 | long gate - | -
      CR-104 queued r0/3 https://github.com/acme/demo/pull/904 | long gate - | -
      forge saw merged: CR-101 https://github.com/acme/demo/pull/40 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
      activity CR-101 not measured
      spent $0.00
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 27 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 27
- [x] the Foreman's heartbeat `status --refresh --batch --epoch` prints it too and the batch's orders are unchanged
    $ chantier order merged CR-101 --epoch 1  → exit 0
      merged CR-101: moved to 3-done
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-103, CR-104 (`take CR-103 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one
    $ chantier status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 2 foreman uuid-chief e1 heartbeat 0 min spent $0.00, 0 min old
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent $0.00); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      last closed: none
      forge reader: PID 33072, the Chantier Board, idle (no client subscribed); its last read of the forge is 2026-12-26T17:55:04Z, so a merge since then is not shown here
      figures: 4 CRs: 1 merged, 1 blocked, 2 queued; started 3 min ago; spent $0.00; no merged CR priced yet
      merged in this batch (1 of 4):
        CR-101 Board working | https://github.com/acme/demo/pull/40 | - | 2026-12-26T17:55:37Z
      server: running, PID 33072, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:49355/?k=G1oNFZsNlmlIZzuKHNIazFzIKuYn31FZIwKtXwZiiEc (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 merged r1/3 https://github.com/acme/demo/pull/40 | long gate passed 8dd67d8 | -
      CR-102 blocked r0/3 https://github.com/acme/demo/pull/902 | long gate - | step: waits for the user | blocked: question: which colour? | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/903 | long gate - | -
      CR-104 queued r0/3 https://github.com/acme/demo/pull/904 | long gate - | -
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 27 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 27
- [x] `status` no longer prints the line once the merge is recorded, the file untouched
- [x] `order merged` makes the disagreement go
- [x] with every PR merged or closed the page says all done
    $ chantier file Board late arrival  → exit 0
      filed .agents/changes/1-inbox/board-late-arrival; write the intent and grill the CR here
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\1-inbox\board-late-arrival --priority P1  → exit 0
      triaged .agents/changes/2-backlog/P1/board-late-arrival (P1)
    $ chantier order add --note C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-late-arrival  → exit 0
      [chief-of-staff→foreman] order O-2: add C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\proj\.agents\changes\2-backlog\P1\board-late-arrival
      added CR-105, queued
- [x] a CR added after the page was all done brings a new row, and the page is not all done
- [x] the page only read the forge: every call is an `api graphql` query, none a mutation
- [x] the WebSocket with the cookie from the board's own origin gets `welcome`: protocol 1, the ops and topics of `protocol.OPS` and `protocol.TOPICS`, the server's PID as the probe's
- [x] `GET /api/board` holds the probe's fields only, `protocols: [1]`
- [x] a route of the versions before protocol 1 answers 404, a `POST` with the cookie too
- [x] a `project` subscription answers `result` 200, then an `event` with the state and its rev
    $ chantier file Scenario socket idea  → exit 0
      filed .agents/changes/1-inbox/scenario-socket-idea; write the intent and grill the CR here
- [x] `chantier file` in the same project reaches the subscriber as an event with a new rev within the push loop's look plus 2 s (1.1 s)
- [x] `backlog.move` over the WebSocket moves the folder and writes exactly one `board@1` line
- [x] an `events` subscription gets that line, with its `seq`
- [x] over HTTP `board.get` answers the board with `X-Chantier-Now`
- [x] over HTTP `backlog.move` writes (the folder is back in the inbox)
    $ chantier file Scenario poll idea  → exit 0
      filed .agents/changes/1-inbox/scenario-poll-idea; write the intent and grill the CR here
- [x] a long-poll over HTTP answers with the project's event once `chantier file` ran
- [x] the cookie from a foreign origin: HTTP 401 and no socket on the upgrade
- [x] the key in a header from a foreign origin is accepted, over the WebSocket and over HTTP
- [x] a `hello` with a wrong key gets an `error` frame `key` and the close code 4401
- [x] a second `board` on the same address says it is running, with the same link and its file-watch line, exit 0
    $ chantier seat take s-2 --over s-1  → exit 0
      seat s-2
      title: none given; this session's title is "[Battle] 💬 Proj · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take s-2 --title "[Battle] 💬 Proj · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 31 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 31
- [x] when the seat moves the board stops by itself, exit 0
- [x] the board stopping closes the open WebSocket with 1001 (going away)
- [x] a board for the new seat starts on the same port with the same link
- [x] `board --seat s-3` registers the seat on the running board
    $ chantier seat take s-3 --over s-2  → exit 0
      seat s-3
      title: none given; this session's title is "[Battle] 💬 Proj · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take s-3 --title "[Battle] 💬 Proj · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 31 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 31
- [x] the seat moving from s-2 to s-3 keeps the board running
- [x] a second `board --port 0` with a live board of the repository prints `board already running at` its link and its file-watch line, exit 0, and starts none
- [x] `board --ui none` on a running board prints `board already running at` its link and the `--ui not applied` line, exits 0, and the board still serves the shipped client
- [x] the live board's `board` entry in `board.json` names its PID, port and version, and `/api/board` answers the same PID
    $ chantier seat take s-4 --over s-3  → exit 0
      seat s-4
      title: none given; this session's title is "[Battle] 💬 Proj · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take s-4 --title "[Battle] 💬 Proj · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 31 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 31
- [x] the board whose seats are gone stops by itself, with no request of ours
- [x] a board that stops removes its `board` and `forge` entries from `board.json`, the key stays
- [x] `board --ui <folder>` serves that folder's `index.html` at `/` with the policy, its `app.js` as JavaScript, none of the shipped client's files, and the API
- [x] `board --ui none` answers 404 with the line naming the API's doc outside `/api/`, the API answers, and `board.get` over HTTP gives 200
- [x] `board --ui` naming a folder with no `index.html` exits 1 with the one line, prints no start line and records no board
    $ chantier seat take s-5 --over s-4  → exit 0
      seat s-5
      title: none given; this session's title is "[Battle] 💬 Proj · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take s-5 --title "[Battle] 💬 Proj · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 31 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 31
- [x] a board started by hand registers a session's seat and keeps serving when that session goes
    $ chantier live --once  → exit 4
      stderr: error: live: no board runs for this surface: start one with chantier board (or chantier web), or pass --url <link>
- [x] once the board has stopped, `live --once` exits 4: no board runs for this surface
- [x] a port held by another program exits 4 with one `board not started` line naming the port and `--port`
- [x] an address beyond this machine prints the second line, the link in the first
- [x] `board --port 0` with no `--host` and no `chantier.yaml` listens on 127.0.0.1: its first line is the link on 127.0.0.1, it opens, `board.json` records that host, and only the file-watch line follows
- [x] a second `board --new-key` on a running board prints `board already running at` a link with another key: the first link answers 401, the new one 303 with a cookie of `Max-Age=2592000`
- [x] `board.host: network` in chantier.yaml with `--port 0`: either the link on a network address (`board.json` records 0.0.0.0, then the `on this machine:` link, then the `board: listens on the local network (` line), or the link on 127.0.0.1 and the `no local network address found` line
- [x] `--clock` fixes `now` in the answers and in `X-Chantier-Now`
- [x] `board.port` of chantier.yaml sets the port of a board with no option
    $ chantier playbook  → exit 2
      playbook: the configuration (chantier.yaml) is not valid (1 problems)
      chantier.yaml:3: board: "port" is an integer from 1 to 65535, found "abc"
    $ chantier board --port 0  → exit 2
      stderr: error: chantier.yaml:3: board: "port" is an integer from 1 to 65535, found "abc"
- [x] an invalid `board` (port: abc) is reported by `playbook` with its line, and the board refuses to start with it
    $ chantier playbook  → exit 2
      playbook: the configuration (chantier.yaml) is not valid (1 problems)
      chantier.yaml:3: board: unknown key "color": one of host, port
    $ chantier board --port 0  → exit 2
      stderr: error: chantier.yaml:3: board: unknown key "color": one of host, port
- [x] an invalid `board` (color: red) is reported by `playbook` with its line, and the board refuses to start with it
    $ chantier playbook  → exit 2
      playbook: the configuration (chantier.yaml) is not valid (1 problems)
      chantier.yaml:2: board: "host" is network (this machine's local network address, found at each start); a fixed address goes in --host, for one start
    $ chantier board --port 0  → exit 2
      stderr: error: chantier.yaml:2: board: "host" is network (this machine's local network address, found at each start); a fixed address goes in --host, for one start
- [x] a fixed `board.host` (127.0.0.1) in chantier.yaml is refused by `playbook` and by `board`, exit 2, with the message pointing to `--host`
    $ chantier playbook  → exit 2
      playbook: the configuration (chantier.yml) is not valid (1 problems)
      chantier.yml:3: board: "port" is an integer from 1 to 65535, found "abc"
- [x] `chantier.yml` alone is read like `chantier.yaml`: its problem names it, with its line
    $ chantier playbook  → exit 2
      playbook: the configuration (chantier.yaml, chantier.yml) is not valid (1 problems)
      chantier.yaml and chantier.yml are both present: keep one
- [x] `chantier.yaml` and `chantier.yml` together exit 2, naming both
    $ chantier seat leave s-5  → exit 0
      seat none
    $ chantier seat leave s-2  → exit 0
      seat none
    $ chantier seat leave s-1  → exit 0
      seat none

## 16d. The forge reader: the Chantier Board reads the forge, `chantier watch` subscribes
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project other init  → exit 0
      exists  projects/other/project.md
      exists  projects/other/checkout.yml
      created projects/other/chantier.yaml
      created projects/other/changes/1-inbox
      created projects/other/changes/2-backlog
      created projects/other/changes/3-ready
      created projects/other/changes/4-batch/1-pending
      created projects/other/changes/4-batch/2-actives
      created projects/other/changes/4-batch/3-done
      created projects/other/changes/5-archives
      created projects/other/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface-origin.git, projects/other
      propose README.md: | [other](projects/other/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Hub A1  → exit 0
      filed projects/demo/changes/1-inbox/hub-a1; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a1 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a1 (P1)
    $ chantier --project demo file Hub A2  → exit 0
      filed projects/demo/changes/1-inbox/hub-a2; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a2 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a2 (P1)
    $ chantier --project demo file Hub A3  → exit 0
      filed projects/demo/changes/1-inbox/hub-a3; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a3 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a3 (P1)
    $ chantier --project demo file Hub A4  → exit 0
      filed projects/demo/changes/1-inbox/hub-a4; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a4 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a4 (P1)
    $ chantier --project demo file Hub A5  → exit 0
      filed projects/demo/changes/1-inbox/hub-a5; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a5 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a5 (P1)
    $ chantier --project demo file Hub A6  → exit 0
      filed projects/demo/changes/1-inbox/hub-a6; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\1-inbox\hub-a6 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/hub-a6 (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a1 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a2 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a3 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a4 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a5 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\2-backlog\P1\hub-a6 --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 6 CRs, 2 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Hub A1: 2-backlog/P1/hub-a1 -> 4-batch/1-pending/101-hub-a1
      CR-102 Hub A2: 2-backlog/P1/hub-a2 -> 4-batch/1-pending/102-hub-a2
      CR-103 Hub A3: 2-backlog/P1/hub-a3 -> 4-batch/1-pending/103-hub-a3
      CR-104 Hub A4: 2-backlog/P1/hub-a4 -> 4-batch/1-pending/104-hub-a4
      CR-105 Hub A5: 2-backlog/P1/hub-a5 -> 4-batch/1-pending/105-hub-a5
      CR-106 Hub A6: 2-backlog/P1/hub-a6 -> 4-batch/1-pending/106-hub-a6
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12
    $ chantier --project demo foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project other file Hub B1  → exit 0
      filed projects/other/changes/1-inbox/hub-b1; write the intent and grill the CR here
    $ chantier --project other triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\other\changes\1-inbox\hub-b1 --priority P1  → exit 0
      triaged projects/other/changes/2-backlog/P1/hub-b1 (P1)
    $ chantier --project other open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\other\changes\2-backlog\P1\hub-b1 --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief projects/other/changes/4-batch/brief.md, then steer it yourself
      CR-101 Hub B1: 2-backlog/P1/hub-b1 -> 4-batch/1-pending/101-hub-b1
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/other" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/other" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/other" watch --once --after 2
    $ chantier --project other foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo seat take sess-a  → exit 0
      seat sess-a
      title: none given; this session's title is "[Battle] 💬 Demo · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-a --title "[Battle] 💬 Demo · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12
      planning sync: synced, never pushed
      another session wrote 1-inbox/hub-a1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a1 (moved from 1-inbox/hub-a1); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-a2 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a2 (moved from 1-inbox/hub-a2); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-a3 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a3 (moved from 1-inbox/hub-a3); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-a4 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a4 (moved from 1-inbox/hub-a4); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-a5 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a5 (moved from 1-inbox/hub-a5); for the Chief of Staff: tell the user, act on nothing
      and 2 more arrivals: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 10
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 6 CRs: 1 ready, 5 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      another session wrote 1-inbox/hub-a6 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-a6 (moved from 1-inbox/hub-a6); for the Chief of Staff: tell the user, act on nothing
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 6 CRs: 1 ready, 5 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12
- [x] `status` of a running batch with no watcher names the forge reader (none yet) and ends with the `watch: not running` line and the command to run, no `watch: chantier watch` line
    $ chantier --project demo watch --after 17  → exit 1
      stderr: error: watch: --after 17 is past the journal's end (12)
- [x] `watch --after` past the journal's end exits 1
- [ ] with no board, A's watcher (its session holds A's seat) starts one, detached: its start line names the PID `board.json` names, then the board's file-watch line — watch: a chantier board 0.19.0 (PID 58116) holds this surface at 127.0.0.1:58522 and does not answer: stop it (taskkill /PID 58116 /T /F), then run board again None
- [ ] the board a watcher starts runs `board --seat <session> --stop-idle` (its command line) — []
- [ ] B's watcher subscribes to the same board and starts none — watch: other from cursor 2 for project, session:uuid-chief
- [ ] the `forge` entry of `board.json` names the board's PID, no watcher's (no watcher holds `board-forge.lock`), and a read per project of the surface — {'pid': 58116, 'version': '0.19.0', 'source': 'C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier', 'started': '2026-12-26T18:01:15Z', 'projects': {'demo': {'read_at': '2026-12-26T18:03:24Z', 'error': None, 'error_at': None, 'waits_unseen': [], 'merged': []}, 'other': {'read_at': '2026-12-26T18:03:24Z', 'error': None, 'error_at': None, 'waits_unseen': [], 'merged': []}}}
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 35 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, last read 2026-12-26T18:03:25Z
      figures: 6 CRs: 1 ready, 5 queued; started 4 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12
- [x] `status` names the forge reader's PID while it runs
- [ ] while the session's watchers run, `status` holds the `pull path` line and no `watch: not running` line — ['batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown', 'batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)', 'planning sync: pending, 35 paths changed since 19:01, 0 commits to push', 'other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers', 'last closed: none', 'forge reader: PID 58116, the Chantier Board, last read 2026-12-26T18:03:25Z', 'figures: 6 CRs: 1 ready, 5 queued; started 4 min ago; spent unknown; no merged CR priced yet', 'merged in this batch: none yet', 'server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)', 'watcher: not running', 'CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -', 'CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -', 'CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -', 'CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -', 'CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -', 'CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -', 'handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`', 'watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 12 --stream; after the user\'s no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 12']
- [x] each cycle makes one `api graphql` call per project with an open PR: every call names one project's PRs, and no more than one forge reader's worth were made
- [ ] A's watcher ends with the `forge saw merged` line and its cursor — []
- [ ] the journal holds the merge once, written by the forge reader, and git ignores the file — []
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 35 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, last read 2026-12-26T18:03:27Z
      figures: 6 CRs: 1 ready, 5 queued; started 4 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      forge saw merged: CR-101 https://github.com/acme/demo/pull/910 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 13 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 13
- [x] after A's watcher ended and before it is restarted, `status` ends with the `watch: not running` line and the journal's last seq
- [x] B's watcher keeps running and the board keeps reading the forge, for B's PRs too
- [x] the forge reader changed neither project's `batch.json` nor `events.jsonl`
- [x] a watcher started with `--for role:griller` lists its subscription
- [x] a watcher restarted with `--after 1` subscribes, starts no board and replays nothing
- [x] two merges within the quiet give one end with both lines
- [x] the `--for role:griller` watcher, the merge being for the project, ends with the same lines
- [x] a ready PR's failing checks end the watcher with the `forge saw checks red` line
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 5 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 35 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, last read 2026-12-26T18:04:10Z
      figures: 6 CRs: 1 ready, 5 queued; started 5 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      forge saw merged: CR-101 https://github.com/acme/demo/pull/910 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
      forge saw merged: CR-102 https://github.com/acme/demo/pull/911 into main at 2026-11-16T10:01:00Z; for the steering session: order merged CR-102
      forge saw merged: CR-103 https://github.com/acme/demo/pull/912 into main at 2026-11-16T10:01:30Z; for the steering session: order merged CR-103
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 16 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 16
- [x] `status` does not print the checks-red line, and prints the three merges
    $ chantier --project demo order merged CR-101 --epoch 1 --batch batch-01  → exit 0
      merged CR-101: moved to 3-done
      planning sync: pending: not pushed yet (35 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-102, CR-103, CR-105, CR-106 (`take CR-102 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one (+1 more: `next --epoch 1`)
    $ chantier --project demo order merged CR-101 --epoch 1 --batch batch-01  → exit 0
      CR-101 already merged
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-102, CR-103, CR-105, CR-106 (`take CR-102 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one (+1 more: `next --epoch 1`)
- [x] `order merged` twice: the second answers `already merged` and records no order
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 4 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 35 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, last read 2026-12-26T18:04:16Z
      figures: 6 CRs: 1 merged, 1 ready, 4 queued; started 5 min ago; spent unknown; no merged CR priced yet
      merged in this batch (1 of 6):
        CR-101 Hub A1 | https://github.com/acme/demo/pull/910 | - | 2026-12-26T18:04:12Z
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 merged r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      forge saw merged: CR-102 https://github.com/acme/demo/pull/911 into main at 2026-11-16T10:01:00Z; for the steering session: order merged CR-102
      forge saw merged: CR-103 https://github.com/acme/demo/pull/912 into main at 2026-11-16T10:01:30Z; for the steering session: order merged CR-103
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 16 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 16
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 4 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 36 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, idle (no client subscribed); its last read of the forge is 2026-12-26T18:04:16Z, so a merge since then is not shown here
      figures: 6 CRs: 1 merged, 1 ready, 4 queued; started 5 min ago; spent unknown; no merged CR priced yet
      merged in this batch (1 of 6):
        CR-101 Hub A1 | https://github.com/acme/demo/pull/910 | - | 2026-12-26T18:04:12Z
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 merged r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      forge saw merged: CR-102 https://github.com/acme/demo/pull/911 into main at 2026-11-16T10:01:00Z; for the steering session: order merged CR-102
      forge saw merged: CR-103 https://github.com/acme/demo/pull/912 into main at 2026-11-16T10:01:30Z; for the steering session: order merged CR-103
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 16 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 16
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 4 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 36 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 58116, the Chantier Board, idle (no client subscribed); its last read of the forge is 2026-12-26T18:04:16Z, so a merge since then is not shown here
      figures: 6 CRs: 1 merged, 1 ready, 4 queued; started 5 min ago; spent unknown; no merged CR priced yet
      merged in this batch (1 of 6):
        CR-101 Hub A1 | https://github.com/acme/demo/pull/910 | - | 2026-12-26T18:04:12Z
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 merged r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 ready to merge r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 queued r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 queued r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
      handed back: 🟢 ready to merge CR-104 hub-a4 https://github.com/acme/demo/pull/913 | `help merge`
      forge saw merged: CR-102 https://github.com/acme/demo/pull/911 into main at 2026-11-16T10:01:00Z; for the steering session: order merged CR-102
      forge saw merged: CR-103 https://github.com/acme/demo/pull/912 into main at 2026-11-16T10:01:30Z; for the steering session: order merged CR-103
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 16 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 16
- [x] with every watcher ended and no page open, the board A's watcher started still runs and its forge reader is idle: `status` says `idle (no client subscribed)`
- [x] the idle forge reader calls the fake `gh` no more
- [x] the board's PRs page reads the merge first and writes its line
- [x] the watcher wakes on the board's line
- [x] observed again, the forge reader read the forge at once, and its read of the same merge wrote no second line
    $ chantier --project demo order merged CR-102 --epoch 1 --batch batch-01  → exit 0
      merged CR-102: moved to 3-done
      planning sync: pending: not pushed yet (36 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-103, CR-105, CR-106 (`take CR-103 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one (+1 more: `next --epoch 1`)
    $ chantier --project demo order merged CR-103 --epoch 1 --batch batch-01  → exit 0
      merged CR-103: moved to 3-done
      planning sync: pending: not pushed yet (36 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-105, CR-106 (`take CR-105 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one (+1 more: `next --epoch 1`)
    $ chantier --project demo order merged CR-105 --epoch 1 --batch batch-01  → exit 0
      merged CR-105: moved to 3-done
      planning sync: pending: not pushed yet (36 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-106 (`take CR-106 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one (+1 more: `next --epoch 1`)
    $ chantier --project demo order drop CR-104 --note trash --batch batch-01  → exit 0
      [chief-of-staff→foreman] order O-5: drop CR-104 6-trash; close its PR https://github.com/acme/demo/pull/913
      dropped CR-104: 6-trash/261226-1805-104-hub-a4
      close its PR https://github.com/acme/demo/pull/913
      planning sync: pending: not pushed yet (36 paths)
    $ chantier --project demo order drop CR-106 --note trash --batch batch-01  → exit 0
      [chief-of-staff→foreman] order O-6: drop CR-106 6-trash; close its PR https://github.com/acme/demo/pull/915
      dropped CR-106: 6-trash/261226-1805-106-hub-a6
      close its PR https://github.com/acme/demo/pull/915
      cleanup: CR-101 worktree and branch already gone
      cleanup: CR-102 worktree and branch already gone
      cleanup: CR-103 worktree and branch already gone
      cleanup: CR-105 worktree and branch already gone
      paused batch-01: every CR is merged or cancelled; cost to date below
      report: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\demo\changes\4-batch\STATUS.md
      Spent: unknown (no steering transcript recorded)
      planning sync: pending: not pushed yet (36 paths)
      next: the retro is offered to the user, drafted only on their yes; then offer the close (`chantier close`, then `close --yes` on the user's yes)
    $ chantier --project demo status  → exit 0
      batch-01 paused steering direct (the Chief of Staff) shape parallel live 0/2 queued 0 foreman uuid-chief e1 heartbeat stopped spent unknown (paused, cost to date)
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 39 paths changed since 19:01, 0 commits to push
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      watch: this session's watcher runs; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 17
      figures: 6 CRs: 4 merged, 2 cancelled; started 6 min ago; spent unknown; no merged CR priced yet
      merged in this batch (4 of 6):
        CR-105 Hub A5 | https://github.com/acme/demo/pull/914 | - | 2026-12-26T18:05:03Z
        CR-103 Hub A3 | https://github.com/acme/demo/pull/912 | - | 2026-12-26T18:04:57Z
        CR-102 Hub A2 | https://github.com/acme/demo/pull/911 | - | 2026-12-26T18:04:49Z
        CR-101 Hub A1 | https://github.com/acme/demo/pull/910 | - | 2026-12-26T18:04:12Z
      server: running, PID 58116, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:58522/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 merged r0/3 https://github.com/acme/demo/pull/910 | long gate - | -
      CR-102 merged r0/3 https://github.com/acme/demo/pull/911 | long gate - | -
      CR-103 merged r0/3 https://github.com/acme/demo/pull/912 | long gate - | -
      CR-104 cancelled r0/3 https://github.com/acme/demo/pull/913 | long gate - | -
      CR-105 merged r0/3 https://github.com/acme/demo/pull/914 | long gate - | -
      CR-106 cancelled r0/3 https://github.com/acme/demo/pull/915 | long gate - | -
- [x] A's batch is paused and A's watcher keeps running; `status` holds the `pull path` line
- [x] a board write on A
- [x] A's watcher, its batch paused, ends on the board's line, with the restart of its batch
    $ chantier --project demo watch --once --after 17  → exit 0
      board wrote (new): new idea in 1-inbox/rescan-idea-one; for the Chief of Staff: tell the user, act on nothing
      watch: cursor 18; next, at the user's next message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 18
- [x] `watch --once --after 5` prints the same line, then the cursor and the pull command, and takes no lock
    $ chantier --project demo watch --once  → exit 1
      stderr: error: watch --once needs --after SEQ
- [x] `watch --once` with no `--after` exits 1 and says it needs one
- [x] a board write on the other project
- [x] it does not end A's watcher, and lands in the other project's journal, not A's
    $ chantier --project demo seat take sess-z --over sess-a --env remote --title [Remote] Proj --link link-z  → exit 0
      seat sess-z
      batch-01: Chief of Staff transcript uuid-chief-b
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --after 18 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/demo" watch --once --after 18
      planning sync: pending, 40 paths changed since 19:01, 0 commits to push
- [x] another session's `seat take` ends A's watcher with the seat line
- [x] the board A's watcher started stops once A's seat, the one it follows, is another session's
- [x] a watcher of a project with no seat and no board ends with the `no seat` line, exit 1, and starts no board
- [x] the `--forge-always` board starts
- [x] a watcher of a project with no seat subscribes to a running board
- [x] a board write on a journal of version 0 lines
- [x] the version 0 line is kept as written, the board's line follows it in version 2, and the watcher prints that line once
- [x] with no client subscribed, the `--forge-always` board still calls the fake `gh` each cycle, and its forge reader is never idle
- [x] a PR merged after the pause writes no line for A, and the forge reader no longer reads its PRs
- [x] its merge is written once, by the forge reader
    $ chantier --project other watch --once --after 2  → exit 0
      forge saw merged: CR-101 https://github.com/acme/demo/pull/920 into main at 2026-11-16T10:05:00Z; for the steering session: order merged CR-101
      watch: cursor 3; next, at the user's next message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/other" watch --once --after 3
- [x] `watch --once --after 2` prints that merge, then the cursor
- [x] no `gh` call but `api graphql` queries (no mutation) was made by the forge reader or the board
- [x] B's `batch.json` and `events.jsonl` are as the forge reader found them
    $ chantier --project third init  → exit 0
      exists  projects/third/project.md
      exists  projects/third/checkout.yml
      created projects/third/chantier.yaml
      created projects/third/changes/1-inbox
      created projects/third/changes/2-backlog
      created projects/third/changes/3-ready
      created projects/third/changes/4-batch/1-pending
      created projects/third/changes/4-batch/2-actives
      created projects/third/changes/4-batch/3-done
      created projects/third/changes/5-archives
      created projects/third/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface-origin.git, projects/third
      propose README.md: | [third](projects/third/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project third file Hub C1  → exit 0
      filed projects/third/changes/1-inbox/hub-c1; write the intent and grill the CR here
    $ chantier --project third triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\1-inbox\hub-c1 --priority P1  → exit 0
      triaged projects/third/changes/2-backlog/P1/hub-c1 (P1)
    $ chantier --project third file Hub C2  → exit 0
      filed projects/third/changes/1-inbox/hub-c2; write the intent and grill the CR here
    $ chantier --project third triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\1-inbox\hub-c2 --priority P1  → exit 0
      triaged projects/third/changes/2-backlog/P1/hub-c2 (P1)
      planning sync: pending: not pushed yet (13 paths)
    $ chantier --project third file Hub C3  → exit 0
      filed projects/third/changes/1-inbox/hub-c3; write the intent and grill the CR here
      planning sync: pending: not pushed yet (13 paths)
    $ chantier --project third triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\1-inbox\hub-c3 --priority P1  → exit 0
      triaged projects/third/changes/2-backlog/P1/hub-c3 (P1)
      planning sync: pending: not pushed yet (13 paths)
    $ chantier --project third open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c1 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c2 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c3 --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 3 CRs, 2 slots, parallel, steering direct
      next: complete the brief projects/third/changes/4-batch/brief.md, then steer it yourself
      CR-101 Hub C1: 2-backlog/P1/hub-c1 -> 4-batch/1-pending/101-hub-c1
      CR-102 Hub C2: 2-backlog/P1/hub-c2 -> 4-batch/1-pending/102-hub-c2
      CR-103 Hub C3: 2-backlog/P1/hub-c3 -> 4-batch/1-pending/103-hub-c3
      planning sync: pending: not pushed yet (13 paths)
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --once --after 6
    $ chantier --project third foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project third seat take sess-t  → exit 0
      seat sess-t
      title: none given; this session's title is "[Battle] 💬 Third · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-t --title "[Battle] 💬 Third · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --once --after 6
      planning sync: pending, 13 paths changed since 19:07, 0 commits to push
      another session wrote 1-inbox/hub-c1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-c1 (moved from 1-inbox/hub-c1); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-c2 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-c2 (moved from 1-inbox/hub-c2); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-c3 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-c3 (moved from 1-inbox/hub-c3); for the Chief of Staff: tell the user, act on nothing
    $ chantier --project third status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 13 paths changed since 19:07, 0 commits to push
      other batches on this surface: demo batch-01 paused, steering direct (the Chief of Staff), 0 Drivers; other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 13480, the Chantier Board, last read 2026-12-26T18:07:14Z
      figures: 3 CRs: 3 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 13480, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:63369/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/940 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/941 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/942 | long gate - | -
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --once --after 6
- [x] a `watch --stream` watcher subscribes to the running board
- [x] its first block: the `forge saw merged` line, closed by `still watching`, and it runs on
- [x] a second merge gives a second block, no sooner than `events.wake_every` after the first, and the same watcher still runs
    $ chantier --project third order merged CR-101 --epoch 1 --batch batch-01  → exit 0
      merged CR-101: moved to 3-done
      planning sync: pending: not pushed yet (18 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-102, CR-103 (`take CR-102 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one
    $ chantier --project third order merged CR-102 --epoch 1 --batch batch-01  → exit 0
      merged CR-102: moved to 3-done
      planning sync: pending: not pushed yet (18 paths)
      next: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-103 (`take CR-103 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one
- [x] paused with a PR open, the watcher runs on past its idle end
- [x] the forge reader reads the paused batch's open PR: its merge gives a third block, written by the forge reader
- [x] the batch still in flight, the watcher runs on past its idle end
    $ chantier --project third seat take sess-y --over sess-t --env remote --title [Remote] Third --link link-y  → exit 0
      seat sess-y
      batch-01: Chief of Staff transcript uuid-chief-b
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --after 9 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/third" watch --once --after 9
      planning sync: pending, 20 paths changed since 19:07, 0 commits to push
- [x] another session's `seat take` ends the streaming watcher with the seat line
    $ chantier --project third file Hub C4  → exit 0
      filed projects/third/changes/1-inbox/hub-c4; write the intent and grill the CR here
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\1-inbox\hub-c4 --priority P1  → exit 0
      triaged projects/third/changes/2-backlog/P1/hub-c4 (P1)
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third order add --note C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c4 --batch batch-01  → exit 0
      [chief-of-staff→foreman] order O-3: add C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c4
      added CR-104, queued
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third file Hub C5  → exit 0
      filed projects/third/changes/1-inbox/hub-c5; write the intent and grill the CR here
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\1-inbox\hub-c5 --priority P1  → exit 0
      triaged projects/third/changes/2-backlog/P1/hub-c5 (P1)
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third order add --note C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c5 --batch batch-01  → exit 0
      [chief-of-staff→foreman] order O-4: add C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\third\changes\2-backlog\P1\hub-c5
      added CR-105, queued
      planning sync: pending: not pushed yet (20 paths)
    $ chantier --project third order merged CR-103 --epoch 1 --batch batch-01  → exit 0
      merged CR-103: moved to 3-done
      planning sync: pending: not pushed yet (28 paths)
      next: order O-3 add C:\Users\gaeta\AppData\Local\Temp\cs-sur: the CLI applied it; `order done O-3 --epoch 1` (+1 more: `next --epoch 1`)
- [x] the Foreman's `watch --stream`, another session holding the seat, subscribes to the running board and starts none
- [x] on its batch's merge it prints the `forge saw merged ... for the steering session` block and stays alive
    $ chantier --project third msg steering note the fake base looks old --cr CR-105 --lease 1 --batch batch-01  → exit 0
      msg: seq 15 note from CR-105 to the Foreman (batch-01): delivered to its watcher, told at its next wake
- [x] a Driver's `msg steering note` is delivered to the Foreman's watcher, told at its next wake
- [x] a note alone wakes nothing
    $ chantier --project third msg steering blocked the fake base moved --cr CR-105 --lease 1 --batch batch-01  → exit 0
      msg: seq 16 blocked from CR-105 to the Foreman (batch-01): delivered to its watcher
- [x] a `blocked` message wakes it: one block tells the note, then the blocked message
- [x] the Foreman's watcher prints the batch's `state:` line just before its last line
    $ chantier --project third inbox --epoch 1 --batch batch-01  → exit 0
      #15 18:08 CR-105 note: "the fake base looks old"
      #16 18:08 CR-105 blocked: "the fake base moved"
      inbox: 2 unread; once handled: inbox --read <seq>|all --epoch 1
- [x] `inbox` lists both messages unread
    $ chantier --project third inbox --read all --epoch 1 --batch batch-01  → exit 0
      inbox: 2 read; nothing unread
- [x] `inbox --read all` marks them read
    $ chantier --project third order merged CR-104 --epoch 1 --batch batch-01  → exit 0
      merged CR-104: moved to 3-done
      planning sync: pending: not pushed yet (29 paths)
      next: order O-3 add C:\Users\gaeta\AppData\Local\Temp\cs-sur: the CLI applied it; `order done O-3 --epoch 1` (+1 more: `next --epoch 1`)
    $ chantier --project third status --batch batch-01  → exit 0
      batch-01 running steering Foreman shape parallel live 1/2 queued 0 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 1/2; steering Foreman; rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 29 paths changed since 19:07, 0 commits to push
      other batches on this surface: demo batch-01 paused, steering direct (the Chief of Staff), 0 Drivers; other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: PID 13480, the Chantier Board, last read 2026-12-26T18:09:11Z
      foreman watch: running
      watch: session uuid-fm runs a watcher too; its end wakes that session, not this one
      figures: 5 CRs: 4 merged, 1 working; started 2 min ago; spent unknown; no merged CR priced yet
      merged in this batch (4 of 5):
        CR-104 Hub C4 | https://github.com/acme/demo/pull/943 | - | 2026-12-26T18:09:09Z
        CR-103 Hub C3 | https://github.com/acme/demo/pull/942 | - | 2026-12-26T18:08:36Z
        CR-102 Hub C2 | https://github.com/acme/demo/pull/941 | - | 2026-12-26T18:07:40Z
        CR-101 Hub C1 | https://github.com/acme/demo/pull/940 | - | 2026-12-26T18:07:36Z
      server: running, PID 13480, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:63369/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: another session's runs (uuid-fm)
      CR-101 merged r0/3 https://github.com/acme/demo/pull/940 | long gate - | -
      CR-102 merged r0/3 https://github.com/acme/demo/pull/941 | long gate - | -
      CR-103 merged r0/3 https://github.com/acme/demo/pull/942 | long gate - | -
      CR-104 merged r0/3 https://github.com/acme/demo/pull/943 | long gate - | -
      CR-105 working r0/3 https://github.com/acme/demo/pull/944 | long gate - | no Driver recorded | -
      orders the CLI applied, the Foreman marks each `order done <O-k> --epoch <n>`: O-3 add C:\Users\gaeta\AppData\Local\Temp\cs-sur; O-4 add C:\Users\gaeta\AppData\Local\Temp\cs-sur
- [x] the Chief of Staff's `status` shows the merge recorded by the Foreman, no merged line left to record, and `foreman watch: running`
- [x] a board write in the same window
- [x] paused with one PR open merged on the forge, it prints a second `forge saw merged` block, and not the board's write
- [x] a record naming another Foreman ends it with its line
    $ chantier --project third msg steering anomaly no Foreman listens --cr CR-105 --lease 1 --batch batch-01  → exit 2
      msg: seq 19 anomaly from CR-105 to the Foreman (batch-01)
      not delivered: no watcher subscribed; the steering session reads it with inbox; reach it by your host's means (`chantier host driver-messages-steering-direct`) or hand back
- [x] with no watcher of the recorded Foreman subscribed, `msg` exits 2 `not delivered` and the line stays in the journal for it
    $ chantier --project fourth init  → exit 0
      exists  projects/fourth/project.md
      exists  projects/fourth/checkout.yml
      created projects/fourth/chantier.yaml
      created projects/fourth/changes/1-inbox
      created projects/fourth/changes/2-backlog
      created projects/fourth/changes/3-ready
      created projects/fourth/changes/4-batch/1-pending
      created projects/fourth/changes/4-batch/2-actives
      created projects/fourth/changes/4-batch/3-done
      created projects/fourth/changes/5-archives
      created projects/fourth/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface-origin.git, projects/fourth
      propose README.md: | [fourth](projects/fourth/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth file Hub S1  → exit 0
      filed projects/fourth/changes/1-inbox/hub-s1; write the intent and grill the CR here
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\1-inbox\hub-s1 --priority P1  → exit 0
      triaged projects/fourth/changes/2-backlog/P1/hub-s1 (P1)
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth file Hub S2  → exit 0
      filed projects/fourth/changes/1-inbox/hub-s2; write the intent and grill the CR here
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\1-inbox\hub-s2 --priority P1  → exit 0
      triaged projects/fourth/changes/2-backlog/P1/hub-s2 (P1)
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth file Hub S3  → exit 0
      filed projects/fourth/changes/1-inbox/hub-s3; write the intent and grill the CR here
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\1-inbox\hub-s3 --priority P1  → exit 0
      triaged projects/fourth/changes/2-backlog/P1/hub-s3 (P1)
      planning sync: pending: not pushed yet (29 paths)
    $ chantier --project fourth open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\2-backlog\P1\hub-s1 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\2-backlog\P1\hub-s2 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\hub\surface\projects\fourth\changes\2-backlog\P1\hub-s3 --mode stack --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 3 CRs, 2 slots, stack, steering direct
      next: complete the brief projects/fourth/changes/4-batch/brief.md, then steer it yourself
      CR-101 Hub S1: 2-backlog/P1/hub-s1 -> 4-batch/1-pending/101-hub-s1
      CR-102 Hub S2: 2-backlog/P1/hub-s2 -> 4-batch/1-pending/102-hub-s2
      CR-103 Hub S3: 2-backlog/P1/hub-s3 -> 4-batch/1-pending/103-hub-s3
      planning sync: pending: not pushed yet (29 paths)
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --once --after 6
    $ chantier --project fourth seat take sess-s  → exit 0
      seat sess-s
      title: none given; this session's title is "[Battle] 💬 Fourth · CoS"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-s --title "[Battle] 💬 Fourth · CoS"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --once --after 6
      planning sync: pending, 29 paths changed since 19:07, 0 commits to push
      another session wrote 1-inbox/hub-s1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-s1 (moved from 1-inbox/hub-s1); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-s2 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-s2 (moved from 1-inbox/hub-s2); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/hub-s3 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/hub-s3 (moved from 1-inbox/hub-s3); for the Chief of Staff: tell the user, act on nothing
    $ chantier --project fourth status  → exit 0
      batch-01 running steering Foreman shape stack live 0/2 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape stack; slots 0/2; steering Foreman; rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 48 paths changed since 19:07, 0 commits to push
      other batches on this surface: demo batch-01 paused, steering direct (the Chief of Staff), 0 Drivers; other batch-01 running, steering direct (the Chief of Staff), 0 Drivers; third batch-01 paused, steering Foreman, 1 Driver
      stack delivery: continuous-stack (asked as the mergeable part grows)
      last closed: none
      forge reader: PID 13480, the Chantier Board, last read 2026-12-26T18:09:36Z
      foreman watch: not running
      figures: 3 CRs: 2 ready, 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 13480, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:63369/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 ready to merge r0/3 https://github.com/acme/demo/pull/950 | long gate - | -
      CR-102 ready to merge r0/3 https://github.com/acme/demo/pull/951 | long gate - | -
      CR-103 queued r0/3 - | long gate - | -
      handed back: 🟢 ready to merge CR-101 hub-s1 https://github.com/acme/demo/pull/950 | `help merge`
      handed back: 🟢 ready to merge CR-102 hub-s2 https://github.com/acme/demo/pull/951 | `help merge`
      stack: take stack now: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready with a PR, not stacked yet (`take stack --epoch <n>`); it holds no slot: start it now, even with every slot held
      stack overdue: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready since 18:38
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --once --after 6
- [x] the Chief of Staff's watcher tells the stack overdue in one block, for the Foreman
- [x] the same block tells the slot idle, once: the third CR takeable, for the Chief of Staff, beside the stack overdue
- [x] it tells it once per CR and run
- [x] the Foreman's watcher prints no stack overdue and no slot idle line
    $ chantier --project fourth status --batch batch-01  → exit 0
      batch-01 running steering Foreman shape stack live 0/2 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape stack; slots 0/2; steering Foreman; rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 48 paths changed since 19:07, 0 commits to push
      other batches on this surface: demo batch-01 paused, steering direct (the Chief of Staff), 0 Drivers; other batch-01 running, steering direct (the Chief of Staff), 0 Drivers; third batch-01 paused, steering Foreman, 1 Driver
      stack delivery: continuous-stack (asked as the mergeable part grows)
      last closed: none
      forge reader: PID 13480, the Chantier Board, last read 2026-12-26T18:09:57Z
      watch: this session's watcher runs; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/hub/surface/projects/fourth" watch --once --after 6
      foreman watch: running
      watch: session uuid-fm4 runs a watcher too; its end wakes that session, not this one
      figures: 3 CRs: 2 ready, 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 13480, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:63369/?k=XwNmAtRx-2Et510GZXw_Hkz2_fnFbpjQCoBmPf0bcgs (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 ready to merge r0/3 https://github.com/acme/demo/pull/950 | long gate - | -
      CR-102 ready to merge r0/3 https://github.com/acme/demo/pull/951 | long gate - | -
      CR-103 queued r0/3 - | long gate - | -
      handed back: 🟢 ready to merge CR-101 hub-s1 https://github.com/acme/demo/pull/950 | `help merge`
      handed back: 🟢 ready to merge CR-102 hub-s2 https://github.com/acme/demo/pull/951 | `help merge`
      stack: take stack now: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready with a PR, not stacked yet (`take stack --epoch <n>`); it holds no slot: start it now, even with every slot held
      stack overdue: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready since 18:38
- [x] `status` prints the same words

## 16d1c. `chantier board --restart`; the watcher's guard under a chantier dev session
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/restart/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/restart/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
- [x] a board runs, started by hand
- [x] `board --restart` prints `board stopped:` for the old board, then the usual start line with the same key
- [x] the old process ended (no signal sent by the command) and the new one answers
    $ chantier --project demo seat take sess-a  → exit 0
      seat sess-a
      title: none given; this session's title is "[Battle] 💬 Demo · CoS"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-a --title "[Battle] 💬 Demo · CoS"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/restart/surface/projects/demo" watch --after 0 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/restart/surface/projects/demo" watch --once --after 0
      planning sync: synced, never pushed
- [x] the dev session's watcher lock is taken
    $ chantier --project demo board --restart --port 0  → exit 2
      stderr: error: board not restarted: a chantier dev session (s-dev) holds its seat; its build (/elsewhere/checkout) serves this surface
- [x] `board --restart` under the guard refuses and starts no board
- [x] a watcher under the guard prints the no-board clause and starts none

## 16d1c2. An isolated Griller's seatless watcher, then a Chief of Staff's take-over
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/seatless/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/seatless/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo seat  → exit 0
      seat none
      planning sync: not running: writes to the surface are refused (but the inbox's and the backlog's, written with `--unpublished`, and what `init` creates, kept on this machine unpublished; for an isolated Griller: `help griller-offline`); for the Chief of Staff: start the watcher, which starts the Chantier Board (the "watch: not running" line's command), or, on a host that cannot run the watcher, $CHANTIER board --seat <session id> --forge-always
      watch (no seat): for an isolated Griller, on the user's yes, in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/seatless/surface/projects/demo" watch --no-seat --after 0 --stream
- [x] with no server, `seat` names the seatless watcher's command
- [x] the seatless watcher starts a server with no seat, marked as a seatless watcher's
    $ chantier --project demo seat  → exit 0
      seat none
      planning sync: pending, 3 paths changed since 19:10, 0 commits to push
- [x] its planning sync runs
    $ chantier --project demo file A Griller idea  → exit 0
      filed projects/demo/changes/1-inbox/a-griller-idea; write the intent and grill the CR here
- [x] the filed CR and its recorded answer reach the bare origin once
    $ chantier --project demo seat take sess-c  → exit 0
      seat sess-c
      title: none given; this session's title is "[Battle] 💬 Demo · CoS"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-c --title "[Battle] 💬 Demo · CoS"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/seatless/surface/projects/demo" watch --after 1 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/seatless/surface/projects/demo" watch --once --after 1
      planning sync: synced, pushed 19:10
      another session wrote 1-inbox/a-griller-idea (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
- [x] a seat holder's watcher takes the seatless server over and says so
- [x] one server serves after the take-over: a new PID, the old process ended, the forge reader lock held
- [x] the seatless watcher tells the take-over and links on
- [x] what was written at the take-over is published, and no commit was rewritten

## 16d1d. One board per surface: `board` and a spawning watcher started together
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file One board 1  → exit 0
      filed projects/demo/changes/1-inbox/one-board-1; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\oneboard\surface\projects\demo\changes\1-inbox\one-board-1 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/one-board-1 (P1)
    $ chantier --project demo file One board 2  → exit 0
      filed projects/demo/changes/1-inbox/one-board-2; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\oneboard\surface\projects\demo\changes\1-inbox\one-board-2 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/one-board-2 (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\oneboard\surface\projects\demo\changes\2-backlog\P1\one-board-1 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\oneboard\surface\projects\demo\changes\2-backlog\P1\one-board-2 --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 2 CRs, 2 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 One board 1: 2-backlog/P1/one-board-1 -> 4-batch/1-pending/101-one-board-1
      CR-102 One board 2: 2-backlog/P1/one-board-2 -> 4-batch/1-pending/102-one-board-2
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" watch --once --after 4
    $ chantier --project demo foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo seat take sess-a  → exit 0
      seat sess-a
      title: none given; this session's title is "[Battle] 💬 Demo · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-a --title "[Battle] 💬 Demo · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" watch --once --after 4
      planning sync: synced, never pushed
      another session wrote 1-inbox/one-board-1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/one-board-1 (moved from 1-inbox/one-board-1); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/one-board-2 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/one-board-2 (moved from 1-inbox/one-board-2); for the Chief of Staff: tell the user, act on nothing
- [x] both start in the same turn: the board prints its link and the watcher its start line
- [x] one process serves the surface: `board.json`'s `board` PID lives and no second `board` of this surface runs
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 2 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 12 paths changed since 19:10, 0 commits to push
      last closed: none
      forge reader: PID 34104, the Chantier Board, last read 2026-12-26T18:10:56Z
      watch: this session's watcher runs; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/oneboard/surface/projects/demo" watch --once --after 4
      figures: 2 CRs: 2 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 34104, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:65406/?k=UYyC2ga1m6isH8Jp0TI3wc7BiH-5IqoxBsT6YjyDBCM (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
- [x] the forge reader entry names a PID and `status` does not say idle beside a running watcher
- [x] a merge is journalled once and the watcher is told it
- [x] after `board --restart` the same watcher is told the next merge, once

## 16d1. `chantier board` and `chantier web`; two surfaces' servers on one machine
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve1/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve1/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve2/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve2/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
- [x] the first server, on the default walk, prints its start line (on a port at or above 8765) after the `board: port 8765 is held by ...: this one takes port <n>` line when 8765 is held, and no such line when it is free
- [x] a second surface's server, with the default port held, prints the `board: port ... takes port <n>` line, then its start line on another port
- [x] both answer `board.get` with their own key and cookie, and not with the other's
- [x] the second surface's server stops
    $ chantier --project demo web  → exit 0
      board already running at http://127.0.0.1:8766/?k=dWfB3uwxutK9bC4I6Onl4ffJ-MPO8Eq4hAGty6HpBqY
      read-only: http://127.0.0.1:8766/?k=E9xMyZgggeMoE18Z2rPTwFrvarwUTOOlm3ZNkCfOhy4 (it shows the board and acts on nothing; it can be shared)
      board: watches the planning files
- [x] `web` on a running server prints `board already running at <link>`
    $ chantier --project demo web  → exit 0
      board on http://127.0.0.1:8766/?k=dWfB3uwxutK9bC4I6Onl4ffJ-MPO8Eq4hAGty6HpBqY over C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve1/surface
      read-only: http://127.0.0.1:8766/?k=E9xMyZgggeMoE18Z2rPTwFrvarwUTOOlm3ZNkCfOhy4 (it shows the board and acts on nothing; it can be shared)
      board: stops by itself after 30 min with no client (web started it)
- [x] with none running, `web` starts `board --stop-idle` with no `--seat`, and prints `board on` and the idle-stop line
- [x] the server `web` started answers `board.get`
- [x] the start lines hold a `read-only:` link, with a key of its own, after the private link
- [x] with the read-only key `board.get` answers, says `X-Chantier-Access: read`, and holds no private key in its data
- [x] with the read-only key a `project` subscription answers its first event
- [x] with the read-only key `backlog.move` and `config.put` answer 403 and change no file
    $ chantier --project demo live --once --url http://127.0.0.1:8766/?k=E9xMyZgggeMoE18Z2rPTwFrvarwUTOOlm3ZNkCfOhy4  → exit 0
      Chantier Live  C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/serve1/surface  v0.19.0  ws  live  2026-12-2…
      working 0  ready 0  held 0  done 0
      ╭─ ▸ Flow ─────────────────────────────────────────────────────────────────╮╭─ Ready ──────────────────────────────────╮
      │ Time           Project              Who             Event                ││ PR CR State Age Title                    │
      │                                                                          ││ no batch                                 │
      │                                                                          │╰──────────────────────────────────────────╯
      │                                                                          │╭─ Tasks ──────────────────────────────────╮
      │                                                                          ││ State    Task                            │
      │                                                                          ││          no running batch                │
      │                                                                          ││                                          │
      │                                                                          ││                                          │
      │                                                                          ││                                          │
      │                                                                          ││                                          │
      ╰──────────────────────────────────────────────────────────────────────────╯╰──────────────────────────────────────────╯
      Ctrl-C to quit
- [x] `live --once --url <the read-only link>` prints the screen
- [x] the read-only cookie (`<cookie>_read`) opens the page's API
- [x] the private link still writes: `backlog.new` files an idea in 1-inbox

## 16d1b. Several boards in one browser: three surfaces, two tabs, restarts, a paste
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many0/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many0/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many1/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many1/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many2/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/many2/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
- [x] three surfaces' servers start, each with its own port and cookie name
- [x] each printed link answers 303 to `./` with a `SameSite=Lax` cookie (read on the header)
- [x] the jar holds three distinct `chantier_board_<id>` cookies for 127.0.0.1
- [x] a reload of each (`GET /` and `/api/board` through the one jar) answers 200
- [x] two WebSocket tabs of the first server, with the jar's cookies, are both welcomed
- [x] one tab closed, the other still answers a `call` of `board.get`
- [x] the second server stopped and started again (another port, same surface): the first and third answer 200 during and after, the second at its new start, with no new link
- [x] the first server's read-only link adds `chantier_board_<id>_read`, its answers still carry `X-Chantier-Access: write`, and the third's are unchanged
- [x] a fresh jar: `GET /` with `Accept: text/html` answers 401 with the form (a field `k`, no script)
- [x] submitting the whole printed link, URL-encoded, answers 303 and sets the cookie
- [x] the reload of the fresh jar answers 200

## 16d1b. Remote commands: `login`, a profile, `cli.run`, `logout`
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project other init  → exit 0
      exists  projects/other/project.md
      exists  projects/other/checkout.yml
      created projects/other/chantier.yaml
      created projects/other/changes/1-inbox
      created projects/other/changes/2-backlog
      created projects/other/changes/3-ready
      created projects/other/changes/4-batch/1-pending
      created projects/other/changes/4-batch/2-actives
      created projects/other/changes/4-batch/3-done
      created projects/other/changes/5-archives
      created projects/other/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface-origin.git, projects/other
      propose README.md: | [other](projects/other/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Remote CR  → exit 0
      filed projects/demo/changes/1-inbox/remote-cr; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\remote\surface\projects\demo\changes\1-inbox\remote-cr --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/remote-cr (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\remote\surface\projects\demo\changes\2-backlog\P1\remote-cr --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Remote CR: 2-backlog/P1/remote-cr -> 4-batch/1-pending/101-remote-cr
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --once --after 2
    $ chantier --project demo foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier login http://127.0.0.1:50998/?k=-3YBrK_mz4cnHGhVoFWwS-GaIRol8qfiuM2-CfR_beE  → exit 0
      logged in: profile default → http://127.0.0.1:50998/ (chantier 0.19.0 over C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface) for demo, private, the default
      every chantier command for demo now runs on that server; other projects run here; --profile local runs one here, chantier logout ends it
- [x] `login <private link>` stores the profile `default` for `demo`, private, the default, and prints no key
    $ chantier --project demo file Remote idea  → exit 0
      filed projects/demo/changes/1-inbox/remote-idea; write the intent and grill the CR here
      planning sync: pending: not pushed yet (9 paths)
- [x] a remote `file` lands in the server's inbox
    $ chantier --project demo note CR-101 from afar --batch batch-01  → exit 0
      ok
      context: not measured (no agent recorded); autocompact 300000 (Claude Code compacts), maximum 400000 (current settings)
- [x] a remote `note <cr> "from afar"` shows in the record
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 9 paths changed since 19:13, 0 commits to push
      last closed: none
      forge reader: PID 57000, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 57000, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:50998/?k=xu4hhX2k1NjtndXgzb6GGBhPCOTycN0oY0l98FA1QE4 (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 - | long gate - | from afar | -
      another session wrote 1-inbox/remote-cr (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/remote-cr (moved from 1-inbox/remote-cr); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/remote-idea (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 9 paths changed since 19:13, 0 commits to push
      last closed: none
      forge reader: PID 57000, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 57000, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:50998/?k=xu4hhX2k1NjtndXgzb6GGBhPCOTycN0oY0l98FA1QE4 (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 - | long gate - | from afar | -
    $ chantier --project demo status --batch batch-01 --profile local  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 9 paths changed since 19:13, 0 commits to push
      last closed: none
      forge reader: PID 57000, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 57000, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:50998/?k=xu4hhX2k1NjtndXgzb6GGBhPCOTycN0oY0l98FA1QE4 (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 - | long gate - | from afar | -
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --after 3 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --once --after 3
- [x] a remote `status` prints what `status --profile local` prints, less the `watch:` line
    $ chantier --project demo gate CR-101 scenario  → exit 1
      stderr: error: gate runs on the server's machine, not through a profile: run it there, or here with --profile local, or log in with --environment <name> from the clone that holds the worktree
- [x] `gate` is refused through a profile with no environment (exit 1), with the way out
    $ chantier login http://127.0.0.1:50998/?k=xu4hhX2k1NjtndXgzb6GGBhPCOTycN0oY0l98FA1QE4 --profile ro --no-default  → exit 0
      logged in: profile ro → http://127.0.0.1:50998/ (chantier 0.19.0 over C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface) for demo, read-only, not the default
      read-only: live and web use it; every other command needs the private link
- [x] `login <read link> --profile ro --no-default` stores a read profile and keeps the default
    $ chantier --project demo note CR-101 nope --batch batch-01 --profile ro  → exit 1
      stderr: error: remote: profile ro holds the read-only key: commands need the private link (chantier login <private link>)
- [x] `note --profile ro` is refused before any request, and writes nothing
    $ chantier login  → exit 0
      default → http://127.0.0.1:50998/ (private, for demo) (default)
      ro → http://127.0.0.1:50998/ (read-only, for demo)
- [x] `login` with no link lists the profiles, the default marked, no key
    $ chantier logout --profile ro  → exit 0
      logged out: profile ro; the default stays default
    $ chantier logout  → exit 0
      logged out: profile default; commands run here again
- [x] `logout --profile ro` then `logout` end both, none is the default
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 9 paths changed since 19:13, 0 commits to push
      last closed: none
      forge reader: PID 57000, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 57000, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:50998/?k=xu4hhX2k1NjtndXgzb6GGBhPCOTycN0oY0l98FA1QE4 (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 - | long gate - | from afar | -
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --after 3 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface/projects/demo" watch --once --after 3
- [x] after `logout` a `status` runs here again (its `watch:` line is back)
    $ chantier login http://127.0.0.1:50998/?k=-3YBrK_mz4cnHGhVoFWwS-GaIRol8qfiuM2-CfR_beE  → exit 0
      logged in: profile default → http://127.0.0.1:50998/ (chantier 0.19.0 over C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/remote/surface) for demo, private, the default
      every chantier command for demo now runs on that server; other projects run here; --profile local runs one here, chantier logout ends it
    $ chantier --project demo status --batch batch-01  → exit 4
      stderr: error: remote: profile default: no Chantier Board answers at http://127.0.0.1:50998/: [WinError 10061] Aucune connexion n’a pu être établie car l’ordinateur cible l’a expressément refusée; run it here with --profile local, or chantier logout
- [x] with the server stopped and a profile set, a remote `status` exits 4 with its `error: remote:` line
    $ chantier --project other status  → exit 2
      stderr: error: no running batch: run `chantier open` first; no batch closed yet
- [x] with the server stopped, a command for another project (`other`) still runs here: its own `no running batch` error (exit 2), no request
    $ chantier logout  → exit 0
      logged out: profile default; commands run here again

## 16d2. An outside poller: `interests`, `journal add issue@1`, and `chantier watch`
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/poller/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/poller/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Poller inbox  → exit 0
      filed projects/demo/changes/1-inbox/poller-inbox; write the intent and grill the CR here
    $ chantier --project demo file Poller backlog  → exit 0
      filed projects/demo/changes/1-inbox/poller-backlog; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\poller\surface\projects\demo\changes\1-inbox\poller-backlog --priority P2  → exit 0
      triaged projects/demo/changes/2-backlog/P2/poller-backlog (P2)
    $ chantier --project demo interests --kind issue --json  → exit 0
      {"errors": [], "interests": [{"by": "1-inbox/poller-inbox", "facts": ["events"], "kind": "issue", "read_by": "outside", "ref": "https://acme.atlassian.net/browse/PAY-12", "tracker": "jira"}, {"by": "2-backlog/P2/poller-backlog", "facts": ["events"], "kind": "issue", "read_by": "outside", "ref": "https://acme.atlassian.net/browse/PAY-12", "tracker": "jira"}], "project": "demo", "schema": 1}
- [x] `interests --kind issue --json` lists the link once per CR folder, read by the outside poller, exit 0
    $ chantier --project demo journal add issue@1 --json -  → exit 0
      journal: seq 4 issue@1 commented on https://acme.atlassian.net/browse/PAY-12 (1-inbox/poller-inbox, 2-backlog/P2/poller-backlog)
- [x] `journal add issue@1 --json -` writes the event and names its folders
- [x] the watcher ends and prints the `tracker saw` line
    $ chantier --project demo journal add issue@1 --json -  → exit 0
      journal: already there (seq 4)
- [x] the same add again says it is already there and the journal is unchanged
    $ chantier --project demo journal add issue@1 --json -  → exit 2
      stderr: error: journal add: https://acme.atlassian.net/browse/PAY-120 is no CR's issue (chantier interests --kind issue lists them): nothing written
- [x] a ref no CR names is refused (exit 2) and the journal is unchanged
    $ chantier --project demo journal add issue@1 --json -  → exit 1
      stderr: error: journal add: issue@1 payload refused: cr: Extra inputs are not permitted
- [x] a payload with a `cr` key is refused (exit 1) and the journal is unchanged
    $ chantier --project demo journal add merged@1 --json -  → exit 2
      stderr: error: journal add: merged@1 is not written from outside; an outside poller writes issue@1
- [x] a type other than issue@1 is refused (exit 2) and the journal is unchanged
- [x] the fake `gh` was never called: the forge reader read no issue

## 16f. Typed waits: `wait add`, `status`, and the forge reader's `wait-cleared` line
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Waits A1  → exit 0
      filed projects/demo/changes/1-inbox/waits-a1; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\waits\surface\projects\demo\changes\1-inbox\waits-a1 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/waits-a1 (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\waits\surface\projects\demo\changes\2-backlog\P1\waits-a1 --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Waits A1: 2-backlog/P1/waits-a1 -> 4-batch/1-pending/101-waits-a1
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --once --after 2
    $ chantier --project demo foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo wait CR-101 add merge --note after the user --epoch 1 --batch batch-01  → exit 0
      CR-101 w1 merge added
    $ chantier --project demo wait CR-101 add approval --note a review --epoch 1 --batch batch-01  → exit 0
      CR-101 w2 approval added
    $ chantier --project demo wait CR-101 add pipeline --note the checks --epoch 1 --batch batch-01  → exit 0
      CR-101 w3 pipeline added
    $ chantier --project demo wait CR-101 add answer --ref which port? --note ask --epoch 1 --batch batch-01  → exit 0
      CR-101 w4 answer added
- [x] `wait add` records four waits, ids w1..w4, the forge ones on the CR's PR
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/1 queued 0 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 1/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 working; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 working r0/3 https://github.com/acme/demo/pull/940 | long gate - | waits: merge, approval, pipeline, answer | no Driver recorded | -
      another session wrote 1-inbox/waits-a1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/waits-a1 (moved from 1-inbox/waits-a1); for the Chief of Staff: tell the user, act on nothing
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --once --after 2
- [x] `status` shows the waits on the CR's row
- [x] the forge reader tells the met approval and pipeline waits, and not the merge or the answer
- [x] it tells each once, whatever the number of cycles
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/1 queued 0 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 1/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 7 paths changed since 19:14, 0 commits to push
      last closed: none
      forge reader: PID 24192, the Chantier Board, last read 2026-12-26T18:14:57Z
      figures: 1 CRs: 1 working; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 24192, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60408/?k=68L5vLH0AgilkXi_CFK_UxNuDkAADK5z5NuSHcjV6qQ (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 working r0/3 https://github.com/acme/demo/pull/940 | long gate - | waits: merge, approval, pipeline, answer | no Driver recorded | -
      forge saw approval met: CR-101 w2 (https://github.com/acme/demo/pull/940); for the steering session: wait CR-101 clear w2 --epoch <n>, then take it back
      forge saw pipeline met: CR-101 w3 (ccccccc); for the steering session: wait CR-101 clear w3 --epoch <n>, then take it back
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --once --after 4
- [x] `status` still lists the waits as open until the steering session clears them
    $ chantier --project demo wait CR-101 clear w2 --epoch 1 --batch batch-01  → exit 0
      CR-101 w2 cleared
    $ chantier --project demo wait CR-101 clear w3 --epoch 1 --batch batch-01  → exit 0
      CR-101 w3 cleared
    $ chantier --project demo status --batch batch-01  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 1/1 queued 0 foreman uuid-chief e1 heartbeat never spent unknown
      batch: shape parallel; slots 1/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 7 paths changed since 19:14, 0 commits to push
      last closed: none
      forge reader: PID 24192, the Chantier Board, last read 2026-12-26T18:15:00Z
      figures: 1 CRs: 1 working; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 24192, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60408/?k=68L5vLH0AgilkXi_CFK_UxNuDkAADK5z5NuSHcjV6qQ (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 working r0/3 https://github.com/acme/demo/pull/940 | long gate - | waits: merge, answer | no Driver recorded | -
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/waits/surface/projects/demo" watch --once --after 4
- [x] cleared waits leave the row
- [x] the merge wait is told when the PR merges

## 16e. The Chantier Board: the board is the forge reader, `board.json` holds its state
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project other init  → exit 0
      exists  projects/other/project.md
      exists  projects/other/checkout.yml
      created projects/other/chantier.yaml
      created projects/other/changes/1-inbox
      created projects/other/changes/2-backlog
      created projects/other/changes/3-ready
      created projects/other/changes/4-batch/1-pending
      created projects/other/changes/4-batch/2-actives
      created projects/other/changes/4-batch/3-done
      created projects/other/changes/5-archives
      created projects/other/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface-origin.git, projects/other
      propose README.md: | [other](projects/other/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Server A1  → exit 0
      filed projects/demo/changes/1-inbox/server-a1; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\1-inbox\server-a1 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/server-a1 (P1)
    $ chantier --project demo file Server A2  → exit 0
      filed projects/demo/changes/1-inbox/server-a2; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\1-inbox\server-a2 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/server-a2 (P1)
    $ chantier --project demo file Server A3  → exit 0
      filed projects/demo/changes/1-inbox/server-a3; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\1-inbox\server-a3 --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/server-a3 (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\2-backlog\P1\server-a1 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\2-backlog\P1\server-a2 C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\server\surface\projects\demo\changes\2-backlog\P1\server-a3 --direct --slots 2 --default-branch main  → exit 0
      opened batch-01 on claude: 3 CRs, 2 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Server A1: 2-backlog/P1/server-a1 -> 4-batch/1-pending/101-server-a1
      CR-102 Server A2: 2-backlog/P1/server-a2 -> 4-batch/1-pending/102-server-a2
      CR-103 Server A3: 2-backlog/P1/server-a3 -> 4-batch/1-pending/103-server-a3
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 6
    $ chantier --project demo foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo seat take sess-a  → exit 0
      seat sess-a
      title: none given; this session's title is "[Battle] 💬 Demo · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-a --title "[Battle] 💬 Demo · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 6
      planning sync: synced, never pushed
      another session wrote 1-inbox/server-a1 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/server-a1 (moved from 1-inbox/server-a1); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/server-a2 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/server-a2 (moved from 1-inbox/server-a2); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/server-a3 (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/server-a3 (moved from 1-inbox/server-a3); for the Chief of Staff: tell the user, act on nothing
- [x] the board's start prints `board: watches the planning files`
- [x] `board.json` names the board's PID in `board` and in `forge`, the key, and its file watch's mode `notify`
- [x] the git folder holds `board.json` and no `server.json` or `hub.json`
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 18 paths changed since 19:15, 0 commits to push
      last closed: none
      forge reader: PID 46532, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 3 CRs: 3 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 46532, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60497/?k=xT303qVIZzteZQvF41CSEPG8BL6idBSKJCiPWqy34ig (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/932 | long gate - | -
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 6
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 18 paths changed since 19:15, 0 commits to push
      last closed: none
      forge reader: PID 46532, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      figures: 3 CRs: 3 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 46532, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60497/?k=xT303qVIZzteZQvF41CSEPG8BL6idBSKJCiPWqy34ig (it shows the board and acts on nothing; it can be shared)
      watcher: not running
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/932 | long gate - | -
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --after 6 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 6
- [x] with no client subscribed, `status` prints the server's PID as the forge reader, idle
    $ chantier --project other file Server moved idea  → exit 0
      filed projects/other/changes/1-inbox/server-moved-idea; write the intent and grill the CR here
      planning sync: pending: not pushed yet (18 paths)
- [x] a `backlog.move` through the API reaches a `project` subscription as an event with a new rev within 3 s (0.1 s)
- [x] a second `board ` answers `board already running at`
- [x] a second `board --seat sess-o` answers `board already running at`
- [x] a watcher of A started while the board runs subscribes, starts no board, and registers A's seat (the board's `seats` count grows)
- [x] a merge on the forge ends the watcher with the `forge saw merged` line
- [x] the journal holds the merge once, written by the forge reader
- [x] a watcher restarted with `--after 1` subscribes
- [x] the board killed hard, A's watcher starts a new one within its next reconnection
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 19 paths changed since 19:15, 0 commits to push
      last closed: none
      forge reader: PID 54796, the Chantier Board, idle (no client subscribed); its last read of the forge is none yet, so a merge since then is not shown here
      watch: this session's watcher runs but is not subscribed to the forge reader (the forge reader, PID 54796, sees no subscriber); for the Chief of Staff: stop the stray server if one runs, run board --restart, then start the watcher again; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 7
      figures: 3 CRs: 3 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 54796, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60568/?k=xT303qVIZzteZQvF41CSEPG8BL6idBSKJCiPWqy34ig (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/932 | long gate - | -
      forge saw merged: CR-101 https://github.com/acme/demo/pull/930 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 19 paths changed since 19:15, 0 commits to push
      last closed: none
      forge reader: PID 54796, the Chantier Board, last read 2026-12-26T18:15:51Z
      watch: this session's watcher runs; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 7
      figures: 3 CRs: 3 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 54796, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60568/?k=xT303qVIZzteZQvF41CSEPG8BL6idBSKJCiPWqy34ig (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/932 | long gate - | -
      forge saw merged: CR-101 https://github.com/acme/demo/pull/930 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/2 queued 3 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/2; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: pending, 19 paths changed since 19:15, 0 commits to push
      last closed: none
      forge reader: PID 54796, the Chantier Board, last read 2026-12-26T18:15:52Z
      watch: this session's watcher runs; pull path: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 7
      figures: 3 CRs: 3 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: running, PID 54796, chantier 0.19.0, C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:60568/?k=xT303qVIZzteZQvF41CSEPG8BL6idBSKJCiPWqy34ig (it shows the board and acts on nothing; it can be shared)
      watcher: this session's runs
      CR-101 queued r0/3 https://github.com/acme/demo/pull/930 | long gate - | -
      CR-102 queued r0/3 https://github.com/acme/demo/pull/931 | long gate - | -
      CR-103 queued r0/3 https://github.com/acme/demo/pull/932 | long gate - | -
      forge saw merged: CR-101 https://github.com/acme/demo/pull/930 into main at 2026-11-16T10:00:00Z; for the steering session: order merged CR-101
- [x] `status` names the new board as the forge reader, reading for the resubscribed watcher
- [x] the next merge still wakes the watcher, resubscribed from its cursor
- [x] the board the watcher started is still alive after the watcher's end
    $ chantier --project demo seat leave sess-a  → exit 0
      seat none
- [x] it stops once its seat is released, its `board` entry removed
    $ chantier --project demo seat take sess-a  → exit 0
      seat sess-a
      title: none given; this session's title is "[Battle] 💬 Demo · CoS (Batch 01)"
      rename it now ($CHANTIER host set-own-title): `set_session_title` renames the session itself (the Chief of Staff, a Griller, the Foreman).
      then: $CHANTIER seat take sess-a --title "[Battle] 💬 Demo · CoS (Batch 01)"
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --after 8 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/server/surface/projects/demo" watch --once --after 8
      planning sync: synced, never pushed
- [x] a watcher with no board starts one
    $ chantier --project demo file Idle final idea  → exit 0
      filed projects/demo/changes/1-inbox/idle-final-idea; write the intent and grill the CR here
      planning sync: pending: not pushed yet (1 paths)
- [x] a watcher left with no event ends with the `no event for <name> in 2 h` line
- [x] the board then stops by itself with no subscriber, its `board` entry removed
- [x] its planning sync's final cycle pushed the change made just before
- [x] a live older board in `server.json` refuses the new one with its stop command, and its key is read
- [x] the batch record is unchanged and only read-only `api graphql` calls were made
- [x] `chantier/` holds only `board.json`, `board.json.lock`, `board-forge.lock`, `board-sync.lock`, `board-sync.wake`, the older build's `server.json`, `hub.lock` and `writer.lock` (the guard) and the `watch-<project>/<session>.lock` files

## 20. A planning surface: the project's plans in a repository of their own
    $ chantier preflight  → exit 0
      P1 ok   host is Claude Desktop
      P6 ok   a planning surface with projects demo, other: pass --project <name>
      P4 ok   the plugin's agents are at 0.19.0 on claude
      P5 ok   chantier 0.19.0, uv and git found
      P10 warn every batch: 4 of 37 commands its agents run are not allowed by your settings (~/.claude/settings.json, .claude/settings.json, .claude/settings.local.json): uv run --script "C:/Users/gaeta/Projets/chantier.worktree... (add Bash(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *), PowerShell(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *)); uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/bat... (add Bash(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *), PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *)); glab mr close 12 (add Bash(glab mr close*), PowerShell(glab mr close*)); glab mr reopen 12 (add Bash(glab mr reopen*), PowerShell(glab mr reopen*)); the host's auto-mode classifier judges each command at run time, and in a remote session (Remote Control) nobody may be there to answer its prompt: every batch may stop at the first one; the rules are in C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/hosts/claude-code.md, "Allow rules"; stale chantier rules, remove them by hand: Bash(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); not checked here: a stack, a release on its own, fixes on a grant (checked at the go when the batch uses them)
      P2, P3, P9 and 'not unattended' are the Chief of Staff's own checks
      preflight passed
- [x] preflight at a surface lists its projects and passes
    $ chantier status  → exit 2
      stderr: error: this is a planning surface with projects demo, other: pass --project <name>
- [x] a command at a surface with two projects exits 2 naming both
    $ chantier --project demo preflight  → exit 2
      P1 ok   host is Claude Desktop
      P4 ok   the plugin's agents are at 0.19.0 on claude
      P5 ok   chantier 0.19.0, uv and git found
      P6 ok   in the main checkout of the surface surface
      P7 ok   not a linked worktree
      P8 FAIL no clone of the project at C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code (remote C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\origin.git): clone it there
      P12 ok   no chantier.yaml: the plugin's agents and models
      P11 ok   the surface is on its default branch (main)
      P13 ok   the planning sync runs: synced, never pushed
      P14 ok   no other batch on this surface
      P10 warn every batch: 4 of 37 commands its agents run are not allowed by your settings (~/.claude/settings.json, .claude/settings.json, .claude/settings.local.json): uv run --script "C:/Users/gaeta/Projets/chantier.worktree... (add Bash(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *), PowerShell(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *)); uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/bat... (add Bash(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *), PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *)); glab mr close 12 (add Bash(glab mr close*), PowerShell(glab mr close*)); glab mr reopen 12 (add Bash(glab mr reopen*), PowerShell(glab mr reopen*)); the host's auto-mode classifier judges each command at run time, and in a remote session (Remote Control) nobody may be there to answer its prompt: every batch may stop at the first one; the rules are in C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/hosts/claude-code.md, "Allow rules"; stale chantier rules, remove them by hand: Bash(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); not checked here: a stack, a release on its own, fixes on a grant (checked at the go when the batch uses them)
      P2, P3, P9 and 'not unattended' are the Chief of Staff's own checks
      preflight FAILED: start nothing
- [x] a missing clone fails preflight and names the path and the remote
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
- [x] `init` makes the planning folder and its .gitignore of local files
- [x] a CR's work/gates/ is ignored at any depth of the planning folder
    $ chantier --project demo preflight  → exit 0
      P1 ok   host is Claude Desktop
      P4 ok   the plugin's agents are at 0.19.0 on claude
      P5 ok   chantier 0.19.0, uv and git found
      P6 ok   in the main checkout of the surface surface
      P7 ok   not a linked worktree
      P8 ok   project instructions: AGENTS.md
      P12 ok   projects/demo/chantier.yaml valid: 0 roles configured
      P11 ok   the surface is on its default branch (main)
      P13 ok   the planning sync runs: synced, never pushed
      P14 ok   no other batch on this surface
      P10 warn every batch: 4 of 37 commands its agents run are not allowed by your settings (~/.claude/settings.json, .claude/settings.json, .claude/settings.local.json): uv run --script "C:/Users/gaeta/Projets/chantier.worktree... (add Bash(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *), PowerShell(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *)); uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/bat... (add Bash(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *), PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *)); glab mr close 12 (add Bash(glab mr close*), PowerShell(glab mr close*)); glab mr reopen 12 (add Bash(glab mr reopen*), PowerShell(glab mr reopen*)); the host's auto-mode classifier judges each command at run time, and in a remote session (Remote Control) nobody may be there to answer its prompt: every batch may stop at the first one; the rules are in C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/hosts/claude-code.md, "Allow rules"; stale chantier rules, remove them by hand: Bash(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); not checked here: a stack, a release on its own, fixes on a grant (checked at the go when the batch uses them)
      P2, P3, P9 and 'not unattended' are the Chief of Staff's own checks
      preflight passed
- [x] preflight passes in the surface's main checkout
    $ chantier --project demo file Surface work  → exit 0
      filed projects/demo/changes/1-inbox/surface-work; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\1-inbox\surface-work --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/surface-work (P1)
    $ chantier --project demo file Surface second  → exit 0
      filed projects/demo/changes/1-inbox/surface-second; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\1-inbox\surface-second --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/surface-second (P1)
    $ chantier --project demo summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\2-backlog\P1\surface-work --title Surface work --summary A surface CR.  → exit 0
      summary set projects/demo/changes/2-backlog/P1/surface-work (origin verbal; 4 files)
    $ chantier --project demo summary lint  → exit 2
      1 gap(s) in 2 CRs
      2-backlog/P1/surface-second: no summary → summary set 2-backlog/P1/surface-second --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] `summary set` and `lint` with --project write and read the surface's project, and its .gitignore does not ignore summary.json
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\2-backlog\P1\surface-work --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Surface work: 2-backlog/P1/surface-work -> 4-batch/1-pending/101-surface-work
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 4
- [x] the batch opens in the project's planning folder, the CR path is relative to it
    $ chantier --project demo playbook  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] the project folder's timing prints `[surface project]`, the brief and `playbook --batch` carry it
    $ chantier --project demo playbook  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] a surface root, a project folder and a code repository each set the Coder's model: `playbook` prints the repository's with its label, with `--batch` too
    $ chantier --project demo playbook  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) [reset in repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) [reset in repository] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] the repository's `model: default` takes the model back to the shipped one, `[reset in repository]`
    $ chantier --project demo playbook  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 4, markers 0; batch slots 4
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] with the repository's file removed, `playbook` prints the project folder's value `[surface project]`, read now by the running batch too
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 0 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      another session wrote 1-inbox/surface-work (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/surface-work (moved from 1-inbox/surface-work); for the Chief of Staff: tell the user, act on nothing
      another session wrote 1-inbox/surface-second (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/surface-second (moved from 1-inbox/surface-second); for the Chief of Staff: tell the user, act on nothing
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 4
- [x] the board's `config.get` at a surface answers the view: writable, no file yet, a batch open
- [x] `config.put` with a batch open writes the project folder's file and answers `applies at the next start`
- [x] that save of a role's model appends one `config@1` line, by the board, keyed on the role
- [x] the board's code committed nothing: the surface's HEAD did not move and the file waits for its planning sync
- [x] `config.put` of `batch.slots` says what happens to the batch, with no `applies at the next batch` line
- [x] a running `chantier watch` ends with the `config changed on the board` line and its cursor
- [x] `config.put` of `specifying.parallel` says it applies from the next start
- [x] the watcher ends with the `specifying.parallel 4 -> 1` line
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: not running: writes to the surface are refused (but the inbox's and the backlog's, written with `--unpublished`, and what `init` creates, kept on this machine unpublished; for an isolated Griller: `help griller-offline`); for the Chief of Staff: start the watcher, which starts the Chantier Board (the "watch: not running" line's command), or, on a host that cannot run the watcher, $CHANTIER board --seat <session id> --forge-always
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      config changed on the board: batch.slots 4 -> 6; batch-01 keeps 4 until an order slots
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      config changed on the board: batch.slots 4 -> 6; batch-01 keeps 4 until an order slots
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/1 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/1; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      config changed on the board: batch.slots 4 -> 6; batch-01 keeps 4 until an order slots
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
- [x] `status` prints the slots change once, the specifying one never
    $ chantier --project demo order slots --note 6  → exit 0
      [chief-of-staff→foreman] order O-1: slots 6
      slots 6
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/6 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/6; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      orders the CLI applied, the Foreman marks each `order done <O-k> --epoch <n>`: O-1 slots 6
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/6 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/6; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      orders the CLI applied, the Foreman marks each `order done <O-k> --epoch <n>`: O-1 slots 6
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
- [x] after an `order slots`, `status` no longer prints the line
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] `playbook` prints the limits with the project folder's label, the marker and `at the limit`
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 2m [surface project]
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] `playbook` prints the wake rule after the limits: the shipped 20s with no label, then the project folder's 2m with its label
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook  → exit 0
      playbook: projects/demo/chantier.yaml, valid, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
    $ chantier --project demo playbook --batch batch-01  → exit 0
      playbook: chantier.yaml, projects/demo/chantier.yaml, C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/chantier.yaml as batch-01 opened it, host claude
      board-griller: agent=chantier:board-griller model=opus (claude-opus-5-6, Claude Opus 5.6)
      coder: agent=chantier:coder model=opus (claude-opus-5-6, Claude Opus 5.6) [surface project] escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      conflict-resolver: agent=chantier:conflict-resolver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      cr-driver: agent=chantier:cr-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      debugger: agent=chantier:debugger model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) escalation=opus (claude-opus-5-6, Claude Opus 5.6)
      demo-driver: agent=chantier:demo-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      inspector: agent=chantier:inspector model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      investigator: agent=chantier:investigator model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      pruning-driver: agent=chantier:pruning-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      qa-driver: agent=chantier:qa-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      release-driver: agent=chantier:release-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6)
      spec-writer: agent=chantier:spec-writer model=opus (claude-opus-5-6, Claude Opus 5.6)
      stack-driver: agent=chantier:stack-driver model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      study-reviewer: agent=chantier:study-reviewer model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-6, Claude Opus 5.6) effort=medium
      verifier: agent=chantier:verifier model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      foreman: model=sonnet (claude-sonnet-5-6, Claude Sonnet 5.6) effort=medium
      researcher: model=opus (claude-opus-5-6, Claude Opus 5.6) effort=high
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      limits: specifying 1 [surface project], markers 1 (marker-cr); batch slots 6 [surface project]; specifying at the limit
      context: autocompact 300000, maximum 400000
      On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
      events: wake every 20s
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      escalate: coder opus (claude-opus-5-6, Claude Opus 5.6); conflict-resolver opus (claude-opus-5-6, Claude Opus 5.6); debugger opus (claude-opus-5-6, Claude Opus 5.6)
- [x] `playbook` prints the saved model, for the running batch too
    $ chantier --project demo sync now  → exit 0
      planning sync: pending, 13 paths changed since 19:17, 0 commits to push
- [x] the planning sync commits the file and pushes it
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\2-backlog\P1\surface-second --direct --default-branch main  → exit 2
      stderr: error: batch-01 is not closed (a paused batch stays until `close`): `order add` joins new work to it
- [x] a second open on the same project is refused
    $ chantier --project other file Other work  → exit 0
      filed projects/other/changes/1-inbox/other-work; write the intent and grill the CR here
    $ chantier --project other triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\other\changes\1-inbox\other-work --priority P1  → exit 0
      triaged projects/other/changes/2-backlog/P1/other-work (P1)
    $ chantier --project other init  → exit 0
      exists  projects/other/project.md
      exists  projects/other/checkout.yml
      created projects/other/chantier.yaml
      exists  projects/other/changes/1-inbox
      exists  projects/other/changes/2-backlog
      created projects/other/changes/3-ready
      created projects/other/changes/4-batch/1-pending
      created projects/other/changes/4-batch/2-actives
      created projects/other/changes/4-batch/3-done
      created projects/other/changes/5-archives
      created projects/other/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface-origin.git, projects/other
      propose README.md: | [other](projects/other/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project other open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\other\changes\2-backlog\P1\other-work --direct --default-branch main  → exit 2
      stderr: error: projects/other/chantier.yaml:6: role "coder": Copilot cannot start a named agent with a model (references/hosts/copilot.json, row "model-at-start"): remove "model" for coder under hosts.copilot.roles, or name the model in your agent's own file
- [x] on Copilot, the user's own agent with a model is refused by `open` (exit 2, the line named, the cause given) and nothing moved
    $ chantier --project other playbook  → exit 0
      playbook: projects/other/chantier.yaml, valid, host copilot
      board-griller: agent=chantier-board-griller model=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6)
      coder: agent=(generic) model=gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra) (generic) [surface project] tools=(the caller's, not restricted) escalation=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
      conflict-resolver: agent=chantier-conflict-resolver model=gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra) escalation=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
      cr-driver: agent=chantier-cr-driver model=claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
      debugger: agent=chantier-debugger model=gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra) escalation=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
      demo-driver: agent=chantier-demo-driver model=claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
      inspector: agent=chantier-inspector model=gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol)
      investigator: agent=chantier-investigator model=gpt-5.6-luna (gpt-5.6-luna, GPT-5.6 Luna)
      pruning-driver: agent=chantier-pruning-driver model=claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
      qa-driver: agent=chantier-qa-driver model=claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
      release-driver: agent=chantier-release-driver model=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6)
      retro-critic: agent=chantier-retro-critic model=claude-fable-5.2 (claude-fable-5.2, Claude Fable 5.2) next=gemini-4-neon (gemini-4-neon, Gemini 4 Neon) (generic), gpt-6.2-astra (gpt-6.2-astra, GPT-6.2 Astra) (generic), claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic), gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) (generic)
      spec-critic: agent=chantier-spec-critic model=claude-fable-5.2 (claude-fable-5.2, Claude Fable 5.2) next=gemini-4-neon (gemini-4-neon, Gemini 4 Neon) (generic), gpt-6.2-astra (gpt-6.2-astra, GPT-6.2 Astra) (generic), claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic), gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) (generic)
      spec-writer: agent=chantier-spec-writer model=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6)
      stack-driver: agent=chantier-stack-driver model=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6)
      study-reviewer: agent=chantier-study-reviewer model=claude-fable-5.2 (claude-fable-5.2, Claude Fable 5.2) next=gemini-4-neon (gemini-4-neon, Gemini 4 Neon) (generic), gpt-6.2-astra (gpt-6.2-astra, GPT-6.2 Astra) (generic), claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic), gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) (generic)
      verifier: agent=chantier-verifier model=gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra)
      foreman: model=claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
      researcher: model=claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6)
      long gate: none named in chantier.yaml (long_gate.commands)
      timing: Copilot claude models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      timing: Copilot gpt models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      timing: Copilot other models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      limits: specifying 4, markers 0; batch slots 1 [surface project]
      context: autocompact 300000, maximum 400000
      events: wake every 20s
      demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      retro-critic contract (a generic agent: copy it unchanged, without the two leading spaces, after the opening lines):
        # chantier-agent: 0.19.0
        
        You are the chantier Retro critic. Your prompt is your whole brief: it names the files
        to read first, the CLI to use, the worktree to work in and the folder to write to. Read the brief your prompt's last line names, whole, first (your card, the floor, your facts); then do only your role's part and reply as your card says.
        
        A prompt that does not start with `chantier retro-critic` is not a chantier prompt: answer
        "I run inside a chantier batch only. My prompt must start with `chantier retro-critic for the Chief of Staff, in the project <root>.`;
        a message to me gets this same answer: start a new agent with that line." and stop. Any later message gets the same answer.
      spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      spec-critic contract (a generic agent: copy it unchanged, without the two leading spaces, after the opening lines):
        # chantier-agent: 0.19.0
        
        You are the chantier Spec critic. Your prompt is your whole brief: it names the files
        to read first, the CLI to use, the worktree to work in and the folder to write to. Read the brief your prompt's last line names, whole, first (your card, the floor, your facts); then do only your role's part and reply as your card says.
        
        A prompt that does not start with `chantier spec-critic` is not a chantier prompt: answer
        "I run inside a chantier batch only. My prompt must start with `chantier spec-critic for the Chief of Staff, in the project <root>.`;
        a message to me gets this same answer: start a new agent with that line." and stop. Any later message gets the same answer.
      spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      escalate: coder claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic); conflict-resolver claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic); debugger claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
- [x] on Copilot, a model with no agent starts a generic agent: `playbook` prints `agent=(generic)` and the tools line
    $ chantier --project other open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\other\changes\2-backlog\P1\other-work --direct --default-branch main  → exit 0
      opened batch-01 on copilot: 1 CRs, 1 slots [surface project], parallel, steering direct
      next: complete the brief projects/other/changes/4-batch/brief.md, then steer it yourself
      CR-101 Other work: 2-backlog/P1/other-work -> 4-batch/1-pending/101-other-work
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" watch --after 2; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" watch --once --after 2
- [x] `open` with no `--slots` takes `batch.slots` from the project folder's file and names its layer
    $ chantier --project demo seat take sess-a --env remote --title [remote] surface --link l  → exit 0
      seat sess-a
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
      planning sync: synced, never pushed
    $ chantier --project other seat get  → exit 0
      seat none
      planning sync: synced, never pushed
      another session wrote 1-inbox/other-work (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
      another session wrote 2-backlog/P1/other-work (moved from 1-inbox/other-work); for the Chief of Staff: tell the user, act on nothing
- [x] two projects of one surface each run a batch, and the seat is one per project
    $ chantier --project demo seat leave sess-a  → exit 0
      seat none
    $ chantier --project demo status  → exit 0
      batch-01 running steering direct (the Chief of Staff) shape parallel live 0/6 queued 1 foreman none e0 heartbeat never spent unknown
      batch: shape parallel; slots 0/6; steering direct (the Chief of Staff); rounds 3; budget none (spent unknown); long gate owed: none; merges: the user; floor: C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/floor.md (after a compaction, run your brief again)
      planning sync: synced, never pushed
      other batches on this surface: other batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      last closed: none
      forge reader: none running; its last read of the forge is none yet, so a merge since then is not shown here
      figures: 1 CRs: 1 queued; started 1 min ago; spent unknown; no merged CR priced yet
      merged in this batch: none yet
      server: not running
      watcher: not running
      CR-101 queued r0/3 - | long gate - | -
      orders the CLI applied, the Foreman marks each `order done <O-k> --epoch <n>`: O-1 slots 6
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --after 7 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" watch --once --after 7
- [x] `status --project demo` holds the other batch of the surface: project, batch, state, steering and its Drivers
    $ chantier --project other preflight  → exit 0
      P1 ok   host is Claude Desktop
      P4 ok   the plugin's agents are at 0.19.0 on claude
      P5 ok   chantier 0.19.0, uv and git found
      P6 ok   in the main checkout of the surface surface
      P7 ok   not a linked worktree
      P8 ok   project instructions: AGENTS.md
      P12 ok   projects/other/chantier.yaml valid: 0 roles configured
      P11 ok   the surface is on its default branch (main)
      P13 ok   the planning sync runs: synced, never pushed
      P14 ok   other batches on this surface: demo batch-01 running, steering direct (the Chief of Staff), 0 Drivers
      P10 warn every batch: 4 of 37 commands its agents run are not allowed by your settings (~/.claude/settings.json, .claude/settings.json, .claude/settings.local.json): uv run --script "C:/Users/gaeta/Projets/chantier.worktree... (add Bash(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *), PowerShell(uv run --script "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/scripts/chantier.py" *)); uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/bat... (add Bash(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *), PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier *)); glab mr close 12 (add Bash(glab mr close*), PowerShell(glab mr close*)); glab mr reopen 12 (add Bash(glab mr reopen*), PowerShell(glab mr reopen*)); the host's auto-mode classifier judges each command at run time, and in a remote session (Remote Control) nobody may be there to answer its prompt: every batch may stop at the first one; the rules are in C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier/references/hosts/claude-code.md, "Allow rules"; stale chantier rules, remove them by hand: Bash(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); PowerShell(uvx --from "C:/Users/gaeta/Projets/chantier" chantier *) (C:\Users\gaeta\.claude\settings.json); not checked here: a stack, a release on its own, fixes on a grant (checked at the go when the batch uses them)
      P2, P3, P9 and 'not unattended' are the Chief of Staff's own checks
      preflight passed
- [x] `preflight --project other` holds a P14 line naming demo's batch and still passes
    $ chantier --project other foreman set uuid-chief --epoch 1 --batch batch-01  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project other take CR-101 --epoch 1 --batch batch-01  → exit 0
      took CR-101 (1 of 1 slots held), lease 1 until 18:28:01 UTC
      CR-101 "Other work" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt2\batch-01-CR-101 branch chantier/batch-01/cr-101-other-work base origin/main; not created yet: a Driver creates it first
      clone: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2 (`git -C` it to create the worktree)
      archive: not in the PR
      archive rule: no archive in the worktree, no `.agents/changes/` path in the diff, no `delivery.md`
      PR: none; head -
      rounds: 0 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Copilot claude models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      timing: Copilot gpt models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      timing: Copilot other models: steering wake 4 min, cache TTL 5 min, CI re-runs 1
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      lease: 1 (pass --lease 1 on your commands, each renews it; at a wake that runs none: lease CR-101 renew --lease 1)
      brief: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" brief cr-driver CR-101 --lease 1 --batch batch-01
      next: run it; pass its output above `=== start`, unchanged, as the Driver's whole prompt, and start it with the model and effort of the start block
    $ chantier --project other --project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other brief cr-driver CR-101 --lease 1 --batch batch-01  → exit 0
      chantier cr-driver for CR-101 "Other work" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt2\batch-01-CR-101 branch chantier/batch-01/cr-101-other-work base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/.git/chantier/briefs/other/batch-01/CR-101-cr-driver.md whole, first.
      === start (not part of the prompt)
      agent: chantier-cr-driver
      model: claude-sonnet-5.6 (claude-sonnet-5.6, Claude Sonnet 5.6)
- [x] a project that does not ask for its archive in the PR gets `archive: not in the PR` in the facts, and its CR Driver writes only the CR folder
    $ chantier --project other brief coder CR-101 --batch batch-01  → exit 0
      chantier coder for CR-101 "Other work" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code2.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/wt2/batch-01-CR-101; C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other/changes/4-batch/2-actives/101-other-work
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt2\batch-01-CR-101 branch chantier/batch-01/cr-101-other-work base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/.git/chantier/briefs/other/batch-01/CR-101-coder.md whole, first.
      === start (not part of the prompt)
      agent: (generic)
      model: gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra) (generic)
      escalation: claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
- [x] `brief coder` gives the generic Coder's contract in its brief, and its start block says `agent: (generic)` and the model
    $ chantier --project demo foreman set uuid-chief --epoch 1  → exit 0
      foreman uuid-chief epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo foreman transcript uuid-chief --epoch 1  → exit 0
      transcript uuid-chief
    $ chantier --project demo order done O-1 --epoch 1  → exit 0
      O-1 done
      next: a free slot (0 of 6 held): take now, in this order, as far as the slots go: CR-101 (`take CR-101 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold, a park or a wait for an environment keeps a CR back; in doubt about a dependency, record it (`order after`) and take the next one
    $ chantier --project demo take CR-101 --epoch 1  → exit 0
      took CR-101 (1 of 6 slots held), lease 1 until 18:28:08 UTC
      CR-101 "Surface work" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt\batch-01-CR-101 branch chantier/batch-01/cr-101-surface-work base origin/main; not created yet: a Driver creates it first
      clone: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code (`git -C` it to create the worktree)
      archive: in the PR at .agents/changes/5-archives/261226-1818-101-surface-work/
      archive rule: before each `handback CR-101 ready`, commit at that path, with the change, `intake/`, `evidence/`, `01-intent.md`, `02-answers.md`, `03-change-spec.md`, `delivery.md` (what the PR delivers, from the body's summary, with the PR link once known) and `STATUS.md` as it stands; no `work/`, no log; current each round; a prototype: `help pr-extras`
      PR: none; head -
      rounds: 0 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      lease: 1 (pass --lease 1 on your commands, each renews it; at a wake that runs none: lease CR-101 renew --lease 1)
      brief: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" brief cr-driver CR-101 --lease 1 --batch batch-01
      next: run it; pass its output above `=== start`, unchanged, as the Driver's whole prompt, and start it with the model and effort of the start block
    $ chantier --project demo agents set CR-101 agent-1 --epoch 1  → exit 0
      CR-101 → agent-1
    $ chantier --project demo --project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo brief cr-driver CR-101 --lease 1 --batch batch-01  → exit 0
      chantier cr-driver for CR-101 "Surface work" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work; C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/wt/batch-01-CR-101/.agents/changes/5-archives/261226-1818-101-surface-work/
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt\batch-01-CR-101 branch chantier/batch-01/cr-101-surface-work base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/.git/chantier/briefs/demo/batch-01/CR-101-cr-driver.md whole, first.
      === start (not part of the prompt)
      agent: chantier:cr-driver
      model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      effort: medium
- [x] the `brief:` command `take CR-101` prints gives the cr-driver's short prompt and writes its brief in the git folder, with the card, the floor, the facts and the host rows
- [x] `take CR-101`'s cr-driver prompt is four lines, with the worktree line and one `writes:` line: the CR folder, then the absolute archive path
- [x] `take CR-101`'s cr-driver prompt's brief holds the `Rewrites:` line with the CR's branch and lease, between `writes:` and `Steering:`
- [x] `take` prints the timing the batch opened with, though the project's file is gone
- [x] the facts carry `cli:` with --project, the clone and the archive path
- [x] the worktree is created under the project's `worktrees` folder, outside the surface
    $ chantier --project demo rules  → exit 0
      project:
      C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/AGENTS.md (5 lines)
      C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/CONTRIBUTING.md (3 lines)
      surface:
      C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/AGENTS.md (3 lines)
- [x] `rules` lists the project's instructions, then the surface's
- [x] after the take: the surface's git lists no local file
- [x] after the take: and still lists the CR's documents
- [x] E7: the files of a second long-gate slot and a move-up marker are not published by the surface
- [x] `board` at a surface starts with the link and its key
    $ chantier --project other seat take sess-b --env remote --title [remote] other --link l  → exit 0
      seat sess-b
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/other" watch --once --after 2
      planning sync: syncing
- [x] a second session's `board --project other --port 0 --seat <id>` prints `board already running at` the same link and its file-watch line, exit 0, and `/api/board` answers its PID
- [x] the surface's board serves both projects (`surface: true`, two lines)
- [x] the project's state lists its CR
- [x] the other project's folder is reached through its own id
- [x] the surface's board refuses the other project's folder through a `..` path
- [x] the surface's board refuses the code clone through a `..` path
    $ chantier --project other seat leave sess-b  → exit 0
      seat none
    $ chantier --project demo round CR-101 --note edit surface.py --lease 1  → exit 0
      round 1 of 3 for CR-101
      CR-101 "Surface work" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/surface/projects/demo/changes/4-batch/2-actives/101-surface-work/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt\batch-01-CR-101 branch chantier/batch-01/cr-101-surface-work base origin/main
      clone: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code (`git -C` it to create the worktree)
      archive: in the PR at .agents/changes/5-archives/261226-1818-101-surface-work/
      archive rule: before each `handback CR-101 ready`, commit at that path, with the change, `intake/`, `evidence/`, `01-intent.md`, `02-answers.md`, `03-change-spec.md`, `delivery.md` (what the PR delivers, from the body's summary, with the PR link once known) and `STATUS.md` as it stands; no `work/`, no log; current each round; a prototype: `help pr-extras`
      PR: none; head -
      rounds: 1 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 20 min [surface project], cache TTL 60 min [surface project]
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      context: not measured (no transcript found for agent agent-1); autocompact 300000 (Claude Code compacts), maximum 400000
      next: the round's Coder, then its reviews; commit in C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt\batch-01-CR-101; then the hand-back: chantier.yaml names no long gate: the hand-back takes --no-gate "<the project's rule>"
    $ chantier --project demo gate CR-101 tests  → exit 0
      pass "C:\Users\gaeta\Projets\chantier.worktrees\batch-37-CR-695\.venv\Scripts\python.exe" -m compileall -q . at 81deb06
      log C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\4-batch\2-actives\101-surface-work\work\gates\20261226-191819.log
      next: `push CR-101 --lease 1` (origin/chantier/batch-01/cr-101-surface-work is not pushed)
    $ gh pr create --base main…  → exit 0
    $ chantier --project demo ship CR-101 https://github.com/acme/demo/pull/40 --lease 1  → exit 0
      recorded https://github.com/acme/demo/pull/40 (base main, head 81deb06, out of draft)
      off: no state was recorded before this move (`phase <cr> rebase`): it is not proved clean; a delta inspection is owed
      off: archive missing from the PR at .agents/changes/5-archives/261226-1818-101-surface-work/: commit it there (`archive rule:` of `handoff CR-101`); a project that ignores `.agents/changes/`: `note` it, no `git add -f`
      next: CI on https://github.com/acme/demo/pull/40 at 81deb06: green, start the Verifier at 81deb06; red, a new round (`round CR-101 --lease 1`)
- [x] `ship` says the archive is missing from the PR, at its path
    $ chantier --project demo ship CR-101 https://github.com/acme/demo/pull/40 --lease 1  → exit 0
      recorded https://github.com/acme/demo/pull/40 (base main, head a94b3c8, out of draft)
      off: the pass at 81deb06 does not carry: the rebase changed the patch (own commits: 1 at 81deb06 above 0d3f607, 2 at a94b3c8 above 0d3f607)
      off: the rebase changed the patch (own commits: 1 at 81deb06 above 0d3f607, 2 at a94b3c8 above 0d3f607); a delta inspection is owed
      off: no long gate passed at a94b3c8 (`chantier gate`)
      next: the long gate at a94b3c8: `gate CR-101 tests --lease 1`, or `--no-gate "<the project's rule>"` on the hand-back when the project's rules exempt CR-101
- [x] with the archive in the PR, `ship` raises nothing about it
- [x] the PR's archive holds the documents and the evidence, and no work folder
- [x] after the PR: the surface's git lists no local file
- [x] after the PR: and still lists the CR's documents
- [x] the project's clone stays clean: its worktrees hold the Driver's commits
    $ chantier --project demo gate CR-101 tests  → exit 0
      pass "C:\Users\gaeta\Projets\chantier.worktrees\batch-37-CR-695\.venv\Scripts\python.exe" -m compileall -q . at a94b3c8
      log C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\4-batch\2-actives\101-surface-work\work\gates\20261226-191828.log
      next: CI on https://github.com/acme/demo/pull/40 at a94b3c8: green, start the Verifier at a94b3c8; red, a new round (`round CR-101 --lease 1`)
    $ chantier --project demo verdict CR-101 VERIFIED  → exit 0
      verdict CR-101 VERIFIED at a94b3c8
      next: stop your background tasks (`host stop-own-background-task`), then `handback CR-101 ready https://github.com/acme/demo/pull/40 --lease 1`, then send its line to the Chief of Staff
    $ chantier --project demo handback CR-101 ready https://github.com/acme/demo/pull/40 --lease 1  → exit 0
      [driver CR-101→foreman] hand-back ready to merge https://github.com/acme/demo/pull/40
      CR-101 ready to merge
      next: send the hand-back line above to the Chief of Staff; nothing else is due from you
      driver-hand-back: A Driver's final report to a Foreman's Desktop session (proved)
        For a steering session of Claude Desktop (id `local_…`), a Driver sends one message: its final report, by `SubagentHandback`, at its end.
        Before its end a background subagent has no means to reach that session, and `SendMessage` to `main` does not reach it.
        The report's first line is the hand-back line, then every other line due (`anomaly`, `push`), one per line, as the cards word them.
        An `anomaly` is recorded when it happens: `$CHANTIER note <cr> "anomaly: <text>"`.
      driver-messages-steering-direct: A Driver messages its steering session in direct mode (untested)
        Direct mode run from Claude Desktop: the final report only, as `driver-hand-back` says, once, at the Driver's end.
        Direct mode run from a terminal or VS Code: `SendMessage` to `main`, and the `Steering:` line names it.
        This path was never tried for real here.
    $ chantier --project demo asks -- ready-to-merge CR-101 https://github.com/acme/demo/pull/40  → exit 0
      [foreman→chief-of-staff] ask A-1: ready-to-merge CR-101 https://github.com/acme/demo/pull/40
    $ gh pr merge https://github.com/acme/demo/pull/40 --rebase…  → exit 0
    $ chantier --project demo order merged CR-101  → exit 0
      [chief-of-staff→foreman] order O-2: merged CR-101
      merged CR-101: moved to 3-done
      cleanup: CR-101 worktree C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\wt\batch-01-CR-101 and branch chantier/batch-01/cr-101-surface-work removed
      paused batch-01: every CR is merged or cancelled; cost to date below
      report: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\4-batch\STATUS.md
      Spent: unknown (Chief of staff transcript not found: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\claude-projects\C--Users-gaeta-AppData-Local-Temp-cs-surface-board-r8iq3vb3-external-surface\uuid-chief.jsonl)
      next: the retro is offered to the user, drafted only on their yes; then offer the close (`chantier close`, then `close --yes` on the user's yes)
- [x] `order merged` writes delivery.md: the PR, the merge time, where the archive is
    $ chantier --project demo note CR-101 main checkout: already at 0d3f607  → exit 0
      ok
      context: not measured (no agent recorded); autocompact 300000 (Claude Code compacts), maximum 400000 (current settings)
- [x] the batch pauses once its CR is merged
    $ chantier --project demo close --batch batch-01 --yes  → exit 0
      closed batch-01: its files are deleted, 1 CRs archived
      1 CRs move from 3-done to 5-archives: CR-101
      retro: kept in projects/demo/changes/5-archives/batches/batch-01.md
      record: projects/demo/changes/5-archives/batches/batch-01.json closed
      the trashed CRs and the merged and done CRs' leftovers, to remove on the same word where they still exist (`git -C C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/external/code worktree remove --force`, `git branch -D`; for a folder git no longer knows, `git worktree prune` once it is deleted): none
      kept, moved out with their work: none
      final cost, up to now (nothing runs):
      Total: $0.00, no budget
      Chief of Staff, steering the batch $0.00 (100%), Drivers $0.00 (0%), workers $0.00 (0%)
      Most: -
      Chief of Staff, grill and specifications with the user (outside the budget): $0.00 since the batch opened (0 calls, 0 spec-writers, 0 spec critics)
      Chief of Staff, whole session: $0.00 ($0.00 of it in the batch's spend), context 10 tokens; not counted: 0 compactions since the batch opened, which leave no record (about $0.12 each)
      Not counted: compaction calls, which leave no record (about $0.12 each)
- [x] `close` puts the merged CR in 5-archives with its delivery.md, the gate log staying off the surface's git
- [x] `close` writes the batch's record and its retro in the surface's planning folder, and the CR's archive in its PR holds no retro.md and no record
- [x] after the close: the surface's git lists no local file
- [x] after the close: and still lists the CR's documents
    $ chantier --project demo validate  → exit 0
      2 gap(s) in 3 CRs
      gap 1-inbox/marker-cr: no request (no intake/*.md, 01-intent.md or 03-change-spec.md) → write its request or move the folder out
      gap 2-backlog/P1/surface-second: no summary → summary set 2-backlog/P1/surface-second --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] `validate` on a closed batch's planning folder exits 0 with no `error` line: archives with their delivery.md and the batches' records read clean
    $ chantier --project demo summary lint C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\external\surface\projects\demo\changes\5-archives\261226-1818-101-surface-work  → exit 2
      1 gap(s) in 1 CRs
      5-archives/261226-1818-101-surface-work: summary late (delivery.md new) → read them, then summary set 5-archives/261226-1818-101-surface-work --summary "<at most 300 characters>" or summary set 5-archives/261226-1818-101-surface-work --unchanged
- [x] the summary travelled through take, order merged and close, and the archive's new delivery.md makes it late

## 20b. The planning sync: a real `board --seat` commits and pushes the plan
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo seat take sess-w --env remote --title [remote] writer --link l  → exit 0
      seat sess-w
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 0 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 0
      planning sync: synced, never pushed
- [x] a board started with `--seat` on the surface prints its file-watch line, then its `planning sync:` line
    $ chantier --project demo file Writer plan  → exit 0
      filed projects/demo/changes/1-inbox/writer-plan; write the intent and grill the CR here
      planning sync: pending: not pushed yet (2 paths)
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\writer\surface\projects\demo\changes\1-inbox\writer-plan --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/writer-plan (P1)
      planning sync: pending: not pushed yet (2 paths)
- [x] `file` then `triage` reach the bare origin within the shortened bound
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 0 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 0
      planning sync: synced, pushed 19:18
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 0 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 0
      planning sync: synced, pushed 19:18
- [x] `seat` prints `planning sync: synced`
- [x] a commit pushed from a second clone of the surface is integrated
- [x] the CR that commit brought into `1-inbox` is told once, as `arrived@1` via `pull`
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 1 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 1
      planning sync: offline since 19:18, 1 commits not pushed: retries every 30 s
      surface pull brought 1-inbox/from-clone-cr (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 2
      planning sync: conflict with the remote on projects/demo/changes/2-backlog/P1/writer-plan/01-intent.md: for the Chief of Staff: integrate by rebase in the surface's checkout, resolve each file to your best guess or ask the user; the planning sync pushes once integrated
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 2 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 2
      planning sync: conflict with the remote on projects/demo/changes/2-backlog/P1/writer-plan/01-intent.md: for the Chief of Staff: integrate by rebase in the surface's checkout, resolve each file to your best guess or ask the user; the planning sync pushes once integrated
- [x] a conflicting change on both sides yields the conflict line in `seat` and the journal
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 4
      planning sync: synced, pushed 19:18
    $ chantier --project demo seat  → exit 0
      seat sess-w env remote title "[remote] writer" link l
      transcript uuid-chief
      watch: not running: for the Chief of Staff, start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/writer/surface/projects/demo" watch --once --after 4
      planning sync: synced, pushed 19:18
- [x] the Chief of Staff's resolution is pushed by the planning sync, `seat` is `synced`
    $ chantier --project demo file No writer  → exit 2
      stderr: error: file: the planning sync is not running: nothing written; for the Chief of Staff: start the watcher, which starts the Chantier Board (the "watch: not running" line's command), or, on a host that cannot run the watcher, $CHANTIER board --seat <session id> --forge-always; an isolated Griller: add `--unpublished` (`help griller-offline`)
- [x] the board stopped, `file` is refused with the planning sync's text and the folder is unchanged
    $ chantier --project demo file Isolated idea --unpublished  → exit 0
      filed projects/demo/changes/1-inbox/isolated-idea; write the intent and grill the CR here
      planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
    $ chantier --project demo summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\writer\surface\projects\demo\changes\1-inbox\isolated-idea --title Isolated idea --summary Filed with no server. --unpublished  → exit 0
      summary set projects/demo/changes/1-inbox/isolated-idea (origin verbal; 2 files)
      planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
- [x] with no server, `file` and `summary set --unpublished` write and say `not published`
- [x] a server started later publishes the filed CR and its recorded answer, once

## 21. A CR's summary: the linter and its commands
    $ chantier init  → exit 0
      created .agents/changes/1-inbox
      created .agents/changes/2-backlog
      created .agents/changes/3-ready
      created .agents/changes/4-batch/1-pending
      created .agents/changes/4-batch/2-actives
      created .agents/changes/4-batch/3-done
      created .agents/changes/5-archives
      created .agents/changes/6-trash
    $ chantier file Summary alpha  → exit 0
      filed .agents/changes/1-inbox/summary-alpha; write the intent and grill the CR here
    $ chantier summary lint  → exit 2
      1 gap(s) in 1 CRs
      1-inbox/summary-alpha: no summary → summary set 1-inbox/summary-alpha --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] `summary lint` on a filed item exits 2: the count first, then the `no summary` line with its command
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --title Alpha --summary Alpha is filed.  → exit 0
      summary set .agents/changes/1-inbox/summary-alpha (origin verbal; 1 files)
- [x] `summary set` writes summary.json: schema 1, a verbal origin, one source
    $ chantier summary lint  → exit 0
      no gap (1 CRs)
- [x] `lint` then says no gap
    $ chantier summary lint  → exit 0
      no gap (1 CRs)
- [x] a change in work/, evidence/ or STATUS.md, and a request rewritten with CRLF and a byte-order mark, make no gap
    $ chantier summary lint  → exit 2
      1 gap(s) in 1 CRs
      1-inbox/summary-alpha: summary late (02-answers.md new, intake/02-more.md new) → read them, then summary set 1-inbox/summary-alpha --summary "<at most 300 characters>" or summary set 1-inbox/summary-alpha --unchanged
- [x] a new `02-answers.md` and a new intake file make the summary late, naming both
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --title Alpha again  → exit 0
      summary set .agents/changes/1-inbox/summary-alpha (origin verbal; 1 files)
    $ chantier summary lint  → exit 2
      1 gap(s) in 1 CRs
      1-inbox/summary-alpha: summary late (02-answers.md new, intake/02-more.md new) → read them, then summary set 1-inbox/summary-alpha --summary "<at most 300 characters>" or summary set 1-inbox/summary-alpha --unchanged
- [x] `--title` alone leaves the summary late
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --unchanged  → exit 0
      summary set .agents/changes/1-inbox/summary-alpha (origin verbal; 3 files)
    $ chantier summary lint  → exit 0
      no gap (1 CRs)
- [x] `--unchanged` closes the gap and leaves the summary as it was
    $ chantier file Summary beta  → exit 0
      filed .agents/changes/1-inbox/summary-beta; write the intent and grill the CR here
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --title Beta --summary Beta.  → exit 0
      summary set .agents/changes/1-inbox/summary-beta (origin github #41; 2 files)
- [x] an `issue:` line https://github.com/o/r/issues/41 gives the origin github #41
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --title Beta --summary Beta.  → exit 0
      summary set .agents/changes/1-inbox/summary-beta (origin gitlab #12; 2 files)
- [x] an `issue:` line https://gitlab.com/o/r/-/issues/12 gives the origin gitlab #12
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --title Beta --summary Beta.  → exit 0
      summary set .agents/changes/1-inbox/summary-beta (origin jira CHT-118; 2 files)
- [x] an `issue:` line https://example.atlassian.net/browse/CHT-118 gives the origin jira CHT-118
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --title Beta --summary Beta.  → exit 1
      stderr: error: the issue: line's tracker is not known from its URL: add --tracker github|gitlab|jira
- [x] an unplaced URL is refused (exit 1), and summary.json is not touched
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --title Beta --summary Beta. --tracker gitlab  → exit 0
      summary set .agents/changes/1-inbox/summary-beta (origin gitlab #7; 2 files)
- [x] `--tracker gitlab` places it: gitlab #7
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --unchanged --tracker gitlab  → exit 1
      stderr: error: --tracker needs an `issue:` line: write the line in the CR's intent first
- [x] `--tracker` with no `issue:` line is refused (exit 1), nothing written
    $ chantier summary label C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --add Board,cli  → exit 0
      labels .agents/changes/1-inbox/summary-alpha: board, cli
      labels .agents/changes/1-inbox/summary-beta: board, cli
- [x] `label --add Board,cli` lowercases and stores both labels on both CRs
    $ chantier summary label C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --remove cli  → exit 0
      labels .agents/changes/1-inbox/summary-alpha: board
      labels .agents/changes/1-inbox/summary-beta: board
- [x] `label --remove cli` leaves `board`
    $ chantier summary label C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --add no way  → exit 1
      stderr: error: a label is lowercase letters, digits and hyphens, 24 characters at most, starting with a letter or digit: no way
- [x] a label with a space is refused (exit 1), nothing written
    $ chantier summary group C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --name board v1  → exit 0
      group .agents/changes/1-inbox/summary-alpha: board v1
      group .agents/changes/1-inbox/summary-beta: board v1
- [x] `group --name` puts both CRs in the group
    $ chantier summary group C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-beta --clear  → exit 0
      group .agents/changes/1-inbox/summary-beta: none
- [x] `group --clear` takes one out of its group, and labels and groups leave `sources` alone
    $ chantier file Summary delta  → exit 0
      filed .agents/changes/1-inbox/summary-delta; write the intent and grill the CR here
    $ chantier summary label C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-delta --add board  → exit 0
      labels .agents/changes/1-inbox/summary-delta: board
    $ chantier summary lint C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-delta  → exit 2
      1 gap(s) in 1 CRs
      1-inbox/summary-delta: no summary → summary set 1-inbox/summary-delta --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] a label on an item with no summary creates the file, and `lint` still says no summary
    $ chantier file Summary dropped  → exit 0
      filed .agents/changes/1-inbox/summary-dropped; write the intent and grill the CR here
    $ chantier abandon C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-dropped  → exit 0
      abandoned .agents/changes/6-trash/261226-1819-summary-dropped
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --summary one
two  → exit 1
      stderr: error: summary is one line of plain text: no newline or other control character
- [x] a newline in the summary is refused (exit 1), nothing written
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --summary xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx  → exit 1
      stderr: error: summary is 301 characters: the limit is 300
- [x] a summary of 301 characters is refused (exit 1), nothing written
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\6-trash\261226-1819-summary-dropped --title T --summary S  → exit 1
      stderr: error: a dropped CR keeps its summary as it is: restore it first
- [x] a folder of 6-trash is refused (exit 1), nothing written
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\STATUS.md --title T --summary S  → exit 1
      stderr: error: not a CR folder: .agents/changes/STATUS.md
- [x] a path that is not a CR folder is refused (exit 1), nothing written
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-delta --unchanged  → exit 1
      stderr: error: --title is required: this CR has no title yet
- [x] `--unchanged` on a new item is refused (exit 1), nothing written
    $ chantier summary lint C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha  → exit 2
      1 gap(s) in 1 CRs
      1-inbox/summary-alpha: summary.json unreadable (Invalid JSON: key must be a string at line 1 column 2) → repair or remove it, then summary set 1-inbox/summary-alpha --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] `lint` names an unreadable summary.json
    $ chantier summary set C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --title T --summary S  → exit 2
      stderr: error: summary.json unreadable (Invalid JSON: key must be a string at line 1 column 2); repair or remove it
- [x] `set` on it exits 2 and leaves it as it was
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\1-inbox\summary-alpha --priority P2  → exit 0
      triaged .agents/changes/2-backlog/P2/summary-alpha (P2)
- [x] `triage --priority P2` keeps summary.json with the folder
    $ chantier triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\2-backlog\P2\summary-alpha --ready  → exit 0
      triaged .agents/changes/3-ready/summary-alpha
- [x] `triage --ready` keeps it too
    $ chantier summary lint  → exit 2
      1 gap(s) in 3 CRs
      1-inbox/summary-delta: no summary → summary set 1-inbox/summary-delta --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] an archived CR is not walked by default
    $ chantier summary lint C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\5-archives\261101-1200-901-old-cr  → exit 2
      1 gap(s) in 1 CRs
      5-archives/261101-1200-901-old-cr: no summary → summary set 5-archives/261101-1200-901-old-cr --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] but is checked when named
    $ chantier open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\summary\proj\.agents\changes\3-ready\summary-alpha --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief .agents/changes/4-batch/brief.md, then steer it yourself
      CR-101 Summary alpha: 3-ready/summary-alpha -> 4-batch/1-pending/101-summary-alpha
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --after 5 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" watch --once --after 5
- [x] `open` keeps summary.json with the folder
    $ chantier file Summary spare  → exit 0
      filed .agents/changes/1-inbox/summary-spare; write the intent and grill the CR here
    $ chantier triage 1-inbox/summary-spare --priority P3  → exit 0
      triaged .agents/changes/2-backlog/P3/summary-spare (P3)
    $ chantier triage 1-inbox/summary-spare --priority P3  → exit 0
      triaged .agents/changes/2-backlog/P3/summary-spare (P3)
- [x] the STATUS files (index, batch, CR) are byte-identical with and without summary.json
    $ chantier file Summary many 0  → exit 0
      filed .agents/changes/1-inbox/summary-many-0; write the intent and grill the CR here
    $ chantier file Summary many 1  → exit 0
      filed .agents/changes/1-inbox/summary-many-1; write the intent and grill the CR here
    $ chantier file Summary many 2  → exit 0
      filed .agents/changes/1-inbox/summary-many-2; write the intent and grill the CR here
    $ chantier file Summary many 3  → exit 0
      filed .agents/changes/1-inbox/summary-many-3; write the intent and grill the CR here
    $ chantier file Summary many 4  → exit 0
      filed .agents/changes/1-inbox/summary-many-4; write the intent and grill the CR here
    $ chantier file Summary many 5  → exit 0
      filed .agents/changes/1-inbox/summary-many-5; write the intent and grill the CR here
    $ chantier file Summary many 6  → exit 0
      filed .agents/changes/1-inbox/summary-many-6; write the intent and grill the CR here
    $ chantier file Summary many 7  → exit 0
      filed .agents/changes/1-inbox/summary-many-7; write the intent and grill the CR here
    $ chantier file Summary many 8  → exit 0
      filed .agents/changes/1-inbox/summary-many-8; write the intent and grill the CR here
    $ chantier file Summary many 9  → exit 0
      filed .agents/changes/1-inbox/summary-many-9; write the intent and grill the CR here
    $ chantier file Summary many 10  → exit 0
      filed .agents/changes/1-inbox/summary-many-10; write the intent and grill the CR here
    $ chantier summary lint  → exit 2
      13 gap(s) in 15 CRs
      1-inbox/summary-delta: no summary → summary set 1-inbox/summary-delta --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-0: no summary → summary set 1-inbox/summary-many-0 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-1: no summary → summary set 1-inbox/summary-many-1 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-10: no summary → summary set 1-inbox/summary-many-10 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-2: no summary → summary set 1-inbox/summary-many-2 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-3: no summary → summary set 1-inbox/summary-many-3 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-4: no summary → summary set 1-inbox/summary-many-4 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-5: no summary → summary set 1-inbox/summary-many-5 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      … 5 more lines
- [x] more than ten gaps: the count is the first line and the output ends with `… N more lines`
    $ chantier summary lint  → exit 2
      13 gap(s) in 15 CRs
      1-inbox/summary-delta: no summary → summary set 1-inbox/summary-delta --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-0: no summary → summary set 1-inbox/summary-many-0 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-1: no summary → summary set 1-inbox/summary-many-1 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-10: no summary → summary set 1-inbox/summary-many-10 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-2: no summary → summary set 1-inbox/summary-many-2 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-3: no summary → summary set 1-inbox/summary-many-3 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-4: no summary → summary set 1-inbox/summary-many-4 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      1-inbox/summary-many-5: no summary → summary set 1-inbox/summary-many-5 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      … 5 more lines
    $ chantier validate  → exit 0
      13 gap(s) in 16 CRs
      gap 1-inbox/summary-delta: no summary → summary set 1-inbox/summary-delta --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-0: no summary → summary set 1-inbox/summary-many-0 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-1: no summary → summary set 1-inbox/summary-many-1 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-10: no summary → summary set 1-inbox/summary-many-10 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-2: no summary → summary set 1-inbox/summary-many-2 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-3: no summary → summary set 1-inbox/summary-many-3 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-4: no summary → summary set 1-inbox/summary-many-4 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-5: no summary → summary set 1-inbox/summary-many-5 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-6: no summary → summary set 1-inbox/summary-many-6 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-7: no summary → summary set 1-inbox/summary-many-7 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-8: no summary → summary set 1-inbox/summary-many-8 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 1-inbox/summary-many-9: no summary → summary set 1-inbox/summary-many-9 --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
      gap 2-backlog/P3/summary-spare: no summary → summary set 2-backlog/P3/summary-spare --title "<at most 72 characters>" --summary "<at most 300 characters: the CR's state now>"
- [x] `validate` exits 0 on gaps only, its count first and every gap printed, never cut at ten
- [x] each `no summary` line of `validate` is `gap ` and the matching `summary lint` line

## 20n. A planning surface: a CR done with no PR, archived (CR-590)
    $ chantier --project demo init  → exit 0
      exists  projects/demo/project.md
      exists  projects/demo/checkout.yml
      created projects/demo/chantier.yaml
      created projects/demo/changes/1-inbox
      created projects/demo/changes/2-backlog
      created projects/demo/changes/3-ready
      created projects/demo/changes/4-batch/1-pending
      created projects/demo/changes/4-batch/2-actives
      created projects/demo/changes/4-batch/3-done
      created projects/demo/changes/5-archives
      created projects/demo/changes/6-trash
      propose C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/code/AGENTS.md: - planning: file:///C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface-origin.git, projects/demo
      propose README.md: | [demo](projects/demo/project.md) | <description> |
      left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
    $ chantier --project demo file Surface answered  → exit 0
      filed projects/demo/changes/1-inbox/surface-answered; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\surface\projects\demo\changes\1-inbox\surface-answered --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/surface-answered (P1)
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\surface\projects\demo\changes\2-backlog\P1\surface-answered --done --note the grill answered it  → exit 0
      archived projects/demo/changes/5-archives/261226-1819-surface-answered: done with no PR, no batch
- [x] in a surface, `triage --done` archives the item in the project's folder with its `delivery.md`, no archive in a PR whatever the project asks
    $ chantier --project demo file Surface probe  → exit 0
      filed projects/demo/changes/1-inbox/surface-probe; write the intent and grill the CR here
    $ chantier --project demo triage C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\surface\projects\demo\changes\1-inbox\surface-probe --priority P1  → exit 0
      triaged projects/demo/changes/2-backlog/P1/surface-probe (P1)
    $ chantier --project demo open C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\surface\projects\demo\changes\2-backlog\P1\surface-probe --direct --slots 1 --default-branch main  → exit 0
      opened batch-01 on claude: 1 CRs, 1 slots, parallel, steering direct
      next: complete the brief projects/demo/changes/4-batch/brief.md, then steer it yourself
      CR-101 Surface probe: 2-backlog/P1/surface-probe -> 4-batch/1-pending/101-surface-probe
      watch: not running: for the Chief of Staff, take the seat first (uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo" seat take <session id>), then start in the background: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo" watch --after 4 --stream; after the user's no, at each user message: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo" watch --once --after 4
    $ chantier --project demo foreman set uuid-chief-surface --epoch 1  → exit 0
      foreman uuid-chief-surface epoch 1
      next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
    $ chantier --project demo take CR-101 --epoch 1  → exit 0
      took CR-101 (1 of 1 slots held), lease 1 until 18:29:44 UTC
      CR-101 "Surface probe" (change) working in batch batch-01 (parallel)
      cli: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo" <command> --batch batch-01
      brief: `brief <role> <cr>` gives each role its card, the floor and its facts; the project's rules rank above them: `rules`
      project instructions: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/code/AGENTS.md
      specification: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo/changes/4-batch/2-actives/101-surface-probe/03-change-spec.md
      folder: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo/changes/4-batch/2-actives/101-surface-probe (work/, evidence/)
      work: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo/changes/4-batch/2-actives/101-surface-probe/work
      scratch: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo/changes/4-batch/2-actives/101-surface-probe/work/scratch
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\wt\batch-01-CR-101 branch chantier/batch-01/cr-101-surface-probe base origin/main; not created yet: a Driver creates it first
      clone: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/code (`git -C` it to create the worktree)
      archive: in the PR at .agents/changes/5-archives/261226-1819-101-surface-probe/
      archive rule: before each `handback CR-101 ready`, commit at that path, with the change, `intake/`, `evidence/`, `01-intent.md`, `02-answers.md`, `03-change-spec.md`, `delivery.md` (what the PR delivers, from the body's summary, with the PR link once known) and `STATUS.md` as it stands; no `work/`, no log; current each round; a prototype: `help pr-extras`
      PR: none; head -
      rounds: 0 of 3
      notes: none
      gates before handback ready, at the PR's head not shipped yet (full SHA: gate log's first line):
        [ ] long gate passed (gate CR-101 <name> --lease <n> (none in chantier.yaml: ask the steering session); none in the project's rules: handback CR-101 ready --no-gate "<rule>")
        [ ] verdict VERIFIED (the Verifier: verdict CR-101 VERIFIED|"NOT VERIFIED")
      timing: Claude Code subagent: cache TTL 5 min, CI re-runs 1
      timing: Claude Code session: steering wake 55 min, cache TTL 60 min
      template: shipped (help pr-template pr-template-body)
      workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier)
      lease: 1 (pass --lease 1 on your commands, each renews it; at a wake that runs none: lease CR-101 renew --lease 1)
      brief: uvx --from "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695" chantier --skill "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-695/skills/chantier" --project "C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo" brief cr-driver CR-101 --lease 1 --batch batch-01
      next: run it; pass its output above `=== start`, unchanged, as the Driver's whole prompt, and start it with the model and effort of the start block
    $ chantier --project demo agents set CR-101 agent-1 --epoch 1  → exit 0
      CR-101 → agent-1
    $ chantier --project demo --project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo brief cr-driver CR-101 --lease 1 --batch batch-01  → exit 0
      chantier cr-driver for CR-101 "Surface probe" of batch batch-01, in the project C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/code.
      writes: C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/projects/demo/changes/4-batch/2-actives/101-surface-probe; C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/wt/batch-01-CR-101/.agents/changes/5-archives/261226-1819-101-surface-probe/
      worktree: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\wt\batch-01-CR-101 branch chantier/batch-01/cr-101-surface-probe base origin/main; not created yet: a Driver creates it first
      Read C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/surface/.git/chantier/briefs/demo/batch-01/CR-101-cr-driver.md whole, first.
      === start (not part of the prompt)
      agent: chantier:cr-driver
      model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
      effort: medium
- [x] the `brief:` command `take CR-101` prints gives the cr-driver's short prompt and writes its brief in the git folder, with the card, the floor, the facts and the host rows
- [x] `take CR-101`'s cr-driver prompt is four lines, with the worktree line and one `writes:` line: the CR folder, then the absolute archive path
- [x] `take CR-101`'s cr-driver prompt's brief holds the `Rewrites:` line with the CR's branch and lease, between `writes:` and `Steering:`
    $ chantier --project demo verdict CR-101 VERIFIED  → exit 0
      verdict CR-101 VERIFIED at 890354f
      next: `round CR-101 --lease 1` before the round's Coder
    $ chantier --project demo handback CR-101 ready work/findings.md --no-pr --lease 1  → exit 0
      [driver CR-101→foreman] hand-back findings ready: work/findings.md
      CR-101 findings ready: it opens no PR; the user's `order accept CR-101` ends it done
      verdict: VERIFIED at 890354f
      show the user the verdict and each warning before `order accept CR-101 --note "<the user's words>"` (`help no-pr-accept`)
      next: send the hand-back line above to the Chief of Staff; nothing else is due from you
      driver-hand-back: A Driver's final report to a Foreman's Desktop session (proved)
        For a steering session of Claude Desktop (id `local_…`), a Driver sends one message: its final report, by `SubagentHandback`, at its end.
        Before its end a background subagent has no means to reach that session, and `SendMessage` to `main` does not reach it.
        The report's first line is the hand-back line, then every other line due (`anomaly`, `push`), one per line, as the cards word them.
        An `anomaly` is recorded when it happens: `$CHANTIER note <cr> "anomaly: <text>"`.
      driver-messages-steering-direct: A Driver messages its steering session in direct mode (untested)
        Direct mode run from Claude Desktop: the final report only, as `driver-hand-back` says, once, at the Driver's end.
        Direct mode run from a terminal or VS Code: `SendMessage` to `main`, and the `Steering:` line names it.
        This path was never tried for real here.
    $ chantier --project demo order accept CR-101 --note the user read the findings  → exit 0
      [chief-of-staff→foreman] order O-1: accept CR-101 the user read the findings
      done CR-101: accepted with no PR (the user read the findings), moved to 3-done
      verdict: VERIFIED at 890354f
      cleanup: CR-101 worktree C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\wt\batch-01-CR-101 and branch chantier/batch-01/cr-101-surface-probe removed
      paused batch-01: every CR is merged, done or cancelled; cost to date below
      report: C:\Users\gaeta\AppData\Local\Temp\cs-surface-board-r8iq3vb3\no-pr-surface\surface\projects\demo\changes\4-batch\STATUS.md
      Spent: unknown (no steering transcript recorded)
      next: the retro is offered to the user, drafted only on their yes; then offer the close (`chantier close`, then `close --yes` on the user's yes)
- [x] in a surface, `order accept` moves the CR to the project's `3-done` with its `delivery.md`
    $ chantier --project demo close --unpriced --yes  → exit 0
      closed batch-01: its files are deleted, 1 CRs archived
      1 CRs move from 3-done to 5-archives: CR-101
      retro: no retro
      record: projects/demo/changes/5-archives/batches/batch-01.json closed
      the trashed CRs and the merged and done CRs' leftovers, to remove on the same word where they still exist (`git -C C:/Users/gaeta/AppData/Local/Temp/cs-surface-board-r8iq3vb3/no-pr-surface/code worktree remove --force`, `git branch -D`; for a folder git no longer knows, `git worktree prune` once it is deleted): none
      kept, moved out with their work: none
      final cost, up to now (nothing runs):
      Spent: unknown: no steering transcript recorded
      Chief of Staff, steering the batch (outside the budget): unknown (the Chief of Staff transcript is not found)
      Chief of Staff, grill and specifications with the user (outside the budget): unknown (the Chief of Staff transcript is not found)
      Chief of Staff, whole session: unknown (the Chief of Staff transcript is not found)
      Closed with its final cost unknown, on the user's word: no steering transcript recorded
- [x] in a surface, `close` archives the done CR in the project's `5-archives`, its `delivery.md` and findings kept, no archive in a PR
- [x] chantier wrote nothing outside the planning folder (`git status` shows only .agents/changes/)

## Timing

| case or section | seconds | commands |
| --- | ---: | ---: |
| build | 2.5 | 8 |
| remote_board | 379.7 | 99 |
| forge_hub | 726.5 | 114 |
| restart_board | 16.2 | 24 |
| seatless_griller | 26.1 | 40 |
| one_board | 70.1 | 31 |
| board_and_web | 45.9 | 43 |
| several_boards | 47.1 | 61 |
| remote_cli | 56.6 | 42 |
| outside_poller | 16.7 | 30 |
| typed_waits | 24.0 | 33 |
| surface_server | 92.9 | 46 |
| external_surface | 126.8 | 145 |
| surface_writer | 23.9 | 83 |
| cr_summary | 31.0 | 65 |
| no_pr_surface | 16.0 | 37 |
| total of the rows | 1702.0 | 901 |
| whole unit | 1704.3 | 903 |
