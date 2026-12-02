# Answer 1 (the owner, 2026-12-01, in chat: "On grille tout ça et on empile pour cette nuit")

Grilled in the night's lot, restatement without objection: find why the hub missed three merges in a row (cause unknown); a safety net (when a watcher ends on its 2 h quiet or the hub is idle, the open PRs of the batch are checked on the forge and a missed merge is reported); `status` names a CR whose PR is merged on the forge with no `merged` event.

# Answer 2, hub-Q1 (2026-12-01, the owner)

Scope: A (recommended), the cause, the safety net and the `status` line. If the cause stays unfound, the net and the `status` line still ship and the CR says so.

Destination: running batch batch-33.

# Answer, defaults for the night (2026-12-01)

Chief of Staff's cautious defaults for the specification, on the owner's word « Stop les questions » (2026-12-01), from an advisor (Fable) that read the code at 5776b305; an open point takes the default, noted in the spec as taken for the owner. General rules for the batch's stack: a card sentence only where an old one becomes false; an AGENTS.md edit only where a rule becomes false; tests parametrized in existing files (the 30 s allowance of `just test`); a cause that stays unfound after a time-boxed look is said in Known gaps, and the rest ships.

Defaults: the watcher never reads the forge itself (AGENTS.md says so): the net is one read asked of the server when the watcher ends on its 2 h quiet or the hub is idle. `status` reads the hub's recorded last reads, with no forge call of its own. The cause stays unfound after a time-boxed look: ship the net and the line, and say so. If its spec edits a watcher page of the cards, declare it after CR-520 (the Chief of Staff declares that `after`).

# Answers to the spec-writer's four questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. The watcher does not read the forge itself and AGENTS.md gets no new exception: at its 2 h quiet end it asks the server for one read. When that read cannot be made (the link is the problem), the watcher prints one line saying the check could not run and why, so a missed merge is never silent.
2. `status` makes no forge call. It reads what the hub recorded of its last reads and the batch record, and names a CR whose PR the hub's last read shows merged with no `merged` event, or says in one line that the hub's read is absent or stale. A batch record that cannot be read is reported, never read as "no batch".
3. The net prints only; it appends nothing to the journal and records nothing in the batch.
4. The incident's data (another project's journal, `server.json`, `batch.json`) is not available: the cause comes from the hypothesis tests; "not found" is an accepted result and the rest ships.

# Answer to the spec-writer's last question (2026-12-01, the Chief of Staff, cautious default for the owner)

Keep `prs.get` as the server's existing behaviour, with no new op and no change to the published API. The net adds no journal line of its own. The CR joins `after CR-520` (it edits `watcher-lines-p2.md`).

# Answers to the spec-critic's five findings (2026-12-01, the Chief of Staff, the critic's recommended options, for the owner)

1. Where the hunt starts: A. Build the hypothesis tests against the 0.15.1 behaviour (the `v0.15.1` tag, its record and journal) first, H5 first, then H2, H3, H4 and H6; rank H7 and H1 only after. Drop the sentence that infers a record with no followable PR link from the incident's 2 h end line (the end line proves nothing about the build: `2b812690` changed the end the same day).
2. When the net runs: A. At the `IDLE` end, and also once at each `--stream` still-watching telling or `events.wake_every` wake, and at the Foreman's timer, only when the hub is idle (`state.live_entry(HUB).idle`) or its read of the project is stale. It still prints only and appends nothing. It is a read asked of the server (`prs.get`), never a forge call of the watcher.
3. How `status` sees a merge: A. As written, and Known gaps say plainly that `status` cannot name a merge the hub never read; the net of finding 2 is the cover.
4. Fix, no behaviour: delete question 1 of the questions section and add the `prs.get` answer to the Decisions list.
5. Bundle: B, one CR. The scope was settled (hub-Q1, A) and a split is more specs tonight. If the cause hunt (a) ends as "not found" within its time box, the net (b) and the `status` line (c) still ship and the CR says so.

# Writer's settled values (2026-12-01, the Chief of Staff, confirmed for the owner)

Stale bound of three cycles, 30 s wait for the net, order of the hypotheses H5, H2, H3, H4, H6 then H7, H1: kept. The line wording `watch: forge check: …` / `watch: forge check not made: <why>` is kept. Spec is final; no second critic run. It joins `after CR-520`.
