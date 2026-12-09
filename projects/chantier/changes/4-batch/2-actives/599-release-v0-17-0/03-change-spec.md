# Release v0.17.0: release commit ready, long gate passed

## Goal

On the morning of 2026-12-10 the user finds the release commit of chantier v0.17.0 in an open
version PR, with the long gate passed on its head, ready to release. It ships batch-34's work since
v0.16.0. Nothing is merged, tagged or published without the user (floor 1 and 6; Q3).

## Procedure

The project's own, in the chantier repository: `CONTRIBUTING.md` "Release", steps 1 to 3, and
`docs/release-process.md` for the
release folder, the notes, the thread, the visuals and the anonymisation. This specification
restates neither; it names what this release decides.

## What changes

- **Version** (Q1): 0.17.0, a minor step from 0.16.0, so the prepare step is `just release minor`.
  `pyproject.toml` and every versioned file are changed by that command only, never by hand.
- **Batch**: the CR joins batch-34 as its release CR (`order add --release --note <folder>`, the
  folder being this CR's), on top of batch-34's stack once that stack is merged on `main`; the long
  gate runs on the CR's reference in that batch.
- **Base** (Q3, C5): the release branch stacks on the branch of the eval's report PR (`real-foreman`
  run 11, stack mode, T3 Code), the only writer of `evals/results/claims-v0.17.0.md`. The Driver
  writes the release folder meanwhile, and runs `just release minor` only once that claims file is
  in the release branch's tree; before, `just release` refuses at its start. The version PR's base
  is `main`, not the report PR's branch: it carries the report's commits under the `release:`
  commit (as v0.16.0's history), so the user merges once and the long gate's head stays valid. It
  is opened as a ready PR, not a draft.
- **Run that does not count, or no report PR** (C6): a run 11 that does not count still gets its
  release commit, with every claim it did not validly exercise under "Not exercised by an eval.",
  and the hand-back says so in its first line. With no report PR at all, the Driver stops at the
  release folder and hands back blocked.
- **Release folder**: `docs/release-notes/<date>-v0.17.0/`, dated by the version PR's day
  (`2026-12-10` if opened then), holding `release-notes.md`,
  `tweet.md` and the PNG captures, as docs/release-process.md says. Sources for the visuals: this
  CR's `report.md` and `conversation.md`, batch-34's `STATUS.md`, the board, CLI output. No docs
  SVG diagram (Q3).
- **Claims**: claims of the claims file not exercised by run 11 appear in the notes' "Not
  exercised by an eval." bullet as `evals/README.md` and docs/release-process.md say (Q2); no
  other campaign is run for them.
- **Version PR**: pushed and opened on `main`, ready (not a draft), its body showing `release-notes.md` then `tweet.md` after
  `---` rules, the images linked at the PR's head commit.
- **Long gate** (Q4): `chantier gate release-v0-17-0 scenario` passes locally on Windows at the
  version PR's head before the PR is called ready, and the pipeline's `just scenario
  (ubuntu-latest)` job is green at that head. A change inserted below the release PR moves the
  head: the notes are updated and the gate runs again.

## Out of scope

- Merging the version PR, `just tag`, `gh release create`, posting the thread (CONTRIBUTING.md
  steps 3's merge to 6): each waits for the user's word.
- Any eval campaign other than run 11; any change to the code, cards or CI.

## Evidence

- The version PR's head is the `release: v0.17.0` commit made by `just release minor`, with
  `just check` passed by that command (which runs `scripts/release_notes.py --check`).
- `uv run --script scripts/release_notes.py --scan <page>...` exits 0 on each HTML source; each
  PNG is read before it is committed.
- Every `feat:` and `fix:` commit of `git log --no-merges v0.16.0..HEAD` appears exactly once in
  the notes, and has a row in `evals/results/claims-v0.17.0.md`; a commit with no row there is
  reported to the Chief of Staff in the hand-back, never added to the claims file by the Driver
  (the report PR is its only writer, Q3).
- `chantier gate release-v0-17-0 scenario` passed at the head (Windows), and the PR's `just
  scenario (ubuntu-latest)` job and the `check` jobs are green at the same head.
- No merge, tag or release exists for v0.17.0 at hand-back.

## Questions for the Chief of Staff

None.
