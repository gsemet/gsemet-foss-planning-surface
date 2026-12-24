# Answers

## Q1 What moves to the other environment? (2026-12-15)
The whole Driver: its session, worktree, tests and gate run on one environment. Not only the heavy commands.

## Q2 Who chooses the environment? (2026-12-15)
The allocation is dynamic: the Foreman allocates an environment to each Driver according to the loads and the needs.

## Q3 How does a remote Driver reach the planning folder? (2026-12-15)
The user thought a copy of the planning folder on the other machine would be "a big brake" and asked what the Driver needs to write and whether the board could carry it. Finding: a Driver writes the CR's state through chantier commands (round, note, phase, ship, verdict, handback, lease, msg), which a logged-in client already runs on the board's server (`cli.run`); the rest is its `work/` folder files. So: no planning folder copy on the other machine; state commands go through the board.

## Q4 Where does the remote Driver's `work/` folder live? (2026-12-15)
On the other environment, local to the Driver (recommended option taken). Only what the commands carry (summary, PR link) reaches the board. The Driver's own workers (Verifier, Inspector) run there too. The Foreman does not read those files remotely.

## Q5 `push` and `gate` of a remote Driver (2026-12-15)
The user chose: allow them through the profile (not local runs on the other machine). Today a profile refuses both, because they must run where the worktree is. The spec must say how the command reaches the Driver's machine and keeps the rule that `push` is the one way to publish a branch, by the lease holder, and that no `cli.run` runs in a worktree that is not on the server. To be settled in the spec, with the user.

## Q6 Cost of a remote Driver (2026-12-15)
Count the environments too: `cost`, `close` and `status` read, read-only, the T3 Code store of each linked environment, so the batch's cost stays complete.

## Q7 How the Foreman chooses an environment, and priority (2026-12-15)
Not answered: the user asked to put the CR in P2 for now and leave it open (not grilled enough). Candidate criteria offered and not chosen: the load read from each environment, a per-environment cap of Drivers, a CR's needs (system, tools), an allow-list of environments in `chantier.yaml`. Also open: the effect of an environment going offline, the link to the per-surface cap CR (P1), and the models, logins and tools each environment needs.

## Q8 Files move over the network, not through git (2026-12-16)
The user noticed that, with Q3 and Q4, the planning state travels over the network (the Board's `cli.run`) and not through git. Confirmed, with limits: the code still goes through git (the Driver's worktree on the other machine is a clone of the code repository, and `chantier push` publishes its branch to the forge); the planning state goes through the Board; `work/` files do not travel at all. Consequences for the spec: the Board must be reachable from the other machine (`board.host: network`, plain HTTP, the private key in clear on the network); anything that reads a remote Driver's `work/` files (Foreman, Chief of Staff, the web board) cannot; the CLI's names are now Board, Chantier Web, forge reader and planning sync (the older words server, hub and writer are retired in AGENTS.md).

## Q9 Network exposure of the Board for a remote Driver (2026-12-16)
Not sure. Left open: whether a trusted local network with the private key in clear is acceptable, or the channel must be protected (VPN, tunnel, allow-list). To settle before any specification.

## Q10 Everything through the Board (2026-12-16)
The user rejected carrying planning files over the network as a side channel. Their reasoning: the planning surface being open to several people suits the Grillers, who scan other CRs, but a Driver in the middle of an implementation does not need to update it; everything could go through the Board. Finding: writes already go through chantier commands run by `cli.run`; what is missing is reads: the brief (a file in the Board machine's git folder, named by the short prompt), the CR's specification and files, and the role cards (the plugin must be installed on the other machine). So the Board would have to serve those reads whole to a remote Driver, with no planning-folder copy there.

## Q11 Restart from the goal: can the files move by MCP? (2026-12-19)
The user restarted the question. Goal: distribute the implementation load over n machines. Before anything else: can the files be exchanged through MCP? Findings, none tried: (a) T3 Code's own tools send files between threads, across linked environments (`t3_attachment_prepare_upload`, `t3_thread_send_attachments`: up to 8 files a message, 50 MB each at most, sent by an agent, with no git and no Board); (b) `t3_mcp_server_update` adds an MCP server to an environment's agents, so the Board could expose its reads and commands as an MCP server on the other machine; chantier ships no MCP server today. To decide with the user.

## Q12 Roles of MCP and of T3 Code's tools; consistency; moving a Driver (2026-12-19)
The user's reading: MCP carries control (commands and reads of the Board), T3 Code's tools carry data exchange. Consistency: one Driver per CR at a time, who may be moved to another machine when a CR needs special hardware. Finding, from AGENTS.md and the Driver card, not from the lease code: the lease is the one-Driver rule (a Driver's short lease on its unit, renewed by its commands, `take --reclaim`); the code's single truth is the CR's branch on the forge, written only by the lease holder through `chantier push`; the state's single truth is the Board's record, whose commands carry the lease number; the weak points of a move are the unpushed or dirty worktree and the local `work/` files.

## Q13 What a move carries (2026-12-19)
The user's answer: the surface's git carries the prototypes and the status (a sparse checkout, limited to the CR's folder, is possible), and the code travels on a branch of the target project. This brings the surface's git back for the CR's own folder, which refines Q3 and Q4 (no planning-folder copy, `work/` local to the Driver). To settle: whether the sparse checkout is only for a move or for every remote Driver, and who writes and pushes in the surface, since the Board's planning sync is the one writer of the surface's published paths.

## Q14 A remote Driver as an isolated Griller (2026-12-19)
The user's remark: on another machine, with its own copy of the surface, a Driver is in the same case as an isolated Griller with no Chief of Staff. Finding (`help griller-offline`): an isolated Griller works on its own clone, its Board is seatless, its planning sync publishes through the user's git within about 5 minutes, conflicts follow `help planning-sync`; but isolation writes only the inbox and the backlog and refuses every other write. A Driver writes the batch's record (round, handback, lease, msg), which stays the real Board's. So the model fits the CR's own folder and its latency, not the batch's state.

## Q15 Harness-neutral channel: git, shared with the isolated Griller's sync (2026-12-19)
The user's decision: the aim above all is to be abstract from the harness. T3 Code is the host today, other equivalent systems will have different tools. So the surface's data goes through git, sharing the sync the isolated Griller uses, and chantier will try it. This replaces the MCP and T3-attachment channels of Q10, Q11 and Q12 for the surface's data, and Q3 and Q10 (everything through the Board) no longer stand as the channel. Not answered, to be proved by the trial: how the batch's state and the lease (immediate in the Board's record) behave with a git delay of minutes, and which of a remote Driver's writes a seatless Board may accept (an isolated Griller is refused everything but the inbox and the backlog).

## Q16 Nature of the CR (2026-12-19)
Asked whether it is a study or the code change. The user's answer: for now the study is done here, in this grill session (read-only), not by a Study Driver. No CR type is fixed yet.

## Q17 Study here: what the surface store refuses (2026-12-19)
Read-only finding (`store/surface.py`, `help planning-sync`): the refusal of a write of a published path depends on a live planning sync on that machine, not on the role. With none, it is refused, but for an inbox or backlog write asked with `--unpublished`. With a planning sync running on the clone (a seatless Board), writes of the CR's folder are accepted and pushed within 5 minutes. So a remote Driver on a clone with its own seatless Board could write its CR's files and publish them by git. Open risk: the batch's record and the lease would have two writers (the real Board and the clone), with a git delay; not tried.

## Q18 The real use case: an iOS app, Drivers only on the Mac (2026-12-19)
The user will put the Griller in contact with the session of another project (an iOS app, a SwiftUI app generated with XcodeGen) as a trial case. Implementation, tests and builds can only run on a Mac; the planning surface stays on the user's Windows machine, with no reason to move. So the Drivers of that project must run only on the Mac, and only while the Mac is on. Consequence for the CR: the allocation is first by capability (a project or CR that needs macOS), not by load; the Mac being off or unreachable is the normal case, not an exception; the trial runs three-way: the user, that project's session and this Griller, which gets from that session the facts to integrate it properly. Read from the attached thread (read-only); the Griller wrote nothing there.

## Q19 Trial manual sent to the "App" session (2026-12-19)
The "App" session (Chief of Staff of the iOS project) asked for a concrete manual to run a Driver on the Mac by hand, as if the feature existed. The Griller sent one, untried: the Mac needs a full clone of the project and of the surface, the same chantier version, `uv`, `gh`, the host CLI and the build tools, and a seatless Board on the surface clone; the Foreman starts the Driver with `delegate_task` and a target environment; the brief file is written on the machine that ran `brief`, so the Driver's brief must be run on the Mac or pasted; published (so synced by git, up to 5 minutes each way): `batch.json`, `events.jsonl`, the CR folders; local only: `STATUS.*`, lock files, lease holds, `seat.json`; one writer at a time per CR during the trial; the PR is seen at once through the forge, the hand-back after the sync; `cost` cannot see the Mac's Driver. The session reports the times, refusals, conflicts and hand-made steps; the Griller records them here.

## Q20 First findings of the trial, from the "App" session (2026-12-19)
Facts reported by the iOS project's Chief of Staff, in the order met (not verified by the Griller):
1. A new project with no AGENTS.md, CLAUDE.md or copilot instructions fails preflight P8: the batch does not start until the project says how it builds and tests.
2. The Board listened on the local network (plain HTTP, private link with its key), by that session's choice.
3. `foreman set` recorded the scratchpad's id instead of the thread's id; the second `set` is refused, so `foreman get` shows the wrong id. The Foreman's launch prompt does not say which id to pass. (A bug of the Foreman's record, not of multi-environment: to hand to the Chief of Staff.)
4. `delegate_task` to the Mac was refused: "No project there has this repository (github.com/…/printfamilyphoto). Pass target.projectId; t3_project_list with this environmentId lists them. To bring the repository there, use t3_project_clone and then t3_project_create with this environmentId." The project had to be cloned and created on the Mac by hand, and the created project had `repositoryIdentity: null` where its neighbours show the git remote. So the repository must exist as a T3 Code project on the target environment before any Driver, and someone creates it.
5. The Mac's existing state was not usable as a Driver environment: chantier plugin 0.15.0 against 0.19.0 on Windows; the chantier checkout on a docs branch at 0.15.1; its surface clone 1038 commits behind, a dirty tree (about 35 files modified or deleted, about 60 untracked) and no project folder for the new project. Fresh clones under a workspaces folder were chosen with the user's yes.
6. `xcrun simctl list devices available` returned nothing in over 2 minutes (the process stayed stuck); xcodegen and swiftlint were absent.
7. The title rule gives the machine's code first (`Battle`, `Mac`), which assumes the Foreman and the Chief of Staff share a machine; for a remote Driver the machine is the Mac.
8. `cost` cannot see the Mac Driver (T3 Code's local store); the batch had no named long gate (no `chantier.yaml`), one to add (`just gate`), to run on the Mac.

## Q21 Trial blocker 5: the batch's state does not travel by git (2026-12-19)
Correction of the Griller's own error: the manual sent to the "App" session (Q19) said `batch.json` and `events.jsonl` are published by git. They are not: `IGNORED` in `core/files.py` (the comment says "the files that stay on the steering machine, never published") excludes `/4-batch/batch.json`, `/4-batch/events.jsonl`, `/4-batch/brief.md`, `STATUS.*`, `seat.json`, the lock and lease-hold files, the journals and `work/` scratch. The Griller had read only the first part of that list. Reported by the "App" session on a fresh Mac clone at the same commit as Windows (not verified by the Griller): `status` answers "no running batch: run `chantier open` first"; `seat` shows no seat and no planning sync; what travels by git is the CR's folder and `5-archives/batches/batch-01.json`, a 316-byte snapshot with `"crs": []`. So a remote clone sees the CR but not the batch, the events, the lease or the Driver's brief.
Consequences: a Driver on the Mac with a seatless Board on its clone cannot run `round`, `handback` or renew a lease (no batch there), and `brief cr-driver` on the Mac cannot produce the right brief. Q15's channel (git for the surface's data) is not enough alone; a channel for the batch's state is missing: the Windows Board reached by the network (`cli.run`, a profile), an MCP, or publishing those files (which changes the one-writer model). This brings back Q3 and Q10 for the state, which the user had weighed against the clear key on the network (Q9, unsure).
Also reported: on the Mac `uvx` fails by default (the machine's uv configuration points at a private package index that does not resolve); it works with `--config-file` on the surface's `uv.toml`; the user asked for an explicit `uv.toml` in the project (done in that project). No iOS runtime on the Mac yet; xcodegen and swiftlint installed; `just generate` and `just lint` pass there.

## Q22 Trial, second report: the profile carries the state, but not the worktree commands (2026-12-19)
With the user's yes (a profile on the Mac, plain HTTP and the key in clear on the local network, the iOS runtime download, the long gate), the "App" session reports (not verified by the Griller): `chantier login` from the Mac to the Windows Board worked; `status`, `next` and `playbook` return the Board's batch, so the channel of state works for reads, with no git. `help remote-login` says every command of the project then runs on the Board, per project, not per command (it does not name `gate` and `push` as refused; AGENTS.md does). `brief cr-driver` through the profile returns a short prompt naming a Windows file path, not the text; the Board's answers carry Windows paths throughout; `status` also prints the read-only link of the Board (a second key) into the Mac's session.
Griller's reading of the code (`commands/crs.py`): the CLI never creates a CR's worktree ("its Driver creates it", `git worktree add -b <branch> <worktree> <base>`), and `cr_worktree` refuses with "no worktree at <recorded path>" when the recorded path is not a folder on the machine that runs the command. The recorded path is the Windows one. `cr_worktree` is called by `brief`, the carry and verdict commands, delivery (`ship`), the Driver checks, `gate` and `push`. Through a profile these run on Windows, where the worktree is not. So the state commands that need the worktree cannot be served by the Windows Board for a Driver whose worktree is on the Mac. This is the central finding of the study so far.

## Q23 Trial, first failed Driver start: the brief is a file on the Board's disk (2026-12-19)
Reported by the "App" session (not verified by the Griller): the Foreman ran `take CR-101`, `brief cr-driver CR-101 --lease 1` and `delegate_task` to the Mac (environment and project, async, shared) with the brief's short prompt plus an environment note. The Driver's task ended "completed" having done nothing: the prompt's first line says "Read <Board path>/briefs/…/CR-101-cr-driver.md whole, first", a file git does not carry; the Driver found nothing on the Mac, ran only a help command, created no worktree and ran no `brief` (it would have written a file on the Board). No chantier command was refused at this stage. Also noticed: `take` printed the lease's end in UTC next to a local-time take, which misleads.
For the study: every role's brief is a file on the Board's machine (the Driver's: 83 lines, 9.2 KB, with no key or personal data) and the prompt holds one line "Read <path>"; the cards the brief cites are Windows paths too. For a remote Driver the brief's text must travel in the prompt or by a tool, and the card paths must be mapped to the plugin checkout on the Mac. The Coder's, Inspector's and Verifier's briefs the Driver starts on the Mac will have the same fault.
Decision taken by the Chief of Staff of that project for the trial: relaunch the Driver with the whole brief pasted in the prompt under a heading, plus a note mapping the card paths to the Mac's plugin checkout (same version), and no `brief` run from the Mac.

## Q24 Trial, second Driver stop: a rule conflict (2026-12-19)
Reported by the "App" session (not verified by the Griller): Driver #2, started with the brief pasted in the prompt, ran `next CR-101` (answer: `round CR-101 --lease 1` before the round's Coder), read `help cr-path` and `rules`, created its worktree on the Mac (clean, no commit, with the same branch name the Board recorded; `take` did not touch it), and read the specification with `git show` on the surface clone. It stopped because `cr-path` demands that each worker start with the output of `brief <role> CR-101` passed as is, while the trial's environment note forbade `brief` (which writes a file on the Board and, through the profile, gives only a Windows path). No round was spent (0 of 3). A refusal of chantier, none; a conflict between two rules.
Decision of that project's Chief of Staff: the Foreman generates each brief on Windows and sends it inline, one role at a time; the Driver calls `round`, stops and asks for the brief, the Foreman produces and returns it. It costs a loop of messages, which is the measured cost. First try: wake the same Driver with a message to its thread on the Mac (a completed thread on another environment); else Driver #3.
New: the Mac's chantier plugin is 0.15.0 (user and project), not 0.19.0: if the Driver starts workers with the plugin's agents, they are 0.15.0 agents with 0.19.0 briefs. Preflight's P4 checks only the Board machine's agents. The plugin is not touched without the user's yes.
Worktree on the Mac works; the Driver's chain of briefs is the live obstacle.

## Q25 Trial, first round and the investigator (2026-12-19)
Reported by the "App" session (not verified by the Griller):
1. Waking a Driver: a message from the Foreman (Windows) to the finished Driver thread on the Mac was accepted (`delivery: steered`, run resumed). The reverse is missing: when the Driver ended its run (about 19:00 after `round`), nothing woke the Foreman; no completion notice came, its watcher had expired and its `next` and inbox were empty; it found out at 19:23 by reading the Driver's thread, about 23 minutes lost. Remedy tried: the Foreman reads the Driver's thread every 5 minutes, and the Driver sends a thread message to the Foreman at each stop (if the tool is missing on the Mac, the exact text will be reported).
2. The investigator, started on the Mac with the pasted brief, ended "open: none", but wrote `investigation.md` in the Board's `work/investigator/` path (a Windows path); the Mac's write guard refused the fallback path on the Mac, so the Driver cannot read that file and has only the investigator's answer. The brief's `writes:` line listed the Windows worktree and the Board's CR folder.
3. `round CR-101` through the profile succeeded ("round 1 of 3", with the Driver's note): a command that changes the batch's state works from the Mac when it does not read the worktree (this corrects the Griller's expectation of a refusal in the message to that session). Its `next:` line still prints a Windows path. The Driver renewed its lease (`--hold`, expiry shown in UTC).
4. The Coder's brief (80 lines) depends on the round, so it is made on Windows after `round` and sent inline.
5. The investigator found the specification's `just gate` and `iPhone 15` out of date (renamed by the user since): a spec written before the project's changes.
Next in the trial: the Coder, then the first commit, `gate` and `push`, the commands that read the worktree.

## Q26 Trial: the Foreman is woken by a remote Driver; the write guard refuses the Mac's paths (2026-12-19)
Reported by the "App" session (not verified by the Griller):
1. A Driver on the Mac sent "[driver→foreman] CR-101: stopped, needs a decision…" to the Foreman's thread with `t3_thread_send` (environment of the Board) and the Foreman received it with no polling. In both directions a thread on the other environment can be written; the instruction only has to be in the Driver's prompt.
2. FAILURE, the write guard. The round's Coder came back blocked. Exact refusal relayed by the Driver: "refused: <Mac worktree>/Sources/PrintFamilyPhoto/PrintFamilyPhotoApp.swift is outside the folders this agent may write in (<Board's recorded worktree, a Windows path>; <Board's CR folder>); write there". Before that, writes by the shell had passed: the Mac's worktree holds uncommitted work (project file, a deleted view, some library and print files; no tests, no views, no doc, no gate, no round report). The Driver neither discarded it nor worked around the guard.
Cause, read from the host reference for Claude Code (write-guard): the guard is the plugin's hook on the Mac; it reads the `writes: <folder>; <folder>` line of the sub-agent's prompt, starts the agent in the first folder and refuses Write, Edit and shell writes outside them ("a `worktree:` line wins"). The brief's `writes:` line carries the Board's Windows paths (the worktree `take` recorded and the CR's folder). This contradicts the T3 Code host row (`write-guard`: no hook, the `writes:` line is advisory there): on the Mac the plugin (0.15.0) is active in the Claude session that runs the Driver, so the guard applies even under the t3code host. Same cause as the investigator's file written on the Board's path.
In trial: relaunch the Coder with the brief unchanged and, in the allowed note after the prompt, a `worktree: <Mac path>` line. The round report files under `work/` will still be Board paths, so refused; the Coder returns its report in its answer.

## Q27 Trial: the first refusal of a chantier command, `gate` (2026-12-19)
Reported by the iOS project's Chief of Staff (not verified by the Griller). Exact refusal, from the Mac Driver through the profile: `gate CR-101 longgate --lease 1 --batch batch-01` gave "error: gate runs on the server's machine, not through a profile: run it there, or here with --profile local". Around it: round 1 Inspector FIX-REQUIRED (one blocking test gap), round 2 Coder fixed it, round 2 Inspector APPROVE at the base head; `round`, `brief`, `status`, `next`, `playbook` worked through the profile; the Driver committed once in the Mac worktree, `phase rebase` passed, `just lint` 0 violations; `push`, `ship` and `verdict` not tried. The Driver stopped (no `--profile local`: forbidden by the trial's note). Why it blocks: `gate` runs on the Board's machine (Windows, no Xcode, no simulator) and the Board has no worktree of the Mac branch; the rules give no way to record a gate run elsewhere; the exits are `--no-gate "<rule>"` or an order waiver (the user's word).
The questions it raised: should a gate be run on the Driver's environment and report its result (pass or fail, head SHA) to the Board; and is a green CI job a valid long gate when the rules name it.
Facts read by the Griller (`help long-gate`): a hand-back `--no-gate "<reason>"` holds when the rules name a pipeline job as the long gate and that job is green at the PR's head; with no rule, the reason goes to the user as a question; a waiver is the user's word recorded by the Chief of Staff. So a CI job on a macOS runner, named in the project's rules, would be a valid long gate with no multi-environment support; the trial project's rules name none yet.
Griller's view for the specification: a remote gate that records its result (command, head SHA, pass or fail) at the Board is a need of the design, since a gate that needs the platform cannot run on the Board's machine; not decided with the user.

## Q28 Correction of the gate finding (2026-12-19)
The iOS project's Chief of Staff corrected Q27 after the user's remark (and the Griller read `commands/gate.py`: it spawns the gate's command with `shell=True` in the CR's worktree, then records the result). In chantier the Driver runs the long gate in its worktree; the defect is narrower: `gate <cr> <name>` both runs the command and records the pass on the Board, and through a profile the command is sent to the Board and refused ("gate runs on the server's machine, not through a profile: run it there, or here with --profile local"). Both exits fail the case: on the Board the command has no Xcode and no worktree; with `--profile local` it runs on the Mac but records nothing on the Board. The need: run the gate where the Driver is, send the result (command, head SHA, pass or fail) to the Board.
Evidence: plain `just longgate` in the Mac worktree at the Driver's commit: exit 0, 27 tests, 0 failures, 24 s, not recorded. `help local-gate` reads as if the Foreman could ask the Driver for a local run; not tested. The Driver stays stopped: no push, ship or verdict until the user answers.

## Q29 Study by reading the code: which commands work through a profile (2026-12-19)
Asked by the iOS project's Chief of Staff, on the user's remark, to split the work: the Griller reads the code, the trial runs only what stays uncertain. Read by the Griller (no command run; `clients/remote.py`, `core/remote_wire.py`, `commands/delivery.py`, `commands/driver_checks.py`, `commands/brief*.py`, `commands/crs.py`):
- Through a profile, every command runs on the Board's machine, but `gate` and `push` (`NEVER_REMOTE`), refused by the client with "gate runs on the server's machine, not through a profile…" and "push runs on the machine that holds the worktree, not through a profile: run it there, or …".
- `take` and `round`: no worktree read; `round` seen working. `take` records the branch name and a worktree path of the Board's machine.
- `verdict`, `ship` and `handback ready` call `cr_worktree` (the recorded path must be a folder on the machine that runs the command) and read the worktree's head, its cleanliness and its push state with git; through a profile they refuse "no worktree at <Board path>". `verdict VERIFIED` also needs `work/verify.md` with a "Head: <sha>" line in the Board's CR folder; `ship` also reads the PR on the forge from the Board and `work/pr-body.md` on the Board.
- `brief` for the Inspector and the Verifier catches the missing worktree and leaves out the diff-under-review block and the comparison with the last findings (so, on the Board's machine, they are shorter, not refused); the other roles' briefs do not read it. Every brief is a file on the Board's machine.
- `cost` reads the T3 Code store of the machine that runs it: the Mac's thread is invisible.
- Not read: `handback blocked`, `evidence`, `phase`, `lease`, `note`, `msg` (`phase rebase` was seen working).
`help local-gate` ("this CR runs <command> locally") is a note the steering session records before a merge for an extra run on its own machine; it does not record a gate pass. `ship` and `handback` read the pass in the batch's events, so it cannot stand in for a recorded gate run on another machine. `--no-gate "<reason>"` with a rule that names a pipeline job as the long gate, green at the PR's head, is the intended route when a CI job exists; with no rule the reason goes to the user as a question.
Griller's view: the recorded worktree path is the root of several failures (the write guard, the worktree checks of `verdict`, `ship` and `handback`, the investigator's files). Each worktree-bound command splits into what the Driver's machine observes (head, clean, pushed, gate result, verify note) and what the Board records; a design that lets the Driver's machine attest the first and the Board keep the second would serve the gate, the verdict, the ship and the hand-back with one pattern. A path per environment in the record is part of it, not the whole.

## Q30 Trial: the second refusal, `push`, and what its text means (2026-12-19)
Exact refusal, from the Mac Driver through the profile, with the user's yes for the push (reported, 19:39 CET, exit 1): "error: push runs on the machine that holds the worktree, not through a profile: run it there, or here with --profile local". Nothing pushed; the branch stays local at the Driver's commit.
Read by the Griller (`clients/remote.py`, `commands/push.py`):
- The refusal is made by the client, before anything is sent: `forward()` raises it for `push` (and its twin for `gate`) whenever a profile applies. It checks no path, no disk and no recorded worktree. "The machine that holds the worktree" is the text's intent (the Mac), not a check of anything.
- `push` itself does three things in order: it reads and checks the recorded CR and the lease in the batch's record; it checks the recorded worktree path is a folder on the machine that runs it (`cr_worktree`); it writes the claim and the `pr` phase into the record, runs the `git push --force-with-lease`, then writes a `push` event. So it is a record, a git push and a record; the middle step alone belongs to the Driver's machine.
- With `--profile local` on the Mac it runs on the Mac's own state, where the batch's record is not published by git (`/4-batch/batch.json` and `events.jsonl` are ignored); the surface clone only holds an archive snapshot of the batch with no CR. The CR lookup is the first thing `push` does, so it is expected to refuse before any git or any record write ("no running batch" or "unknown CR"), and nothing can be pushed; trying it once is therefore low risk and gives the exact text. Not tried.
- Difference of class: `gate` and `push` are refused by the client, so nothing on the Mac's side can make them work through a profile. `verdict`, `ship` and `handback ready` are sent and refused by the Board for lack of the worktree at its recorded path; a folder at that path on the Board would let them run (the mirror idea, a workaround), but they would then judge the mirror, not the Mac's worktree.

## Q31 Trial: both routes for `push` and `gate` are closed (2026-12-19)
`push --profile local` on the Mac, once, with the user's word (reported, 21:03 CET, exit 2): "error: unknown batch batch-01". Matches the prediction of Q30: the local clone holds no batch or CR state. Nothing pushed; the branch stays local at the Driver's commit. So, for a Driver whose worktree is on another machine: the profile route is refused by the client (`gate`, `push`), the local route finds no batch. Also seen: the Driver's lease lapsed again while it waited for a decision (the Board shows "not confirmed"): a Driver stopped to wait for the user looks like a dead one (`lease hold` keeps a lease live for 45 minutes by default, 90 at most).
Left to the user by the trial's Chief of Staff: a raw `git push` from the Mac then a PR (outside the project's rule that `chantier push` is the one way a Driver publishes), a mirror worktree on the Board machine (a workaround that judges the mirror), or ending the trial here. The Griller's view: no further test is needed to specify the design; the trial has shown, in order, the brief as a Board file, the write guard on Board paths, the worktree-bound commands, `gate` and `push` refused, and the lapsed lease.

## Q32 Trial note: a remote Driver can be unreachable while the Board is fine (2026-12-19)
Reported, no action needed: the user chose to continue the trial to the end (manual `git push` of the CR branch, PR, CI). The remote Driver then could not run: two sends failed on the Mac within 2 seconds with "Failed to authenticate. API Error: 403 ECONNRESET: The socket connection was closed unexpectedly" and "Failed to authenticate. API Error: 403 Internet Security by Zscaler" (the Mac's corporate proxy blocks the model API). Not a chantier fault. A condition for the design: a remote Driver can be unreachable while the Board and the Foreman work, and the CR then holds a lapsed lease and a local-only branch (still at the Driver's commit). This is the offline case of Q18 in another form: the environment is up, but its Driver cannot reach its model.

## Q33 Trial data (2026-12-19)
Reported, no action needed (not verified by the Griller):
1. The user chose to continue; the Mac's network was fixed (the proxy cut), the Driver pushed the CR branch with a plain `git push` and opened a draft PR (CI green at the Driver's commit). The push and the PR are not recorded on the Board.
2. The Foreman made a second hand-copy slip while pasting a long brief inline (round 3 Inspector: a wrong PR link in one notes line; self-corrected within a minute), the same class as round 1. A brief copied by hand through the Foreman is a weak point; a file the Driver can fetch, or a command the Driver runs itself against the Board that returns the brief's text, would avoid it.
3. The user widened the scope mid-batch (share extension, CI screenshots and videos): the project's Chief of Staff amended the specification and the Driver ran round 3, the last (maximum 3), so a mid-batch amendment competes with the round limit. Not specific to multi-environment.

## Q34 End of the trial: the project's report (2026-12-20)
The iOS project's Chief of Staff reports (not verified by the Griller); CR-101 is closed on the Board: the user merged its PR by hand and `order merged CR-101` was accepted. Facts, in order of weight:
1. Blocked by design on a remote Driver: `gate` and `push` refused client-side through a profile; `push --profile local` said "unknown batch"; `take` recorded a Windows worktree path, so `verdict`, `ship` and `handback ready` could not succeed from the Board. Result: no recorded long gate, no Verifier, no PR linked on the Board for the whole CR; the PR was opened and pushed by hand, with the user's word. Need: a worktree path per environment, and a way to record a gate run on the Driver's machine.
2. The long gate was run by hand on the Mac (27 tests at round 2, 68 at round 7 per the Driver): evidence only, never recorded.
3. Hand-copy slips by the Foreman and the Driver in briefs (rounds 1, 3, 4 and 6: a wrong PR link, a mistyped line, a facts block shortened by the Driver though pasted whole). Needed: full, tool-generated briefs pasted unretyped; a Driver must not edit them.
4. Five mid-batch amendments competed with the round limit (4 to 7); each raise needed the user's word. A specification amendment must be written only while the Driver is stopped; the Mac also held its own copy of the specification, which the Driver could not compare to the Board's.
5. Lease expiry while a Driver waits for the user; the Mac's and the Board's clocks differ (a lease read as live or dead depending on the clock). A Driver ended a turn without reporting its Coder's result and had to be nudged.
6. A floor 10 incident: a Coder ran `pkill -f` and killed its own stuck shells by PID (nothing of the user's touched).
7. Mac passes, runner fails: three rounds lost to timing assumptions valid on the Mac only (fixed sleeps, a dialog).
8. Mac network: the corporate proxy blocked the Mac's model API calls until the user turned it off.
9. Positive: switching the idle Driver's model (to another provider, through `t3_thread_configure`) worked, the Driver started its roles and finished round 7; a read-only advisor caught what the Driver's own media check missed. A Windows Board with a Mac Driver worked once the brief text was inline.
10. After round 7 the user worked in a separate debug session, merged two PRs and published a release outside chantier: the Board's state stayed at the Coder's round 7 until the merge was recorded with `order merged`. A user who takes over by hand needs a one-command way to tell the Board ("I took over; record merged").

## Q35 How to cut the work into CRs (2026-12-21)
Options offered: three CRs (A the Driver observes and the Board records; B a tool-made brief and the write guard; C allocation by capability, offline, lease and clocks), one CR as a study then code, or A only. The user chose: one CR, a study and then code. Read as: this CR becomes the study, whose report is the trial's findings (Q1 to Q34); a single code CR follows it. Open: what the study delivers (a report in the CR's folder only, or a report with a PR, and its paths), and whether the code CR is filed now or after the report.

## Q36 No study: the CR itself adds what is needed (2026-12-21)
The user did not understand the question about what a study delivers, and asked: can the CR that adds what is needed not be made directly? Yes: the trial (Q1 to Q34) is the study, already done. This CR becomes the code CR, no study and no Study Driver. Q35's "study then code" is withdrawn. To do: restate the scope in full and have the user confirm it.

## Q37 Scope of the code CR (2026-12-21)
Confirmed by the user as proposed:
1. A Driver can run on a linked environment (for example the Mac), chosen by the Foreman among the reachable ones that fit; the project or the CR may require a system (for example macOS).
2. The Driver's machine observes (head, clean, pushed, the gate's result) and the Board records: `gate`, `push`, `verdict`, `ship` and `handback` work with a worktree on another machine, with a worktree path per environment.
3. The brief is produced whole by a tool and the Driver fetches it itself, with no hand copy; the write guard knows the Driver's folders.
4. An unreachable remote Driver, a lease that lapsed while it waits, and clocks that differ are seen and said clearly.
Out of this CR: spec amendments against the round limit, taking over by hand ("I took over"), the floor 10 incident, the per-surface cap on workers (its own P1).

## Q38 Allocation criteria (2026-12-22)
The user: for now, no automatic choice by load. A Driver goes to another environment only on the user's request, or when the capability the CR needs (e.g. macOS) is not available on the local machine. Load-based choice, per-environment caps and allow-lists are left for later.

## Q39 Destination (2026-12-22)
The user: stays in P2, grill open. Not made ready for a batch yet.

## Q40 Design reopened at the concept level (2026-12-24)
The user reopens the design: no quick conclusions or ready solutions; challenge, explain and model with real-life scenarios, at the concept level, without over-precise questions. Their starting idea, not settled ("not clear for me"): the Configuration page would say which environments the Foreman has access to and the conditions under which it uses them. Q37 and Q38 stay as material, open to change.

## Q41 Slots and tags per environment (2026-12-24)
The user: yes to slots per environment. Yes to capabilities, but they cannot be defined in advance: a configurable system of user tags that the CLI uses, much like GitLab runner tags. This reopens Q38 (no choice by load): slots per environment imply spreading Drivers. How both combine is still to settle.

## Q42 Who defines the tags (2026-12-24)
The user: the user defines the tags and puts them on the machines ("this one has a GPU, this one is a Mac"), as with GitLab runners. chantier ships no list and guesses none. Still open: how a piece of work comes to require a tag.

## Q43 Tags inform, the Foreman decides (2026-12-24)
The user corrects the Griller's model (strict matching by the CLI, tags required by a project or a CR, a setting for untagged work): not that. Tags are only the user's own words describing each environment (e.g. "Battle Station": windows; another: mac, gpu), never hardcoded. The Foreman always decides. When a task is to start, the Foreman, or the Griller before it, judges what the task needs ("this application needs a GPU") and uses the tags to say which environment fits best. No automatic matching rule. This replaces Q38's criteria.

## Q44 Slots are a hard limit (2026-12-24)
The user: yes, slots protect an environment and allot a number of places; they are a limit we set ourselves. The Foreman does not go over them. Tags advise, slots limit.

## Q45 Grilled enough, destination (2026-12-24)
The user: finalize the grill and send it to the Chief of Staff, to be planned in the current batch. This replaces Q39.

Proposed by the Griller, not answered by the user (the specification must not state them as the user's decisions): a free sentence per environment beside its tags; one line from the Foreman saying why it chose an environment; how an environment's slots combine with `surface.slots`.

Destination: running batch batch-37.

## Q46 Four last questions (2026-12-24)
Answered by the user; the three points Q45 listed as only proposed are now decided:
1. Limits: both count. The Foreman respects each environment's slots and the limit on Drivers across the surface (example: 2 + 2 + 1 slots with a limit of 4 gives at most 4 Drivers).
2. The only environment that fits is off or full: the CR waits, the Foreman tells the user why, and goes on with the other CRs. It does not try an environment that does not fit.
3. Beside its tags, an environment has an optional free sentence that the Foreman reads (example: "my laptop, often closed in the evening, no CUDA").
4. The Foreman gives its reason in one line only when a Driver goes elsewhere than the user's main machine ("CR-612 -> Mac, needs the GPU"); nothing for the ordinary case.

Destination: running batch batch-37.

## Q47 The Configuration page is being redesigned in another CR (2026-12-24)
The user: this CR depends on the redesign of the Configuration page (`config-page-roles-as-flows-one-focused-c`, grilled in another session). The two Grillers agree on which depends on the other (for example this one after the redesign), then send both to the Chief of Staff, all of it for the running batch.
Proposed by this Griller to the other, no answer yet: the redesign first; the page part of this CR as a small CR of its own after it; the rest does not touch the page and does not wait.

## Q47, continued: agreed with the Griller of the page's redesign (2026-12-24)
The redesign goes first and owns the page's layout, navigation and components. The page part of this work is a small CR after it: tab "Settings", section "Environments", after "All projects". The rest does not wait for the redesign.

## Q48 Network (2026-12-24, closes Q9)
The user accepts the connection to the Board as it is, on a trusted network. Elsewhere the user sets up a VPN or a tunnel. The documentation says so clearly.

## Q49 Files through the Board (2026-12-24, replaces Q15)
The user confirms: the CR's files and the batch's state go through the Board; only the code goes through git.

## Q50 Cut (2026-12-24, replaces Q36's single CR)
Four CRs, one after the other: (A) a Driver works from another machine, this folder; (B) environments, tags, slots and the Foreman's choice, `describe-environments-foreman-chooses`; (C) the cost of a Driver elsewhere, `cost-of-a-driver-elsewhere`; (D) the section in the Configuration page, after the redesign, `environments-in-the-configuration-page`.

## Q51 The real run (2026-12-24)
On mediacenter. Preparing chantier and the project there needs the user's yes at that time.

Defaults told to the user, not asked: only CR Drivers go elsewhere for now (release, study, pruning and QA later); `evidence/` and `delivery.md` come back to the main machine, since they are published with the CR.

Spec critic: yes (it changes roles' contracts, the CLI's refusals and a host's behaviour). One run, on the whole specification before the cut.

Destination: running batch batch-37 (the four CRs).

## Q52 After the spec critic: 17 points, 3 asked, 14 settled by the Griller (2026-12-24)
Answered by the user:
1. Stack batches (critic 2): a Driver may go elsewhere in a stack when the main machine can build and test the project, since the stack is reassembled and tested there. Work the main machine cannot build runs in a parallel or series batch; the Foreman says so at the start. The Foreman judges this; the CLI compares nothing.
2. Part A is cut in two (critic 17): first the whole path that works, with the real run (A1 to A4, this folder); then what holds when things go wrong (the long-gate queue per machine, --resend, A5, the cleanup), `a-driver-elsewhere-holds-when-things-fail`. Five CRs in all.
3. Cost (critic 7): the last figures sent are enough. The CR's line says "at least" and the time of the last figures; nothing blocks.

Settled by the Griller as means, open to review at the PR:
- Critic 3: a pass at a head the Board cannot read is recorded but never carries; the gate runs again after a rebase. No order between gate and push is changed.
- Critic 5: before any environment is described, any logged-in name is taken; once some are, `take` refuses a name that is not described and names the key to add. Names compare without regard to case.
- Critic 6: the Foreman ties a described environment to the host's machine by its name, and asks the user when none or several fit.
- Critic 10: a CR that waits for a machine is not ready for the surface slot reservation.
- Critic 11: the Board sends STATUS.md with the CR's files.
- Critic 1, 4, 8, 9, 12, 13, 14, 15, 16: fixed as the critic says.

## Q53 Round limit (2026-12-24)
The user grants 5 rounds to this CR from the start. The four other CRs keep the project's limit of 3.

Destination: running batch batch-37.
