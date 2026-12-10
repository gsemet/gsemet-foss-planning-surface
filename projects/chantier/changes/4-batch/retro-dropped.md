## 2026-12-09: CR-580 to CR-598

- Login outage, 5 Drivers lost: dropped, a host login expiry stopped the Foreman too (no event 00:36 to 06:44, then four retakes within 12 s); the CLI sees no agent start, no chain of failed restarts is in the events.
- Stack Driver refuses to form a stack until the bottom is ready: dropped, the stack card already says "Ship bottom up"; a stack Driver doing nothing under a working bottom is the design, the cost was three starts ended within a minute.
- No-PR CR could not end: dropped, fixed by CR-590, merged in this batch (`order merged` O-37, event 1427).
- Wrong lease in a Stack Driver brief: dropped, one mistyped lease by the Foreman against a command `take` already prints; cleared 16 s after the start (events 1216 to 1219).
- Drivers ending their turn while a worker runs: dropped, the host row `end-turn-background` already forbids it and the CLI cannot see a host turn; the heartbeat events carry no text to count the 8 occasions; nearest open items `a-coder-can-end-its-round-while-its-back` and `t3code-ci-wait`.
- Stale "restack owed: CR-598": dropped, the cited `next` output is in no readable source, and the restack was truly owed (event 1595), done in round 4.
- Flaky `test_board_griller` and CR-596's scenario failure: dropped, the flake is open in `flaky-test-board-griller-moved-folder-ca`; the scenario failure is a single one (event 1426).
- Verifier's sandbox board server left running: dropped, `verifier.md` line 9 already says to stop its own background tasks, confirm each ended and note any that did not, which CR-590's Verifier did in `work/verify.md`.

## 2026-12-10: CR-598, CR-599

- Version PR push needed an approval the user thought implied: dropped, the open item `2-backlog/P1/release-gate-blocks-stacked-version-pr` records this night and asks that such a request cover the push.
- `--wait approval` refused with no recorded PR: dropped, cost nothing (hand-back went through 10 s later, A-16 sent); the same open item lists it.
- Six Release Driver starts: dropped, covered by the open item `2-backlog/P1/release-driver-resumed`.

## 2026-12-10: CR-600

- CI red on test_every_topic_stays_within_its_figure after check-changed passed: dropped, same defect and fix as the point kept in the 2026-12-09 section (no inbox or backlog item holds it yet); it only adds a 4th CR (CR-600) to that count.
