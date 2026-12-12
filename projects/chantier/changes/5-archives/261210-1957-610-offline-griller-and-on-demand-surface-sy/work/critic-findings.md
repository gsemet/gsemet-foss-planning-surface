# Spec critic findings (2026-12-10)

1. **Inconsistency** — spec "What changes" §5 second bullet and Evidence 2 (`seat take` "keeps today's refusal") against `core/files.py:274` and `topics/watcher.md:4`.
   Evidence: `seat.json` is in `IGNORED`, so it is not a published path, and no seat code calls `check_publish`. `seat take` is not refused with no writer today, and it cannot be: "the seat comes before the watcher".
   Does not touch behaviour.
   Fix: drop `seat.json` from §5's refused list and `seat take` from Evidence 2.

2. **Claim** — "Words" (isolated Griller), §1 Start, §2 Start ("the seat names no session alive on this machine"), Evidence 4.
   Evidence: the `list-sessions` row lists only `chief-of-staff` on all three hosts, and §3 adds `griller` only to `run-watcher`. `copilot.json:79` says liveness is "not known on this host: the seat's session always looks stopped"; `claude-code.json:82` is untested with no tool recorded. The CLI queries no host, so the watcher's own "alive here" test has no stated means; a watcher lock is absent in exactly the offline-Q9 case. On two hosts the spec therefore cannot tell offline-Q9 (record nothing) from offline-Q5 (write locally).
   Touches behaviour.
   Draft question: "When the Griller cannot tell whether the seat's Chief of Staff is alive on this machine (Copilot, Claude Code untested), what does it do?"
   - A. (Recommended) Ask the user once, as the Chief of Staff's "looks stopped" line does, and follow the answer.
   - B. Treat it as live: record nothing (offline-Q9).
   - C. Treat it as absent: offer the server (offline-Q1).

3. **Inconsistency** — §2 "Take-over by a Chief of Staff" against `topics/board.md:3`, `topics/seat-handover.md:7` and `AGENTS.md` (board-restart-Q1).
   Evidence: today a second session's `serve --seat <id>` registers on the running board ("a hand-started board joins") and nothing stops. A board is replaced only by `serve --restart` "on the user's yes each time". The spec stops the Griller's server and starts another with no yes and no reason why registering is not enough. offline-Q1's "il prend le serveur" fits either reading.
   Touches behaviour.
   Draft question: "When a Chief of Staff starts while the Griller's server runs, what happens to that server?"
   - A. (Recommended) It stays; the Chief of Staff's session registers on it as on any running board, the server then follows the seat, and the Griller is told in one line.
   - B. It stops and the Chief of Staff's watcher starts a new one, under the one watcher-and-board yes.
   - C. As B, but with the user's yes each time, as for `serve --restart`.

4. **Intent / inconsistency** — §5 first and third bullets ("the store does not tell a Griller from another caller"; "`stopped` is treated as not running").
   Evidence: the relaxed rule is keyed on paths, so it also opens what nobody asked for. A Chief of Staff's `file` and `triage --priority` pass with no writer, guarded only by its card. The web board's inbox and backlog moves and edits pass with a `stopped` writer, while its own text says "rien n'est écrit d'ici là" (`clients/web/js/i18n/fr.js:293`). The board's Griller still refuses (`board/griller.py:170`).
   Touches behaviour.
   Draft question: "With no writer, or a stopped one, who may write the inbox and backlog unpublished?"
   - A. (Recommended) Only a caller that asks for it explicitly (a flag the Griller's card names); the board and every other command keep today's refusal.
   - B. Any CLI caller, but the board's own writes stay refused while its writer is stopped.
   - C. Everyone, as drafted; the board's and the Chief of Staff's texts are corrected.

5. **Inconsistency** — §2 "Life" and "What it tells" ("its own end") against `AGENTS.md` (watcher end rules) and the `watcher-session-end` host rows.
   Evidence: a watcher ends "when the project's seat is another session's", or 2 h after its last waking event with no batch. The spec never says which end rule a seatless watcher follows. The seat rule would end it at once beside any seat. The 2 h rule, plus `Monitor`'s 30-minute expiry (`claude-code.json:562`, `t3code.json:591-594`: "do not arm it again… start at the user's next message"), contradicts "keeps it alive while the session runs". An orphan after the session dies has no stated end ("exits once the seat moves" does not apply).
   Touches behaviour.
   Draft question: "When does the Griller's watcher end by itself?"
   - A. (Recommended) After 2 h with nothing to tell, and when a Chief of Staff on this machine holds the seat and it cannot link again; the Griller restarts it at the user's next message, with no new question.
   - B. Only with the session (the host's stop); never on a timer.
   - C. As the Chief of Staff's watcher (the 2 h rule only).

6. **Inconsistency** — §5 last paragraph and §6 against shipped texts the spec leaves standing.
   Evidence: these still say every surface write is refused with no writer, and §5 states "the `writer:` line texts of the other states are unchanged":
   - `writer/lines.py:143-154`: "writes to the surface are refused".
   - `commands/access.py:76-84`: "write: refused", which the Griller card sends a Griller to.
   - `topics/writer.md:3`, `topics/board.md:3`, `topics/watcher.md:6`.
   - `chief-of-staff.md:26`.
   Does not touch behaviour (given finding 4's answer).
   Fix: list these files in §5 and §6 with the narrowed wording ("but the inbox and the backlog, kept unpublished"), and add `access` to Evidence.

7. **Claim** — Evidence, host matrix.
   Evidence: the marks are reversed. `claude-code.json:567` `run-watcher` is `untested`; `t3code.json:596,608` is `proved` (the `Monitor` way), and its background-command way is `untested`. The T3 Code `end-turn-background` row says a completed thread is not woken by a background task. "Claude Code: … the take-over line wakes the session" is stated as fact.
   Does not touch behaviour.
   Fix: state each host's mark as the row holds it, and say the take-over wake is unproved on every host until the manual check runs there.

8. **Inconsistency** — §3 ("add `griller` to `run-watcher`… with the flag named in the row's way") against the rows' means and `hub/autostart.py:166-205`.
   Evidence: every `run-watcher` row runs "the command the `watch: not running` line prints, as is". `not_running_line` prints nothing to a session that does not hold the seat, and `TAKE_SEAT_FIRST` with a free seat, which a Griller must not follow. §5 adds a pointer only to `seat`'s `writer:` line.
   Does not touch behaviour.
   Fix: say in §2 and §3 which printed line gives an isolated Griller its watch command, and that `TAKE_SEAT_FIRST` is not shown as its instruction.

9. **Inconsistency** — Evidence, `just scenario` paragraph ("checks that the writer published both commits").
   Evidence: one Griller step with no server leaves uncommitted files, and the writer's first cycle commits what it finds. No "two commits" are defined anywhere in the spec.
   Does not touch behaviour.
   Fix: "checks that the remote holds the filed CR and its recorded answer after the writer's first cycle".

10. **Bundle** — whole spec.
    Evidence: two requests were merged (user's word, 2026-12-10), and they separate cleanly.
    - Part 1, local grilling: §1's no path, §5, and the texts of §6. Store and cards only; covers the request's acceptance examples 1, 2 and 4; no host dependence.
    - Part 2, the Griller's server: §2, §3, §7, the take-over and the host matrix. A new watcher kind, an `AGENTS.md` exception and three host rows, mostly unproved.
    - The cut: part 2 depends on part 1 only for the "continue locally" fallback. Findings 2, 3, 5, 7 and 8 all sit in part 2.
    Touches behaviour (delivery).
    Draft question: "Deliver this as one CR or two?"
    - A. (Recommended) Two: local grilling now in batch-35; the Griller's server as its own CR, after its open points are settled.
    - B. One CR, as merged on 2026-12-10.
