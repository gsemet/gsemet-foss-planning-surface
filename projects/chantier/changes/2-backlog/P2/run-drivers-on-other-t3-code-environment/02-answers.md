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
