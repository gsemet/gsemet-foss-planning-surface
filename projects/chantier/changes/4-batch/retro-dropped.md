# Retro, dropped points: batch-33

## 2026-12-03: CR-516, CR-517, CR-518, CR-519, CR-520, CR-521, CR-524, CR-527, CR-528, CR-529, CR-530, CR-531, CR-532, CR-533, CR-534, CR-535, CR-536, CR-537, CR-538, CR-539, CR-540, CR-541, CR-542, CR-543, CR-544, CR-545, CR-546, CR-547, CR-548, CR-549, CR-550, CR-551, CR-552, CR-553, CR-554, CR-555, CR-556, CR-557, CR-558, CR-559, CR-560, CR-561, CR-562

- [chantier] 75 lease-late events: Drivers' leases lapse during long checks, gates and CI waits, and the Foreman then checks a live Driver.
  - critic, drop: `help lease` says a late lease is no failure and a running or queued gate already keeps it live; most lapses followed round, note or worker events, and the one reclaim (CR-516) was of a Driver that had ended.
- [chantier] The stack driver moved a working CR's base during its round, each move restarting the review (CR-548).
  - critic, drop: one CR, its $27.31 is not shown to come from the moves (it also had large scope), and `retake.md` already folds rebase notes into one rebase before the next push.
- [chantier] Two specifications stopped their Driver on a claim not checked before the go (CR-562, CR-557).
  - critic, drop: covered by the open item `spec-critic-does-not-check-that-a-stated`.
- [chantier] CR-537's commits reached the default branch through another PR's rebase merge while its own PR stayed open.
  - critic, drop: the stack driver reported all five open PRs after the merge (events line 1354) and four were recorded from that, so a status line would not have removed the ask to close #519.
- [chantier] After the stack-ready ask was recorded as free text, `next` kept saying no ask yet.
  - critic, drop: one occurrence with no measured cost; the recorded ask began `stack-ready-to-merge:` (with a colon), which the CLI does not recognise, and no event shows a wrong action from it.
- [chantier] While the batch only waited, the Foreman kept waking (394 wakes, $31).
  - critic, drop: covered by the open item `foreman-idle-wakes`.
- [chantier] The pause cleanup kept CR-527's and CR-528's worktrees although both Drivers' tasks had completed.
  - critic, drop: covered by the open item `t3-merged-worktrees-removed`.

## 2026-12-03: CR-563, CR-564, CR-565, CR-566, CR-567, CR-568, CR-569, CR-570, CR-571

- [chantier] `next stack --lease <n>`, which the stack-driver card writes, answers `error: unknown CR stack`.
  - critic, drop: covered by the open item `next-stack-refused-stack-driver`.
- [chantier] An ended stack driver stays recorded and `next` says nothing due while `forge-stack show` fails its checks.
  - critic, drop: no stall is shown; CR-568 and CR-564 were handed back at 10:20 and 10:23, and `take stack` followed at 10:24.
- [chantier] After a stack merged whole, `order merged` of the bottom CR says `restack owed` for the CR above, already merged.
  - critic, drop: a single stack merge, with no cost or action following from the `restack owed` line in the events.
- [chantier] refused `rm -rf "$B/$T"` and another `rm` on a variable path (Claude Code's removal safety check).
  - critic, drop: the refused commands cost no ask, round or defect, and the refusal text already says how to proceed.
- [chantier] refused `rm -rf <work>/verifier/../scratch/e3` (Claude Code's removal safety check).
  - critic, drop: one CR, and the only effect is scratch folders left in its unpublished work folder.

## 2026-12-04: CR-572, CR-573, CR-574, CR-575, CR-576, CR-577, CR-578, CR-579

- dropped, CR-575's rounds used up on two wording gaps in a proof document: happened once and cost one answered question; an uncounted round would weaken the round limit.
- dropped, CR-579 merged short of its measured goal: happened once, shipped as a known gap, no defect reached the user.
- dropped, flaky "seat take ends A's watcher" check: covered by 1-inbox/flaky-seat-take-watcher-ci-case.
- dropped, flaky `surface_entry` read of server.json: covered by 1-inbox/flaky-surface-entry-server-json-read.
- dropped, CR-578's scenario expectation found out of date by the long gate: happened once, the gate caught it as designed.

## 2026-12-04: CR-524 (release v0.16.0)

- dropped (release), the release was prepared several times as the eval conditions changed: one occurrence, the cause was the owner's conditions changing.
- dropped (release), the release CR joined before its stack was merged and `release go` refused the push: the refusal did its job; the cost falls under the Driver restarts point.
- dropped (release), the brief lists drafts of a renamed folder: happened once, with no cost.
- dropped (release), `release go` doubles "the release PR": wording only.
