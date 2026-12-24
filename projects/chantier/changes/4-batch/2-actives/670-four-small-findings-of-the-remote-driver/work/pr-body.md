## Summary

A trial with a Windows Board and a Driver on a Mac left four small findings: the record of a T3 Code batch could hold a thread id typed wrongly, lease times carried no zone, the T3 Code host row said no write guard exists there, and `status` shows a link with a key. The first three are fixed. The fourth was checked and changes nothing.

## Deliverables

- On T3 Code, `foreman set` records this session's own thread id. When the typed value differs, it says so in one more line.
- Every lease time the CLI builds says `UTC`, for example `lease 1 until 00:10:00 UTC`.
- The T3 Code host rows `write-guard` and `driver-start-folder` say when the plugin's guard applies and when the `writes:` line is only advisory.
- `status` keeps its code and its link; only the lease lines it shows now say `UTC`.

## Blast radius

Lease lines are printed text, and a tool that parses them would see the extra word. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

No user answer covers this work; these are defaults to review here. How each finding is fixed comes from a reading of the code, made when the specification was written.

- Findings 1 to 3 are fixed. Finding 4 changes nothing unless a real leak is shown.
- Lease times stay in UTC and say so, because the Board and a Driver may be on two machines.
- `foreman set` is not refused on a differing id: it records the right one and goes on.
- Through a profile, `foreman set` keeps the typed value, so a Board started from a T3 Code thread does not record its own thread.
- The eval dry run drops `T3CODE_THREAD_ID` from its environment, so a local run inside a T3 Code thread does not record that thread.
- The `write-guard` mark stays `untested`: one reported refusal on an older plugin does not prove the row.

## Known gaps

- Finding 4: `status` prints the public read-only link on purpose, and only that key: it shows the board and acts on nothing. Only the `status` command prints it, and the reader in the trial already had more access than the link gives. An existing test checks that the private key is never printed. Nothing changes.
- **UNVERIFIED:** when the specification was written, a search of the tracked planning files found test data and one file of a throwaway board, holding neither of the running board's keys. The search was not re-run.
- A wrong Foreman id already recorded is not corrected, and the typed id is not checked on Claude Code or Copilot.
- `seat take` run through a profile may record the Board's own thread id (read in the code only).
- The T3 Code row on reloading after a compaction may be wrong for the same reason as the write guard row; nobody has seen that hook run on T3 Code. No trial of it is filed: that is the owner's call.

<details>
<summary>Details</summary>

## Changes

- `commands/seat.py`: `foreman set` takes the session's own thread id on T3 Code.
- `core/leases.py`: `hms` and `hm` end with ` UTC`; the tests that read a lease line follow.
- `references/hosts/t3code.json` and `docs/proofs/t3code.md`: the write guard facts.
- `evals/kit/dry_run.py`: the environment of its cases.
- A byte-size figure for the reference files is raised to match.

## Impacts

A T3 Code Foreman that types another id sees one more line. Everyone who reads a lease line sees `UTC`.

## Test plan

- [x] New or changed tests (they fail on the previous code): at `ea66ce2`
- [x] Local gates: `just check-changed` passed on the content committed as `9972929`, then on the content committed as `ea66ce2`; the full checks are the PR's CI, which is the pre-push gate
- [x] Evidence: before at `19ec4d0` (the changed tests fail), after at `9972929` (by hand on a test batch; carried to `ea66ce2`, which changes one test file only)
- [x] Review: approved, committed as `ea66ce2`
- [x] Verified at `ea66ce2`
- [x] CI green at `ea66ce2`
</details>

## Internal references

CR-670 of batch-37, stacked on CR-661. The trial: CR-101 of an iOS project, chantier 0.19.0 on Windows and 0.15.0 on the Mac.


## After the stack restack

Head `e18f80c`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
