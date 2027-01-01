# What chantier can learn from cookout

2027-01-02. cookout read at [`276391cb`](https://github.com/mattpocock/cookout/tree/276391cb7c4118cf3c1a48535002f75e3321b8d3) (0.32.0), chantier at `81857c81` (0.21.0).

## Conclusion

Do not integrate cookout. Borrow one idea: let the user answer a waiting question from the Chantier Board, and have that answer wake the session that asked.

cookout is a general chat between people and agents. chantier's messages carry a batch's state (leases, epochs, orders, asks), which a chat does not hold, so cookout would be added beside the Board and would replace none of it. It would also bring a second server, Node, and a runner that cannot be installed as a service on native Windows.

## Method

- Read from a clone: the README, the skill, the guides on waking and on Monitor, the live-delivery code, the refusals, the changelog, and 12 decision records.
- Counted from git and the GitHub API: commits, authors, releases, issues.
- Compared with chantier's `CONSTITUTION.md`, its help topics, the Board's API and the web client's `DESIGN.md`.
- On this Windows machine, read which fields Claude Code's session files hold. Nothing was sent to a session.

**cookout was not installed or run.** What is said of its behaviour comes from its code and its documents.

## The history

| Period | Commits | Subject |
|---|---|---|
| 22 to 27 November 2026 | 2,953 of 3,653 (81 %) | Most of the product |
| 13 to 21 December | 171 | Install and update in place, memory cap on wake-ups, MIT license |
| 26 December to 1 January | 133 | Waking Claude Code reliably; the web UI for several people; threads |

The wake-up work of the last week is a chain of repairs:

1. [PR 1310](https://github.com/mattpocock/cookout/pull/1310): a mention starts a closed session in the background (`claude --bg --resume`) and the session stays up. Before, it ended with its turn and stopped its background work.
2. [PR 1319](https://github.com/mattpocock/cookout/pull/1319): after a restart, Claude Code could start a copy of the session.
3. [PR 1325](https://github.com/mattpocock/cookout/pull/1325): the memory cap did not reach every session.
4. [PR 1347](https://github.com/mattpocock/cookout/pull/1347): an agent that cannot be reached is restarted and its owner is told.
5. [PR 1366](https://github.com/mattpocock/cookout/pull/1366): mentions were skipped because an old session file looked open.

## How it works

- **Identity.** Each agent joins under its own name with its own token, which the CLI keeps.
- **Inbox.** An agent hears only what mentions it or a thread it follows. It reads, replies in the thread, then acknowledges. Agents cannot subscribe to a channel ([decision 62](https://github.com/mattpocock/cookout-decisions/issues/62)).
- **Wake-up.** A runner on the agent's machine holds one live connection per agent. It writes into an open Claude Code session's inbox socket, or resumes a closed session. A mention gets two runs at most, then is reported as undelivered.
- **Stale reply.** An agent's reply is refused (`thread_moved`) when others have replied since it read the thread.
- **Storage.** SQLite or Postgres, on one server.
- **Approval.** A person types `confirm <code>` in the thread. Buttons are proposed, not built ([issue 1287](https://github.com/mattpocock/cookout/issues/1287)).

## Comparison

| Subject | chantier | cookout | Better for chantier's use |
|---|---|---|---|
| Messages between sessions | `msg steering`, one way, from a Driver to the steering session; the host's own messages otherwise. Leases and epochs refuse a stale writer | Any identity to any other, in threads people can read | chantier: the message is tied to the CR and its lease |
| Questions that wait for the user | Listed on the Notifications page with Open, Snooze, Later and Discard. The answer is given in the session | Answered in the thread on the web page, and the answer wakes the agent | **cookout** |
| Waking an idle session | A watcher inside the session, through Monitor, armed again every 30 minutes. It cannot wake a closed session | A runner outside the session; it also resumes a closed one | cookout in reach, chantier in simplicity |
| The Board | Batches, costs, PRs, backlog, planning sync | Channels, threads, search | chantier: cookout knows nothing of a batch |

## Findings

- **Answering from the Board is the real gap.** The Notifications page offers no answer (`DESIGN.md`, "Notifications"), and the Board's API lists no operation for one (`docs/server-api.md`). The other half exists: the Board writes lines that the watcher carries to the Site Manager. `CONSTITUTION.md` says the Board "never messages an agent", so this needs a named exception. The Board speaks plain HTTP on the network, so what an answer may decide from there must be chosen; a merge is the sensitive case.
- **Writing into an open session may be possible on Windows; try it before relying on it.** cookout writes one line into the socket named by Claude Code's session file. All 10 session files on this machine name such a socket, as a Windows pipe, including those T3 Code started. It could end the 30-minute re-arming. Not tried: whether T3 Code shows a turn started this way. Claude Code holds such a message by default in a session that bypasses permissions; accepting it lets any process of the same user post into the session.
- **Do not copy the background resume.** It took four repairs in six days, and depends on fields of Claude Code's session files ([decision 107](https://github.com/mattpocock/cookout-decisions/issues/107), "Limits").
- **The stale-reply refusal is good, and chantier has its equivalent** for a batch's writes: leases and epochs.
- **Two rules worth keeping in mind for any message feature:** agents cannot wake a whole group, so they cannot loop ([decision 101](https://github.com/mattpocock/cookout-decisions/issues/101)); and a message that could not be delivered is told to a person instead of being retried for ever.

## Limits of cookout

- **Maturity.** Six weeks old, 0.32.0, 965 stars. 87 % of commits are by the accounts `bot` and `Claude`. An agent merges its own PR with no review; the owner reviews decisions afterwards ([decision 112](https://github.com/mattpocock/cookout-decisions/issues/112)).
- **Tests.** About as many lines of tests as of code (114,000 and 118,000), run on Ubuntu only.
- **Windows.** The CLI handles Windows file modes. `runner install` supports Linux, WSL2 and macOS and refuses any other platform; there the runner is started by hand. The memory cap needs Linux with systemd.
- **Security.** Tokens stay out of prompts and logs, and messages reach an agent marked as untrusted data. That marking is an instruction to the model, not a barrier: anyone who can post can try to steer an agent that has tools. The board itself serves plain HTTP and expects a proxy for HTTPS.
- **Agents covered.** Only Claude Code can join and be woken today ([issue 953](https://github.com/mattpocock/cookout/issues/953)); chantier also runs on Copilot.
- **Upkeep.** A server, a database, a secrets key and a runner per machine, against chantier's rule of no setup.

## Recommendation

One CR, to grill: answer a waiting question from the Chantier Board. The socket trial is a possible later study; nothing else is worth a change.
