# Wake the Chief of Staff when a stack is overdue

# Intent

Second half of the CR `stack-upkeep` (folder `1-inbox/stack-kept-up-to-date`): the Chief of Staff is woken once when a stack due has not been acted on for 30 minutes, and tells the Foreman.

Seen in batch-33 (2026-12-02): the Foreman ignored the `take stack` line for 5 h 50 (15 CRs turned ready). Nobody saw the stack overdue. `stack-upkeep` prints the `stack overdue: <crs> (<PRs>) ready since <HH:MM>` line in `status` and tells the Foreman at each hand-back and heartbeat; this CR adds the wake: the Chief of Staff's watcher tells the overdue line once per CR and per run, from the record and events alone (new `hub/watch_stack.py`, nothing recorded, no journal type, the hub untouched), and the Chief of Staff tells the Foreman, with no ask to the owner.

It amends one clause of the `AGENTS.md` watcher/hub paragraph (the Chief of Staff's watcher also tells the overdue line), and the watcher's cards. `hub/watch.py` is at its 400-line limit: the spec says what moves out to make room.

The design is section 2.4 of the first specification of `stack-upkeep`, kept in `work/reference-first-spec.md` of this folder. It follows `stack-upkeep` in the batch (it reads its `stack overdue` line and rule).
