## Summary

A batch that has run or finished looked empty: the Claude Code board pane showed the merged CRs of every batch together, a paused batch was folded and showed only its spend, a spend that was not measured read as a bare dash, and `chantier status` printed each CR as a row but no summary. Now the pane and `status` say the same things in the same words: which CRs the batch merged, how many are merged, ready, working and queued, what it has spent (`unknown` when not measured, never `$0.00`), how long it has run, and whether the surface server and the watcher run.

## Deliverables

`chantier status` gains one block, printed after the `watch:` lines and before the CR rows. It is read from the same functions as the pane's index (`status/views.py`, `status/write.py`), so the two cannot disagree. No existing line is removed or reworded.

`status` of a running batch at `95d4d2b` (addresses and key redacted):

```text
figures: 29 CRs: 6 merged, 14 ready, 4 working, 5 queued; started 9 h 6 min ago; spent unknown; no merged CR priced yet
merged in this batch (6 of 29):
  CR-<n> <title> | https://github.com/gsemet/chantier/pull/503 | - | 2026-12-01T23:16:18Z
  CR-<n> <title> | https://github.com/gsemet/chantier/pull/502 | - | 2026-12-01T23:16:12Z
  ...
server: running, PID 15260, chantier 0.15.1, <build note>, read-only: http://<lan-ip>:8765/?k=<read-key> (it shows the board and acts on nothing; it can be shared)
watcher: another session's runs (<session id>)
```

```mermaid
flowchart LR
  R[batch record] --> V[status/views.batch_figures]
  S[server.json + watcher locks] --> W[status/write.services_view]
  V --> I[STATUS.json index] --> P[board pane]
  V --> F[status/figures.status_block]
  W --> F
  W --> I
  F --> C[chantier status]
```

- The pane's batch title and figures line say `spent unknown` for a spend not measured and `at least $x` while calls are not priced; a measured `$0.00` stays `$0.00`.
- A folded (paused or finished) batch's title carries its counters: `<batch>  $12.40 · 15 merged of 18`.
- `status` prints the board's read-only link only, never the private link or any key; the pane keeps both links with their keys, as it is the user's own screen.
- The watcher is named by session id (no PID: its lock file stays empty by design).

## Blast radius

Grade: **1**. The change adds lines to `status`, a few words to the pane, and one shared function; it writes nothing and reads only what `status` already read, plus the server's read-only key. A plain `git revert` restores the previous output.

## Autonomous decisions

- The merged lines of `status` are indented by two spaces, so that readers that look for lines starting with `CR-` (the scenario, the tests) do not take them for CR rows.
- The new block also appears in `status --refresh`, the call that refreshes the batch's cost before printing: it is printed by every `status` without `--since`.

## Known gaps

- **UNVERIFIED:** no screenshot of the pane from a real session at this head: the pane's wording is proved by its tests, not by a real Claude Code session.
- The merged list is uncapped, so each `status --refresh` of a batch with many merged CRs prints more lines; a cap would be a later change.
- The watcher shows by session id only; a PID in its lock file would change the "empty lock" rule and is a later change.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/scripts/cli/src/chantier/status/figures.py` (new): the `figures:`, `merged in this batch`, `server:` and `watcher:` lines.
- `status/views.py`: `batch_figures`, used by the pane's index (`dashboard_view`) and by `status`.
- `commands/batch_status.py`: prints the block for a plain `status`; `--since` is untouched.
- `hooks/register.tsx`, `types/index.d.ts`: `spent unknown` / `at least $x` in the title and the figures line, the figures line joined with `; `, the folded title's counters, the `unpriced` field typed.
- `docs/boards.md`: the pane paragraph describes both.

## Human decisions

- Both links in the pane (read-only and private, with keys); `status` shows the public one only because its output goes into transcripts and logs.
- The stats and the services state appear in the pane and clearly in `status`: the batch's merged CRs, counters, spend or `unknown`, how long it has run, the server and the watcher.
- A folded batch's title carries its counters.
- The watcher is shown by session id only.

## Impacts

`chantier status` output is longer by the block above; the pane's folded batch titles and spend words change. No other visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_status_index_services.py`, `hooks/register.test.tsx`
- [x] Local gates at `95d4d2b`: `just check` (3147 passed, 39 skipped), `just mod` (123 pass), `just eval-dry-run` (26 of 26 cases as expected)
- [x] Evidence: after at `95d4d2b`: the paste of `status` above, from a live batch, with the output at the base (`55f9b45`) diffed line by line (every old line unchanged); no pane screenshot yet (Known gaps)
- [x] Review: approved at `55f9b45` (the reviewed tree, committed as `95d4d2b`)
- [x] Verified at `95d4d2b`
- [x] CI green at `95d4d2b`: `just check` on Ubuntu, macOS and Windows, `just eval-dry-run` and `just scenario` on Ubuntu

## Internal references

CR-542 pane-and-status-the-batch-s-merged-crs-counters-and-services (batch-33, stack, after CR-540). Coder notes: work/coder/r1.md.

</details>
