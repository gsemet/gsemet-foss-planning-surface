# Study: make a CR's development faster (where its time goes, then levers)

## Intent

The owner finds a CR's development very long and wants it faster. One lead they named: move the
web UI and the board (the surface server) into a project of their own, and keep the skills and the
mod here. They have other leads in mind. This item settles, by a grill, what "long" means, where a
CR's time really goes, and which levers to pull first, ranked by gain against cost; a split of the
repository is one lead among others, not a given.

## Baseline read before the grill (read-only, batch-32, 2026-11-27 to 2026-12-01)

Timings come from file times in the archived CRs' `work/` folders and the forge's PR and CI
times; the batch's `events.jsonl` of batch-32 is not kept after the batch (only the running
batch's journal exists), so these are approximate.

- CR-523 (TUI mouse resize, +948/-155, 23 files): investigation written 14:14; coder round 1 done
  14:51, round 2 15:22; `just check` 15:31, `eval-dry-run` 15:38, local Windows long gate
  (`just scenario`) 15:38 to 15:54 (16 min wall, 3,569 s summed over its units, the stack unit
  over its budget); PR opened 15:54; merged about 2 h later (verification, description pass, CI,
  hand-back, the owner's merge, inside a stack of three).
- CR-525 (any CR leaves a batch, +4,530/-1,248, 196 files): investigation 11:28; coder round 1
  done 14:19 (about 3 h); round 2 15:22; pre-push gates 15:42 to 15:56; PR opened 15:57, merged
  17:21; the Verifier's description pass said NOT VERIFIED once before VERIFIED.
- CI per PR: 8 to 13 minutes (ubuntu, macOS, Windows `just check`, ubuntu `just scenario`,
  `eval-dry-run`).
- `just check` alone: 2 to 2.6 min of tests (2,880 to 2,970 passed), about 9 min in all on the
  user's Windows machine for CR-525.
- Neither CR touched the web client or the board; their time went to coding rounds, the gates
  and the closing steps (verify, description pass, CI, hand-back, merge).
- Cost of batch-32: $64.82; workers 64 %, Drivers 17 %, Foreman 19 %.

## Decided by the grill (see 02-answers.md)

- The pain is the wall-clock time from the "go" to a PR ready to merge (Q1).
- Leads to put a figure on: lighter gates per CR, faster agents (a faster model for some roles,
  shorter briefs and cards), and the split of the web UI and the board, which is done only if
  their share of the gates' and CI's time is large (Q2, Q3).
- No lever may cost precision in the implementation (Q2).
- A study first: measure each step's time, cost each lead, propose a ranked program of CRs that
  the owner validates (Q4).
- The proof: median go-to-ready time down at least 30 % against batches 32 and 33, with no rise
  in inspection rounds, NOT VERIFIED verdicts or red CI after a merge (Q5).

## Out of scope

Doing any of the levers here: this item decides what to study or build, and in what order.
