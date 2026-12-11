# Change Specification: Release the work of batch-14

## 1. Goal

The owner wakes up to the batch-14 stack with one version pull request on top of it: release notes,
announcement thread and version commit, and a green heavy CI run on the top branch. The owner
reviews the notes in that pull request and merges the whole stack by rebase, bottom up. Nobody
interrupts the owner before that is there (`intake/request.md`, `02-answers.md`).

Until the owner merges, the goal is that version pull request ready, with the heavy run green. The
owner's merge does not end the CR: it starts the rest of the procedure, as for every release CR
(section 5.6), each irreversible action waiting for the owner's approval (`02-answers.md`, "Settled
after the spec").

## 2. Procedure

The project's own procedure rules; this specification only fixes what `02-answers.md` settles:

- `.agents/guidelines/release-process.guidelines.md`: "Rules of a release", "The release folder",
  steps 1 to 9 of "The steps of a release" (step 7 is the owner's), "The version PR on top of a
  stack", "The version PR body", "Release notes" (its "Self-check" included), "Announcement
  thread" and "Hero image";
- "How to Release" in `CONTRIBUTING.md`, with its two recovery sections "Recovering from a red
  heavy job" and "Recovery and Release Notes";
- `.agents/guidelines/stacked-prs.guidelines.md` for the stack (`gh stack link`, no auto-merge);
- `.agents/guidelines/pull-request.guidelines.md` and `.github/PULL_REQUEST_TEMPLATE.md` for the
  body, and the commit rules of `.agents/guidelines/git-commit-message.guidelines.md`.

The way is "The version PR on top of a stack", not the default way (stack merged first, heavy run of
`main` HEAD).

## 3. Scope

Everything merged and queued in batch-14 (`02-answers.md`, "Scope"):

- already on `main` since `v1.16.0`: CR-585, 586, 587, 588, 589, 590, 591, 593, 594, 595, 598, 599
  and 608 (CR-592 opened no PR);
- still in the stack at the time of writing: CR-596, 597, 600, 601, 602, 603, 604, 605, 606, 607,
  609 and 610;
- every CR added to batch-14 after this one: the release waits for each, so the version pull
  request sits on top of the last pull request of the batch.

The release starts its version commit only when every pull request below it is ready (CI green,
review done) and the stack's bottom is based on the current `origin/main` HEAD (procedure, "The
version PR on top of a stack", point 1).

## 4. The version

Not asked of the owner (`02-answers.md`). The Release driver picks it from the kind of the changes
("The kind" in "Release notes"), sets it with `just bump-version` (Commitizen, from the commits of
the stack) or `just version X.Y.Z`, and says in the pull request body which version it picked and
why. A difference between its pick and what `just bump-version` computes is said in the body too.
The owner's review and merge of the version pull request is the project's "version agreed with the
owner" (step 1 of "The steps of a release").

The body says plainly that the version was not agreed beforehand: a deviation from step 1 of the
release process, made at the owner's request; the version is a proposal, and only the owner's word
changes it (`02-answers.md`, "Settled after the spec critic", critic 1).

## 5. What changes, area by area

### 5.1 The version commit, on the top branch

On a branch of its own above the top pull request of the batch, in the order of the procedure:

1. `just changelog-refs origin/main --skip-missing` (the stack's commits are not on `main` yet, so
   the stack's own lines ship without their commit item);
2. the version set as in section 4; `scripts/version.py` writes it in `package.json`,
   `package-lock.json`, the three plugin manifests (`plugin.json`, `.claude-plugin/plugin.json`,
   `.codex-plugin/plugin.json`) and the Copilot catalog entry `.github/plugin/marketplace.json`
   (critic 4);
3. the `CHANGELOG.md` heading `## X.Y.Z - <date>` over the lines of `## Unreleased`; the version
   commit only moves lines. A `feat` or `fix` pull request of the batch that landed without its
   line is a gap of that pull request, closed before the version commit as step 2 of the procedure
   says;
4. the release folder `docs/releases-notes/<date>-vX.Y.Z/` (section 5.2);
5. one commit `chore: version X.Y.Z` holding the folder and the version, without a
   `Signed-off-by` trailer.

### 5.2 The release folder

`docs/releases-notes/<date>-vX.Y.Z/`, the date of the pull request:

- `release-notes.md`, written by "Release notes": the kind decided first, the subtitle naming it,
  two to four highlights each with its picture, the smaller changes, the folded sections, every line
  of the version's changelog once. The `<sub>` count is
  `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.16.0..HEAD^` at the
  version commit;
- a performance gain the user can see is a highlight with figures, before and after (a time, a size,
  a count), estimated and said as an estimate if need be, never only a folded line (`02-answers.md`,
  "Procedure"; the owner's earlier notes). A figure is taken from a CR's report (the performance
  CRs of the batch: CR-600 to 604 and 607) only when that report gives a before and an after;
  otherwise it is said to be an estimate, or the change goes without a figure and the body says
  why. The report of CR-592, `docs/performance/2026-12-11-performance-analysis.md`, was measured
  before the fixes and is not a figure of them (critic 7);
- a removal or a change of behaviour the user relies on (for example a setting a repository can no
  longer set, CR-605) gets its `Removed:` or `Changed:` line in the visible part;
- `tweet.md`, the three posts of "Announcement thread";
- the images of the notes and the thread, directly in the folder, built from the Verifier's captures
  of the merged changes, cropped and sized by "Images"; no image shows a user name or a home folder.
  A change with no picture within the bounds is named in the body as
  `no picture for <change>: <why>`;
- the hero image of post 1 is an existing capture (one of those images, or one already under
  `images/readme/`), cropped within the bounds of "Images"; no dedicated showcase scenario is made
  (no fixture `test/visual/fixtures/<NN>-release-<x>-<y>-showcase.md`, no entry in
  `test/visual/releaseShowcaseScenarios.ts` or `README_BY_ID`). It shows no user name and no home
  folder (`02-answers.md`, "Settled after the spec");
- feature clip: if a batch-14 CR made one under `docs/demo-video/clips/<clip>/`, its GIF and MP4
  are copied into the folder, the GIF is the picture of that feature's highlight, and post 1 of
  `tweet.md` carries its `Video: <clip>.mp4` line in place of `Image:` (procedure, step 3,
  "Announcement thread" and "Hero image"; the hero image is still in the folder). If no batch-14 CR
  made one, the release ships without a clip. No new clip is made for this release (`02-answers.md`,
  "Settled after the spec"). If several batch-14 CRs made a clip, the clip of the first highlight is
  taken, the others are named in the body, and the owner may swap it at review (critic 6). The body
  says which: `clip: <clip>, from CR-<n>` (with `other clips: …` when there are more) or
  `clip: none`.

### 5.3 The stack and the version pull request

- The version pull request targets the branch of the top pull request of the batch and is linked
  into the stack with `gh stack link --base main <bottom> … <version PR>`; it is opened as a draft.
- From the dispatch of the heavy run until the release is published, every other merge is held
  (procedure, "The version PR on top of a stack", point 2).
- Its body: the sections of `.github/PULL_REQUEST_TEMPLATE.md`, the picked version and why with
  the statement of section 4 (not agreed beforehand, a proposal, only the owner's word changes it),
  the figures without a before and an after named with why, the
  `no picture for …` lines, the `clip:` line, the issues the release closes, then the rendered notes and the rendered thread, generated with the
  script of "The version PR body" from the files at the pull request head, then the closing line
  `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- The issues the release closes are listed in that body now, as a section "Issues closed by this
  release": one line per issue, `#<n>` with the pull request that closes it, gathered from
  `gh pr view <n> --json closingIssuesReferences` on every pull request of the stack (the batch's
  pull requests already on `main` since `v1.16.0` included) and the `issue:` lines of the batch's
  CRs; `none` when there is none (`02-answers.md`, "Settled after the spec").

### 5.4 The heavy run

- `gh workflow run ci.yml --ref <top-branch> -f heavy=true`, found with
  `gh run list --workflow ci.yml --branch <top-branch> --event workflow_dispatch --limit 3`;
- its `headSha` is the version branch's head; a push to any pull request of the stack starts this
  step again;
- each of `integration (1)`, `integration (2)`, `integration (3)`, every `acceptance` shard,
  `stress (1)`, `stress (2)` and `perf` is read one by one with the `gh run view … --jq` command of
  step 4 (a red `stress` does not turn the run red);
- a flake is re-run once (`gh run rerun <run-id> --failed`); red twice is red. A red job is fixed by
  a fix CR in the stack, or reported to the Chief of Staff with its diagnosis; it is never skipped
  (`02-answers.md`, "The long check").

### 5.5 Ready

Only when that run is green on that head is the version pull request marked ready. The owner
merges the stack with `gh stack merge <version PR> --rebase`.

The owner's remarks on `release-notes.md` or `tweet.md` (review comments in the diff, or direct
edits) are applied in the files; the version commit is amended (without `-s`), the body
regenerated from the files at the new head, the pull request goes back to draft
(`gh pr ready <n> --undo`), the heavy run is dispatched again on the new head as in section 5.4,
and the pull request is marked ready again only when that run is green (procedure, "The version
PR body"; critic 3).

### 5.6 After the owner's merge

The merge starts the rest of the procedure, which the CR runs (`02-answers.md`, "Settled after the
spec"); the grant is none, so each irreversible action the Release driver would take (a recovery
dispatch that publishes, an issue comment) waits for the owner's approval, asked with what it does:

- step 6: the version push's CI run (its heavy jobs and the tagging job, "How to Release" points 5
  and 6 of `CONTRIBUTING.md`), the **Release VSIX** run (`gh run list --workflow release.yml
  --limit 3`, `gh run watch <run-id>`), Pages, then both registries polled about once a minute for
  10 to 15 minutes with the checks of record of step 6 (Marketplace `vspackage` URL and Open VSX API
  URL, HTTP 200), each one's state reported;
- a red heavy job of the version push: the Release driver does not re-run the failed jobs alone,
  because that re-run tags and publishes ("Recovering from a red heavy job" of `CONTRIBUTING.md`);
  it reports the red job with its diagnosis and runs `gh run rerun <run-id> --failed` only on the
  owner's approval (critic 2). A red publication step is recovered as "Recovery and Release Notes"
  of `CONTRIBUTING.md` says, also only on the owner's approval;
- step 7 stays the owner's (only with a clip);
- step 8: `04-report.md` and `retro.md` in this CR's folder: tag, release URL, CI runs (heavy run of
  the top branch, version push, Release VSIX), each registry's state, the clip (name and step 7 as
  the owner reports it, or none), and the issues closed, checked again against the list of the
  version pull request body after the publication; a difference is written there with its cause;
- step 9: the "Released in …" comment drafted for each listed issue, one owner approval for the
  whole list, posted with `gh issue comment` and read back; no issue: the line in `04-report.md`,
  no approval asked.

## 6. Decisions of the grill

- The owner is not interrupted before the stack and the green release pull request are there
  (`02-answers.md`, request of the user).
- The version is the Release driver's pick, explained in the body (section 4).

Settled after the spec critic (`02-answers.md`, 2026-12-12):

- Version: the body says it was not agreed beforehand (a deviation from step 1, at the owner's
  request), that it is a proposal and that only the owner's word changes it (sections 4 and 5.3).
- A red heavy job of the version push is reported with its diagnosis; its re-run, which tags and
  publishes, waits for the owner's approval (section 5.6).
- Owner's remarks: version commit amended, pull request back to draft, heavy run dispatched again
  on the new head, ready again only when it is green (section 5.5).
- Version files: `package.json`, `package-lock.json`, the three plugin manifests and
  `.github/plugin/marketplace.json`, as `scripts/version.py` updates them (sections 5.1 and 8).
- Procedure: steps 1 to 9, step 7 the owner's, and both recovery sections of `CONTRIBUTING.md`
  (section 2).
- Several clips: the clip of the first highlight, the others named in the body, the owner may swap
  it (section 5.2).
- Figures: only from a report with a before and an after; otherwise an estimate said as such, or no
  figure with the reason in the body; CR-592's report is not a figure of the fixes (section 5.2).

Earlier decisions:

- Scope: everything merged and queued in batch-14, the later CRs included, which the release waits
  for (section 3).
- Procedure: the project's own, "The version PR on top of a stack"; notes in `docs/releases-notes/`;
  a performance fix gets a highlight with figures (sections 2 and 5.2).
- Grant: none. The tag and the publications wait for the owner; the Release driver asks for no
  approval before the version pull request is ready (section 7).
- The heavy run on the top branch is green before the version pull request is marked ready; a red
  heavy run is fixed (fix CRs) or reported, never skipped (section 5.4).
- After the owner's merge the CR goes on with the rest of the procedure (version run, both
  registries, `04-report.md`, `retro.md`, issue comments); each irreversible action waits for the
  owner's approval (sections 1 and 5.6).
- Hero image: an existing capture; no dedicated showcase scenario; no user name or home folder
  (section 5.2).
- Feature clip: a clip a batch-14 CR made is reused, otherwise none; no new clip (section 5.2).
- Issues closed: listed now in the version pull request body, checked again in `04-report.md`
  after the publication (sections 5.3 and 5.6).

## 7. Out of scope

- Any merge: the owner merges the stack and the version pull request; no agent merges, auto-merge
  is never enabled, no pull request outside the release is touched.
- Creating the tag or publishing by hand: the tag, the GitHub release, the Marketplace and Open VSX
  publications and Pages come from the CI of the owner's merge; the CR watches them (section 5.6)
  and acts on them only on the owner's approval (floor 6).
- A dedicated hero-image scenario and a new feature clip.
- Posting the announcement thread and step 7 of the procedure (the owner's).
- Changes to product code: a fix needed by the heavy run is a fix CR of its own in the stack, not a
  commit of the version branch.

## 8. Evidence

At the head of the version branch:

- `just release-notes-check` passes on the committed folder (it reads the shipped
  `docs/releases-notes/<date>-vX.Y.Z/` at that head, not a copy);
- `just check` passes (it fails without valid notes);
- `just preflight` passes (on Windows the static and security stages; CI runs the others);
- `git log -1 --format=%B` shows `chore: version X.Y.Z` with no `Signed-off-by` trailer, and
  `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, every plugin entry of `.github/plugin/marketplace.json` and the
  `CHANGELOG.md` heading carry the same `X.Y.Z`;
- the body holds the statement that the version was not agreed beforehand and is a proposal;
- every figure of the notes is either a before and an after from a CR's report, or said to be an
  estimate; a change without a figure is named in the body with why;
- after any owner remark: the heavy run's `headSha` is the amended head, and the pull request was
  back to draft until that run was green;
- `git merge-base --is-ancestor origin/main <bottom branch>` succeeds;
- the heavy run's id, its `headSha` equal to the version branch's head, and the conclusion of each
  job listed in section 5.4, written in the CR's folder;
- the answers of the "Self-check" of "Release notes", all yes, written in the CR's folder;
- the pull request body matches the files at the head: regenerating it with the script of "The
  version PR body" gives the same text;
- the version pull request is in the stack (`gh api repos/gsemet/markdown-okf-schema-studio/stacks`) and is ready;
- the hero image and every image of the folder show no user name and no home folder; the diff of
  the version branch adds no file under `test/visual/` and none under `docs/demo-video/clips/`;
- the `clip:` line of the body matches the folder: with a clip, its GIF and MP4 are in the folder
  and identical to `docs/demo-video/clips/<clip>/` at that head; with none, the folder holds no
  `.mp4`;
- the body's "Issues closed by this release" equals the union of the
  `gh pr view <n> --json closingIssuesReferences` of the batch's pull requests and the `issue:`
  lines of its CRs.

After the owner's merge:

- the version push's run id, the tag `vX.Y.Z` on the tested commit, the Release VSIX run id and
  conclusion, and each registry's HTTP 200 (or its state after 15 minutes), in `04-report.md`;
- `04-report.md` lists the issues closed, checked against the body's list, and `retro.md` exists,
  both in this CR's folder;
- a red heavy job of the version push, if any: its diagnosis and the owner's approval before its
  re-run, in `04-report.md`;
- each issue comment is read back with `gh issue view <n> --comments`, posted only after the
  owner's approval of the list.

## 9. Open questions for the Chief of Staff

None: the four questions of the first version are settled in `02-answers.md`, "Settled after the
spec (2026-12-12)", and the seven points of the spec critic in "Settled after the spec critic
(2026-12-12)".
