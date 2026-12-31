# Release 1.19.0: main plus the flowchart comments of PR #837

## 1. Goal

Users can install version 1.19.0 of Markdown OKF-Schema Studio from the VS Code Marketplace and
Open VSX. It holds what is on `main` plus pull request #837 (CR-696, a review thread shown on one
box, arrow or subgraph of a Mermaid flowchart). The owner reads the release notes after the
publication, not before.

## 2. Decisions

From `02-answers.md` (the owner, 2026-12-27):

- **D1**: finish with a release, version **1.19.0**.
- **D2**: content is `main` plus #837. The other queued CRs of batch-16 resume after the
  publication; none of them is merged before it.
- **D3**: the steering session may merge #837 and the version pull request itself, each one rebased,
  with green CI and full verification. The second merge publishes. No review of the release notes
  comes first; the owner reads them after the publication.
- **D4**: the procedure is `.agents/guidelines/release-process.guidelines.md` and "How to Release" in
  `CONTRIBUTING.md`.
- **D5**: no docs diagram.
- **D6**: the CHANGELOG reference of CR-651 is added before the version commit, if still missing.
- **D7**: only the owner posts the announcement thread.

D3 replaces, for this release only, the procedure's "the owner merges the version PR" and its review
of the notes in the pull request. Every other rule of the procedure stands, and no guideline is edited.

## 3. State on 2026-12-27, to be read again at the start

- `origin/main` is `9bdf633c`; its version is 1.18.0 and the last tag is `v1.18.0`.
- #837 is open and not a draft. Its head is `0c9cb4a6`, on the base `89eb0426`, one commit behind
  `main`, and GitHub reports it as conflicting. The CR's last recorded verdict, VERIFIED, is at the
  earlier head `9160101`.
- `main` has no `feat` commit since `v1.18.0`: #837 brings the only one, which makes the release a minor.
- The CHANGELOG line of CR-651 (`- fix: dragging the start or end grip of a comment on text …`)
  has no reference group.
- `docs/embed/api.d.ts` is the same as at `v1.18.0` on `main`, and #837 does not change it.

## 4. What changes, in order

The way is the procedure's default: the content lands on `main` first, then the heavy run of `main`,
then the version pull request. The way "The version PR on top of a stack" is not used.

### 4.1 Merge #837

1. Rebase its branch on `origin/main`; the conflict in `CHANGELOG.md` `## Unreleased` keeps both
   lines, and `requirements/tiers/log.md` is put back in form. Push with `--force-with-lease`.
2. CI is green and the Verifier's verdict is VERIFIED at the new head.
3. The steering session merges it by rebase (D3).
4. From this merge until the publication, every other merge is held: the queued CRs of batch-16
   (D2) and the open Dependabot pull requests. Only a fix the release itself needs may land.

### 4.2 The heavy run of `main`

Wait for the CI run whose `headSha` is the `main` HEAD that holds #837. Read the result of each job:
`integration (1)` to `(3)`, every `acceptance` shard, `stress (1)`, `stress (2)` and `perf`. A red
`stress` does not turn the run red. A flake is re-run once; red twice is red, and is fixed by a fix
pull request, after which the run of the new HEAD is awaited. The version commit is not made before
this run is green.

### 4.3 The version commit

On a release branch from that `main` HEAD, one commit `chore: version 1.19.0`, without a
`Signed-off-by` trailer:

- **CHANGELOG, CR-651 (D6)**: before the version commit is made, check the line; if the reference is
  still missing, add `CR-651 edge-grip-flicker` in the form of "CHANGELOG line" of
  `.agents/guidelines/pull-request.guidelines.md`. The complete group is expected to be
  `(commit e2099325, CR-651 edge-grip-flicker, PR #760)`, the commit shortened as the script does.
  The edit is part of the version commit, so it needs no pull request of its own.
- **CHANGELOG, safety net**: every `feat` and `fix` commit since `v1.18.0` has its line. `bf60fc12`
  (spaces after a task box) is part of CR-653 and is covered by that CR's line.
- `just bump-version`, which must give 1.19.0. If it gives another version, stop and tell the Chief
  of Staff. It updates `package.json`, `package-lock.json`, `plugin.json`,
  `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and any versioned entry of
  `.github/plugin/marketplace.json`.
- `just changelog-refs`, then the check by hand of each title it prints against its line.
- The heading `## 1.19.0 - <date>` under `## Unreleased`, which stays empty.
- The release folder of section 4.4.

### 4.4 The release folder

`docs/releases-notes/<date>-v1.19.0/` with `release-notes.md`, `tweet.md` and their images, written by
"Release notes", "Images", "Announcement thread" and "Hero image" of the procedure. For this release:

- **Kind**: a feature release. The flowchart thread is the feature highlight. Its limits are said: the
  preview shows such a thread but does not create one yet (it comes from a file written by hand or by
  another tool), and only Mermaid flowcharts take it. Its picture comes from the captures of #837.
- **Performance**: one block, with a table of at most five before and after rows, from the figures of the
  changelog lines and the reports of their CRs. The candidates are CR-661, 663, 668, 684, 685, 686,
  687, 692 and 693. Each figure keeps its condition (real VS Code window, replica, or one step timed
  alone in Node); the method goes in "Details".
- **Lines the user must see**, in the visible part:
  - an HTML file exported before this version must be exported again to be protected (CR-688);
  - a code line of more than 3,000 characters is now plain text, with the other limits of CR-678;
  - a toctree glob pattern with a class starting with `]` now matches no document (CR-666);
  - known issue: some very long lines can still take seconds to render (CR-684, CR-693).
- Every changelog line appears once. The test-only line of CR-694 goes in "For contributors".
- No "Embedding API" section, unless `docs/embed/api.d.ts` has changed by then.
- No docs diagram (D5) and no feature clip: the clips filmed since `v1.18.0` are for the documentation
  only (the owner's answer in CR-664).
- No image shows a user name or a home folder.

### 4.5 The version pull request

- Its body follows `.github/PULL_REQUEST_TEMPLATE.md`, then carries the rendered notes and the rendered
  thread, built with the script of "The version PR body". It says that the owner allowed the merge
  without reviewing the notes first.
- The Copilot plugin candidate is prepared on the release branch:
  `gh workflow run copilot-plugin-candidate.yml --ref <release-branch> -f tag=v1.19.0`. The workflow
  commits the tag pin to the pull request.
- Its promotion must be done before the merge: the static check of the pull request stays red without
  it. Who may start it is open question Q1.
- `just preflight` runs locally on the final head. On Windows it runs the static and security stages
  only. Green CI does not replace it.
- When CI is green, the preflight has passed and the Verifier's verdict is VERIFIED, all at the same
  head, the steering session merges by rebase (D3). Any change of the head starts these checks again.

### 4.6 Publication

Follow step 6 of the procedure: the CI run of the version push, the tag `v1.19.0`, the **Release
VSIX** run (`package`, `publish`, `comment-issues`), the GitHub release, Pages, then both registries,
polled about once a minute for 10 to 15 minutes.

A red job is re-run once with `--failed`, never with "Re-run all jobs". If it fails again, the release
stops and the owner gets the diagnosis. The tag is never moved.

The release is archived with `04-report.md` and `retro.md` in this CR's folder (step 8), including the
summary of `comment-issues` (step 9). The owner is told that the notes are ready to read, with the
release URL and the text of the thread to post (D7). A correction of the notes is then an edit of the
release on GitHub.

The queued CRs of batch-16 resume once both registries serve 1.19.0 (D2), or on the owner's word if
one of them is late.

## 5. Out of scope

- Any other queued CR of batch-16, CR-698 (picking an element of a flowchart) included, and the
  Dependabot pull requests.
- Posting the announcement thread.
- A new feature clip or a docs diagram.
- A change to the release procedure, its workflows or its scripts.
- Product changes, except a fix that a red heavy run makes necessary, in its own pull request.

## 6. Risk

The second merge publishes to both registries, and a published version cannot be taken back: a fault
found later is fixed by a new version. If #837 cannot be made green and verified, the release stops
with a question to the owner; it does not go out without #837.

## Evidence

- **C1**: #837 is merged by rebase; CI was green and the verdict VERIFIED at the exact head merged.
- **C2**: `git log v1.18.0..v1.19.0` holds #837, and no commit of another queued CR of batch-16 or of a
  Dependabot pull request landed after #837.
- **C3**: the heavy run of `main` before the version commit: its id, its `headSha` equal to the parent
  of the version commit, and the green result of each job named in 4.2.
- **C4**: at the head of the version pull request, the version files of 4.3 carry 1.19.0, `## Unreleased` is
  empty under a dated `## 1.19.0` heading, and the commit has no `Signed-off-by` trailer.
- **C5**: at that head, the CHANGELOG line of CR-651 ends with its commit, `CR-651 edge-grip-flicker`
  and `PR #760`.
- **C6**: at that head, every `feat` and `fix` commit since `v1.18.0` is matched to a CHANGELOG line, and
  each reference was compared with its line.
- **C7**: `just release-notes-check` passes on the committed folder at that head, and each question of the
  procedure's "Self-check" is answered yes.
- **C8**: each figure of the notes is traced to a changelog line or a CR's report, with its condition,
  and the four points of "Lines the user must see" are in the visible part.
- **C9**: every image of the folder was opened: it shows the change it stands for, and no user name or
  home folder. The folder holds no clip and no docs diagram.
- **C10**: the rendered notes and thread in the body match the files at the head merged.
- **C11**: at the head merged, the local `just preflight` passed, CI was green, the plugin tag
  `copilot-plugin-v1.19.0` was promoted and accepted, and the verdict was VERIFIED.
- **C12**: the version push: its CI run id with green heavy jobs, and the tag `v1.19.0` on the version
  commit.
- **C13**: the **Release VSIX** run is green; the GitHub release carries the notes, their images, the
  VSIX and `markdown-okf-schema-studio-embed-1.19.0.tgz`.
- **C14**: the check URLs of step 6 answer HTTP 200 for 1.19.0 on the Marketplace and on Open VSX, with
  the minute each was first served.
- **C15**: Pages is deployed from the tag, and version 0.2 of the CFM specification opens on the site.
- **C16**: `04-report.md` holds the tag, the release URL, the run ids and the result of
  `comment-issues`; `retro.md` exists; no agent posted the thread.

## Questions for the Chief of Staff

- **Q1**: may the steering session also start the promotion of the Copilot plugin? The procedure keeps
  this step for the owner, after the owner accepts the exact head, and the version pull request cannot
  pass its static check without it. `02-answers.md` allows the two merges and does not name the
  promotion. Recommended: yes, by the manual dispatch
  `gh workflow run copilot-plugin-candidate.yml --ref <release-branch> -f tag=v1.19.0 -f operation=promote`,
  once the head is verified. Without a yes, the release waits for the owner at this step.

## Amendment (2026-12-31, the user's decisions). It wins over every section above.

- **Content**: `main` plus the pull requests of CR-753 (#914), CR-751 (#913) and CR-734 (#922).
  CR-739 and CR-740 (element comments on Excalidraw and draw.io) go to 1.20.0: the notes and the
  CHANGELOG of 1.19.0 announce nothing of them.
- **Merges and publication (replaces D3 and section 4.1)**: the steering session merges nothing on its
  own. The user gets one merge question for the whole stack once it is ready, then a separate question
  for the publication go. The version pull request is made after the stack is on `main`.
- **Section 3, state**: stale; read it again at the start. #837 has landed. Nothing about "every other
  merge is held" applies before the version pull request.
- **Heavy run**: one full green run on the top of the final stack before the merge question, and the
  run of section 4.2 on the `main` HEAD before the version commit.
- **Section 4.4, content of the notes**: built from the CHANGELOG since `v1.18.0` as it is then, not from
  the lists of 4.4, which predate this batch's later changes. Add the lines of "Release notes to add"
  in `02-answers.md`, and the known issues named in the merged pull requests.
- **Section 5 and evidence C1, C2**: read "the stack above" in place of "#837".
