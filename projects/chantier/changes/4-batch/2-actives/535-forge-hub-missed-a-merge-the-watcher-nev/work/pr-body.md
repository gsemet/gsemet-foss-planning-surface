## Summary

A merge on the forge could be lost between the forge and the session that records it. In one real batch the forge hub wrote the merge of one change, then wrote nothing for three more merges in a row, while a watcher was running; the user found the first by hand and a session of the user's recorded each one by hand. Three things change: the hub no longer lets one failure hide another PR's merge (and names every failure), the watcher checks the forge once through the server when it may have missed a merge, and `status` names a change merged on the forge that the journal has no `merged` line for.

## Deliverables

The watcher's new safety net, in one flow (it asks the server, the server reads the forge, the watcher prints; it appends nothing to the journal and reads no forge itself):

```mermaid
sequenceDiagram
    participant W as watcher (hub/watch.py, watch_net.py)
    participant S as surface server (op prs.get)
    participant F as forge (gh / glab)
    Note over W: IDLE end, or a still-watching telling / wake while the hub is idle or its read is stale
    W->>S: prs.get (project, no batch id), 30 s wait, no retry
    S->>F: one read of the batch's PRs
    F-->>S: PR states
    S-->>W: one row per PR (why: merged, merged_at, merged_into) and an error
    W-->>W: print "watch: forge check: <cr> <pr> merged on the forge at <t> into <base>, not recorded: ..."
    W-->>W: or "watch: forge check not made: <why>"
```

What the reader sees before and after, by cause tried (H = hypothesis):

| | Before | After |
|---|---|---|
| H2: one bad link (another repository, a GraphQL error, a PR not shown) | the whole project's read failed, no merge line | one read per repository; a group that fails with an error naming one PR is read link by link, so the other PRs are read; the bad link is named in the hub entry's `error` |
| H3: one provider or one project raising | the rest of the cycle was skipped | caught per project and per provider; the others' events stay; the failing one is named in `error` |
| H6: a change back with a new PR in the same batch | the `merged@1` duplicate key had no PR, so the second merge never got a line | the duplicate key holds the PR (payload unchanged) |
| H1: a `batch.json` that cannot be read | read as "no batch", silently | named in the hub entry's `error` and by `status`; the watcher counts it as a batch in flight |
| `status` | said nothing about a merge the hub saw and the journal lacks | `forge hub: <cr> <pr> merged on the forge at <t> in the hub's last read, the journal has no merged line for it ...`, and a clause when the hub's last read is absent or older than three cycles |
| watcher at its idle end | "no event for <name> in 2 h" and nothing else | before it, the missed merges the server's read shows, or one line saying why the check was not made |

Choices that matter:

- The cause: the best-supported cause is a server of another build serving the surface while the hub ran in the first one (H4, proven at 0.15.1 by reading, fixed since commit 3161c7fd, "one server per surface, a watcher that confirms the hub's server"). The incident's own data was not available, so this is the best-supported cause, not a proof from the incident. H2, H3, H6 and H1 are proven at 0.15.1 and at the head and fixed here. H5 (a journal or record of another build) and H7 (a ready hand-back with no PR recorded: `handback ready` refuses) are cleared by tests.
- The net uses the server's existing `prs.get`; no op, no journal type and no published API changes.

## Blast radius

Grade: 2. The hub's read, the `merged@1` duplicate key (the payload is unchanged), the watcher's end and `status` lines change; the hub is shared code that every project of a surface uses. Rollback is a revert of the PR; a hub of the old build writes entries without the new `merged` field, which `status` reads as none.

## Autonomous decisions

- The hub reads one query per repository of a project, and re-reads a failed group link by link only when the error names one PR, so a bad link no longer hides the others; a whole-forge failure (`gh` missing, no network) still costs one call. The rules in `AGENTS.md`, `CONTRIBUTING.md` and `docs/forge-connectors.md` that said "one query per project" now say per repository.
- The `merged@1` duplicate key gains the PR. The payload is untouched; a hub of an older build in the same surface may write one extra, harmless duplicate line.
- The net waits at least `max(events.wake_every, three hub cycles = 60 s)` after the watcher's start or its last check, so the hub's own read comes first.
- The hub entry's `merged` items also carry `into_cr` and `landed_with`, so `status` words a PR merged into another change's branch as "not landed, record nothing" and not as an `order merged`.
- When the server's answer carries a `skipped:` error (events it set aside) the watcher tells the rows and prints no "not made" line; for an unclaimed link it tells the rows and one "not made" line; only a failed forge read tells no rows and prints the "not made" line.
- `watch.run` moved to `watch_cmd.py`, and the new `merged_into` and `merged_then` are in `watch_net.py` and `lines.py`, to keep files within the 400-line limit.
- `read_batch_json` names a file that cannot be read or is not valid JSON, where `status` used to print a traceback.

## Known gaps

- The long gate (`just scenario`) is waived for this change (it is validated by the stack's top change) and was not run locally. It passed at `f590181` in the pipeline's `just scenario (ubuntu-latest)` job, after three hub-line assertions of `scenario/run_scenario.py` were updated for the new clause; the scenario was not run on Windows or macOS.
- `status` reads the hub's recorded reads: it cannot name a merge the hub never read (a hub idle, or one that missed the PR). The watcher's check is the cover for that case, and `status` says in one line when the hub's read is absent or stale.
- The check asks the server for a read, so it works only while a server answers; when none does, it says so in one line and cannot find the merge.
- The cause of the three missed merges is the best-supported one (a second server of another build, H4), not a proof from the incident's own data, which was not available.
- No committed test covers the watcher counting an unreadable `batch.json` as a batch in flight (a probe showed it does).
- `STATUS.md` does not carry the new `status` lines: they are in the `status` command's output only, and `STATUS.json` gains no field.
- A failed forge read leaves the last good read's rows in the server's answer; the watcher tells none of them.
- H4 (a), a sink that raises once being unsubscribed, is cleared by reading and by one test of the unsubscription; no live reproduction.

<details>
<summary>Details</summary>

## Changes

- `hub/cycle.py`: a guard per project, one read per repository and a link-by-link re-read when an error names one PR; `read_at` and the new `merged` field written at a read.
- `hub/interests.py`: `collect_each` catches any exception of a provider and names it.
- `hub/batch_prs.py`: `read_followed` raises for an unreadable `batch.json`; `merged_seen` lists the followed batch's PRs the read shows merged.
- `hub/schemas.py`, `hub/journal.py`: the `merged@1` duplicate key holds the PR; `SKIPPED` constant.
- `hub/state.py`: the `hub` entry's per-project fields gain `merged`; docstring updated.
- `hub/lines.py`: the stale-read clause, the missed-merge line (`forge hub: ... the journal has no merged line for it`), `merged_then`.
- `hub/watch_net.py` (new), `hub/watch.py`, `hub/watch_cmd.py`, `hub/watch_lines.py`, `hub/feed.py`, `board/address.py`: the watcher's check through `Board.prs`, its gates and its two lines.
- `core/records.py`: `read_batch_json` names an unreadable record.
- `skills/chantier/references/topics/watcher-lines.md`: one sentence for the `no event ... in 2 h` line when a forge-check line comes before it.
- `AGENTS.md`, `CONTRIBUTING.md`, `docs/forge-connectors.md`, `docs/web-board.md`: sentences made false by the above.
- Tests, parametrized and offline: `test_hub_connectors.py` (H1 to H3, H5 to H7), `test_board_idle.py` (H4 a), `test_watch_confirm.py` (status lines, H4 b guards), `test_forge_hub.py`, `test_watch_foreman.py` and `watch_fakes.py` (the net).

## Impacts

Users see the new `watch: forge check` lines and the new `status` lines. Developers: the hub entry in `server.json` gains `merged`. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code: H2, H3, H6, H1 failed on 0.15.1's code when tried in a throwaway tree)
- [x] Local gates at `f590181`: `just check` pass (3146 passed, 39 skipped); `just eval-dry-run` pass (26 of 26)
- [x] Evidence: the verification notes at `f590181`: the H1, H2, H3 and H6 tests pass at the head and fail on `a11c696`; the real `status` and a real `watch --stream` against a throwaway board with a stub `gh` print the new lines
- [x] Review: approved at `f590181`
- [x] Verified at `f590181`
- [x] CI green at `f590181`: `just check` on ubuntu, macOS and Windows, `just eval-dry-run` and `just scenario (ubuntu-latest)` pass

## Internal references

CR-535 hub-missed-merges-find-the-cause-add-a-safety-net-and-a-status-line (batch-33). Coder reports: `work/coder/r1.md`, `r2.md`, `r3.md` in the CR folder.

</details>
