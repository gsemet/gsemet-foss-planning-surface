# Release v0.21.0

## Goal

The user ends batch-38 with a release ("et tu finiras par une release"). This CR prepares chantier
v0.21.0 as a version PR they can review and merge: everything merged since v0.20.0, this batch's CRs
included. After the merge, the tag and the publication each wait for their word.

## Decisions (`02-answers.md`, 2026-12-31)

- **D1**: The version is 0.21.0. The rename of the per-project Chief of Staff (CR-706) is a breaking
  change in a 0.x line, so a minor.
- **D2**: The scope is everything merged since the last tag, v0.20.0, this batch's CRs.
- **D3**: The procedure is the project's own: `CONTRIBUTING.md`, "Release";
  `docs/release-process.md`; for the claims, `evals/README.md`, "Before a release: the claims".
- **D4**: No grant: each irreversible action (merge, tag, publication) waits for the user.
- **D5**: The closing cost eval of `AGENTS.md` (a `real-foreman` run in `stack` mode, about 18 USD)
  starts only on the user's go, not given at this writing.
- **D6**: No docs diagram in the release notes.

## What the release holds

Read on 2026-12-31 at `main` 4b79d1d5: 15 commits since v0.20.0. The Driver reads the list again
before it writes the notes; the git log is what counts, not this table.

| CR | What it brings | State at this writing |
| --- | --- | --- |
| CR-699 | Workers wait for a long command in slices, so their cache stays warm | merged |
| CR-700 | An idle Board uses almost no CPU and keeps listening | merged |
| CR-701 | Dashboard chart of the orchestration share per batch | merged |
| CR-702 | On T3 Code, a session declares its batch's progress link | merged |
| CR-703 | Resume a batch on another host | merged |
| CR-704 | Readable narrow Batches page, opened at the least zoom | merged |
| CR-705 | A card shows the machine its change runs on | merged |
| CR-706 | The per-project Chief of Staff becomes the Site Manager (breaking) | merged |
| CR-709 | A time-dependent test no longer turns `main` red (test only) | merged |
| CR-707 | The Foreman keeps the batch moving while a question waits | in progress, PR #771 |
| CR-708 | A multi-project Chief of Staff with its surface watch | in progress, no PR yet |
| CR-710 | The column head stays in sight in the Batch view | queued |

The release CR sits on top of the stack, above CR-707, CR-708 and CR-710. A change inserted under it
makes it update its notes and claims.

## What changes

### 1. The claims file: `evals/results/claims-v0.21.0.md`

- One row per `feat` and `fix` commit since v0.20.0, `feat(cli)!:` included, in the format of
  `evals/README.md`. It covers the commits of the open CRs under this one too.
- If the closing eval runs, its report is named in `Runs:` and its rails decide what is `exercised`.
  If it does not run, or does not count toward a release, no claim is `exercised`: each is
  `scenario only`, with the named check that proves it, or `not exercised`. A claim is never marked
  as proved by a run that did not see it.
- The file is in the release branch's tree before `just release minor` runs.

### 2. The release folder: `docs/release-notes/<date of the version PR>-v0.21.0/`

It holds `release-notes.md`, `tweet.md` and the images, written as `docs/release-process.md` says.
What is particular to this release:

- **Kind**: breaking, so the subtitle names it first ("A breaking release: ...").
- **The rename**, as a highlight that opens with what changed and what the user must do, and on a
  `Changed:` line in the visible part. Its source is the text prepared in PR #769, "Text for the
  release notes": the new name, `/chantier:site-manager`, the title ending in `· SM`; every session
  to start again, a running batch's Foreman included; on T3 Code, `scripts/install_t3code_skills.py`
  to run again; the user's own rules to reword; what was recorded before is still read.
- **The old command**: PR #769's text says `/chantier:chief-of-staff` is not accepted. That is true
  only without CR-708, which gives the command a new meaning. When CR-708 ships in this release, the
  notes take the amended text its PR holds: `/chantier:chief-of-staff` starts the multi-project role
  and `/chantier:site-manager` the project's. The notes never carry both.
- **The other highlights**: two to four in all, chosen by the Driver from what ships.
- Every `feat` and `fix` commit since v0.20.0 appears exactly once, and "For contributors" has the
  `**Not exercised by an eval.**` bullet, filled from the claims file.
- **Images**: only of visible changes, from the CRs' evidence, the board, `STATUS.md`, CLI output,
  `report.md` or `conversation.md`; cropped, anonymised, scanned and read before the commit. No docs
  diagram (D6).
- `tweet.md` holds the three posts. Only the user posts them.

### 3. The version commit and its PR

- `just copilot-models` runs first (`CONTRIBUTING.md`). A difference that touches an agent file's
  model is named in the PR.
- `just release minor` bumps 0.20.0 to 0.21.0 and makes the single commit `release: v0.21.0`. No
  version is edited by hand. It takes over 12 minutes, so it runs where no shell timeout cuts it.
- The PR's body shows `release-notes.md`, then `tweet.md`, each after a `---` rule, with the images
  linked at the PR's head commit, and is refreshed before the merge.
- As the top of its part of the stack, the PR owes the local long gate `scenario` at its head
  (`AGENTS.md`), besides a green CI.

### 4. After the user's merge

Each step waits for the user's word (D4), in the order of `CONTRIBUTING.md`, "Release":

1. the merge itself, by rebase, once the PRs under it are merged;
2. `just tag`, from the main checkout on `main`;
3. `scripts/release_notes.py --prepare v0.21.0`, then `gh release create v0.21.0 --verify-tag` with
   the reviewed notes and the listed images.

`release: v0.21.0` must be `main`'s head when `just tag` runs: nothing else is merged in between.

## Out of scope

- Any change to the product, the cards or the CLI: a defect found while preparing the release is
  reported, not fixed here.
- The closing cost eval's start and its report's PR: the Site Manager's, on the user's go.
- Posting the thread.

## Evidence

- **C1**: At the PR's head, `just check` is green in CI, its release notes check included
  (`scripts/release_notes.py --check`), and so are the other jobs `AGENTS.md` names.
- **C2**: `chantier gate <cr> scenario` passes at the PR's head.
- **C3**: The version read at the PR's head is 0.21.0 (`uv run --script scripts/version.py show`), and
  the PR adds one commit, `release: v0.21.0`, holding the bump, the release folder and the claims file.
- **C4**: The `feat` and `fix` commits of `git log --no-merges v0.20.0..HEAD` at the PR's head,
  compared with the files at that head: one row each in `claims-v0.21.0.md`, one mention each in
  `release-notes.md`, none missing and none twice.
- **C5**: No claim is `exercised` without the report and the rail that saw it, and every claim that is
  not `exercised` is in the notes' "Not exercised by an eval" bullet.
- **C6**: The notes' subtitle names a breaking release, and the visible part says what the rename
  asks of the user. What they say of `/chantier:chief-of-staff` matches what the command does at the
  PR's head.
- **C7**: The notes and the thread hold no CR or batch number, personal path, user name or email. The
  `--scan` of each image's HTML source exits 0, each image was read before its commit, and none is a
  docs diagram.
- **C8**: The PR's body shows the notes and the thread as they are in the release folder at its head.
- **C9**: Nothing was merged, tagged or published without the user's word for that action. After the
  word, the tag v0.21.0 is on the `release: v0.21.0` commit and the published notes are the reviewed
  ones, with their images.

## Questions for the Site Manager

- **Q1**: Does the closing cost eval run, and when? It needs the user's go (D5). To feed the claims
  file, it must end before the version PR is prepared. Without it, the release can still be prepared,
  with no claim `exercised`.
- **Q2**: `CONTRIBUTING.md` asks, before a release, for the `full` campaign and both quick ones. The
  answers speak only of the closing `real-foreman` run. v0.20.0 shipped with that one run. Is the
  same accepted for v0.21.0?
- **Q3**: If CR-707, CR-708 or CR-710 is not ready when the rest is, does the release wait? The
  answers include this batch's CRs, so this specification waits for all three. Leaving CR-708 out
  would change the rename's text (part 2).
- **Q4**: `conversation.md` is today a copy of `02-answers.md`, not excerpts of a conversation as
  `docs/release-process.md` asks. The Site Manager is to replace it, and refresh `report.md`, before
  the version PR is prepared. Until then, `conversation.md` is no source for an image.
