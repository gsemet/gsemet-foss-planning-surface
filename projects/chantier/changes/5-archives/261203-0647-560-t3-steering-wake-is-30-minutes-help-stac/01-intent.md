# T3 steering wake is 30 minutes; help stack explains a stack of one

T3 Code costs the Foreman too many wakes, and `help stack` leaves a stack of one PR unexplained. This is the second half of `t3-code-no-turn-ends-on-a-background-wai` (which keeps the waits). Eval run 6 (T3 Code, 2026-12-02): the Foreman had 50 wakes against 7 in run 4, 9 of them heartbeats on a 15-minute period (about 18 % of its cache-read tokens).

1. The T3 steering wake (heartbeat) default is 30 minutes, in `config/chantier.defaults.yml`, the `steering-wake-bound` row and `host-heartbeat-t3code.md`; docs that quote 15 minutes are updated. A project's own `chantier.yaml` value still ranks above.
2. `help stack` says a stack is rebuilt only while two PRs remain, and which hand-back follows (the forge refuses a stack of one PR, HTTP 422): the ordinary ready-to-merge ask on the default branch, as far as the CLI allows it (the Driver rereads `judge`, the `stacked` flag and `forge-stack` first and states only what the CLI does; if the CLI refuses the alone ask, that is a separate CR).
