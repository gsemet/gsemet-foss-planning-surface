# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 7 and 8 of run 7.
- Q2 The printed line fits the session that reads it (Chief of Staff or Foreman); a session that needs no watcher of its own is not told to start one. The first-turn path names the seat before the watcher.
- Q3 Who may hold the seat, and when a watcher ends, do not change.

Destination: running batch batch-33.
Spec critic: yes (host behaviour and several areas).

Grilled enough: yes.
- Q4 (taken for the owner) This CR makes the `foreman transcript` correction (the own id recorded whole); `t3-batch-cost-found-and-close-refuses` keeps the card and host-row wording and the cost lookup. This CR runs after that one (`order after`).
- Q5 (taken for the owner) With no seat recorded, any session but the Foreman reads the "take the seat first" line, a Griller too.
- Q6 (taken for the owner, from the spec-critic) At a reload with no seat recorded, the session only reports the free seat: it takes no seat and starts no watcher. The line's "take the seat first" applies outside a reload, and the cards say so. A reload of the session that holds the seat is unchanged.
- Q7 (taken for the owner, from the spec-critic) A seat recorded with no transcript, or a `seat.json` that cannot be read: the line says the seat cannot be told and that the Chief of Staff repairs or takes it, another session's only on the user's word; it gives no bare `seat take` command.
- Q8 (taken for the owner, from the spec-critic) The eval audit's claim match (`evals/kit/audit.py`, `claim_call`) still finds a claim typed with the bare id when the CLI recorded the whole one.
- Spec-critic fixes to apply: "Order" says this CR runs after `t3-batch-cost-found-and-close-refuses` (`order after`) and that area 1 is this CR's; drop the conditional sentence and the open questions.
- On the spec-critic's point about the `mcp:launch:` form: it is a real own id. The batch-33 Foreman, a thread started by a thread launch, is recorded with an `mcp:launch:` id as both `foreman` and `foreman_transcript` (`4-batch/batch.json`). Keep the form; say where it was seen, quoting no id.
- Fact (Chief of Staff, 2026-12-03, read from the machine's uv cache): eval run 7 ran a cached `uvx` build of `55ae4bba` (built 2026-12-02T15:59Z), not `36f7d4b`; only the cards were read at `36f7d4b`. Where the specification cites run 7 it says so, and every behaviour it relies on is checked in the current code.
- Precision (2026-12-03, checked): that cached build was made at 15:59Z from run 6's head `882959a`, whose CLI source is identical to `55ae4bba` (the same change before its rebase merge on `main`, hence the later commit date).
- Q9 (taken for the owner) A record that already holds the bare id given: nothing is corrected, the command behaves as today (the default the specification wrote).
