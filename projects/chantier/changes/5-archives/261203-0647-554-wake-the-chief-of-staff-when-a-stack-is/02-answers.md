# Answers

Short name: `stack-overdue-wake`

Decided by the Chief of Staff with cautious defaults ("Stop les questions"), taken for the owner, 2026-12-02. Split from `stack-upkeep` on the spec critic's advice (that CR's answers Q6, Q8, Q9, Q11).

1. stack-overdue-wake-Q1: **What is wanted.** A: as `01-intent.md`; the design is section 2.4 of `work/reference-first-spec.md` (read-only reference), the answers Q3 and Q5 of `stack-upkeep`.
2. stack-overdue-wake-Q2: **Scope.** A: the watcher's wake (`hub/watch_stack.py`, the watcher edit), its `AGENTS.md` clause and cards; not the `status` line or the rule (that is `stack-upkeep`).
3. stack-overdue-wake-Q3: **Zone and clock.** A: local time (`clock.local_hhmm`); the scenario backdates the `t` of the `handback` and `agent` events, unit tests pass `now`.
4. stack-overdue-wake-Q4: **File limit.** A: `hub/watch.py` is at 400 lines (`test_code_targets.py`): the spec names what moves out of it into `watch_stack.py`; no new test case goes in `tests/test_next_advice.py`.
5. stack-overdue-wake-Q5: **Order.** A: after `stack-upkeep`.
6. stack-overdue-wake-Q6: **Told once.** A: in memory per CR and run; a restarted watcher may tell it once more (named in Known gaps).

Grilled enough: by default (the owner said to stop the questions).

Destination: running batch batch-33.
7. stack-overdue-wake-Q7: **The writer's open points.** A: defaults kept. The interface from `stack-upkeep` is read from that CR's spec after its split (`stack_upkeep.overdue`, one function wording the `stack overdue:` line for `status` and the watcher); the watcher uses that one wording, never a copy. The rename of `watch_stack.py` is left for later. Taken for the owner by the Chief of Staff, 2026-12-02.
