# Answers (Chief of Staff, 2026-12-06, routine gaps, owner's batch plan approved)

1. This CR stays on the reverse-migration suite alone. The `checkbox-toggle` failure of run 47280337900 is already the CR `integration-checkbox-toggle-render-timeout` (3-ready): do not take it here.
2. The coder picks once the cause is proved; prefer the test waiting on VS Code's configuration events and `inspect`, with no change in `src/`, unless the proof shows the extension loses the association.
3. Proof by a series of fresh launches in the stress job, run on demand through a dispatch input (not in every stress run), 30 consecutive passing launches; the shard is the one that already holds the reverse-migration launch after `integration-three-parts`.
4. `integration-three-parts` goes first; this CR is stacked after it and rebases onto its `ci.yml` and stress-step changes.
5. Yes: if the cause is in the extension, the CR adds a release-notes line, as the project's release-notes rules ask.

## Second round (Chief of Staff, 2026-12-06)

Q1: the shard is not fixed here: the Driver measures a fresh launch on CI and puts the rounds in the stress shard with the most headroom under the 25-minute step timeout (the choice and the measure go in the pull request body).
Q2: yes, 15 + 15 across the two stress shards, or two narrowed dispatches, count as the 30 consecutive passing launches; any failure resets the count.
