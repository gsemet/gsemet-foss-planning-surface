# Change Specification: Release 1.18.0, the work of batch-15

## 1. Goal

The owner wakes up to the batch-15 stack with one version pull request for 1.18.0 on top of it:
release notes, announcement thread, version commit, and a green heavy CI run on the top branch.
The owner reviews the notes in that pull request and merges the whole stack by rebase, bottom up
(`intake/request.md`, `01-intent.md`, `02-answers.md` answer 1).

Until the owner merges, the goal is that version pull request ready, with the heavy run green. The
owner's merge does not end the CR: it starts the rest of the procedure (section 5.6), each
irreversible action (tag, publication, re-run that tags, issue comment) waiting for the owner's
approval (`02-answers.md` answer 7).

## 2. Procedure

The project's own procedure rules; this specification only fixes what `02-answers.md` settles
(answer 6):

- `.agents/guidelines/release-process.guidelines.md`: "Rules of a release", "The release folder",
  steps 1 to 9 of "The steps of a release" (step 7 is the owner's), "The version PR on top of a
  stack", "The version PR body", "Release notes" (its "The kind", "Embedding API", "Images" and
  "Self-check" included), "Announcement thread" and "Hero image";
- "How to Release" in `CONTRIBUTING.md`, with its two recovery sections "Recovering from a red
  heavy job" and "Recovery and Release Notes";
- `.agents/guidelines/stacked-prs.guidelines.md` for the stack (`gh stack link`, no auto-merge);
- `.agents/guidelines/pull-request.guidelines.md` and `.github/PULL_REQUEST_TEMPLATE.md` for the
  body, and the commit rules of `.agents/guidelines/git-commit-message.guidelines.md`.

The way is "The version PR on top of a stack", not the default way (stack merged first, heavy run
of `main` HEAD).

## 3. Scope

Everything merged in batch-15 since `v1.17.0`, and the queued CRs that are ready in the morning
(`02-answers.md` answers 3 and 4):

- already on `main` since `v1.17.0` at the time of writing: CR-612, 613, 614, 615, 616, 617, 618,
  619, 620, 621, 622, 623, 624, 625, 626, 627, 630, 631, 632, 634 and 635;
- queued for the stack: CR-633, 637, 629, 638, 636 (brought back from `3-ready`), 628 (the pruning
  campaign), and the two inbox items `gfm-gaps-follow-up` (the follow-up of CR-635) and
  `stale-record-after-comment-change` (the stale data-line record fix).

A queued CR that is not ready in the morning (pull request not green, or review not done) leaves
the stack for the next batch, and the release goes with what is green (answer 4). The running
Chief of Staff session steers the night and says which CRs leave the stack (answer 5); the Release
driver starts the version commit on the stack as it then stands, and does not wait for a CR the
Chief of Staff has taken out. The version pull request body names every CR left out, as
`left out: CR-<n> <title>, for the next batch`, or `left out: none`.

The release starts its version commit only when every pull request below it is ready (CI green,
review done) and the stack's bottom is based on the current `origin/main` HEAD (procedure, "The
version PR on top of a stack", point 1).

## 4. The version

1.18.0, agreed by the owner (answer 2): a minor version, with no break. It is set with
`just version 1.18.0`. The body says why it is minor, in the terms of "The kind" of "Release
notes": new behaviour without a break (the Collaborative Flavored Markdown specification, the GFM
gaps closed, the palette buttons, the performance work). If `just bump-version` (Commitizen, from
the commits of the stack) would compute another version, the body says so and keeps 1.18.0; a
commit of the stack that carries a break is a stop reported to the Chief of Staff, not a change of
version.

## 5. What changes, area by area

### 5.1 The version commit, on the top branch

On a branch of its own above the top pull request of the stack, in the order of the procedure:

1. `just changelog-refs origin/main --skip-missing` (the stack's commits are not on `main` yet, so
   the stack's own lines ship without their commit item);
2. `just version 1.18.0`; `scripts/version.py` writes it in `package.json`, `package-lock.json`,
   the three plugin manifests (`plugin.json`, `.claude-plugin/plugin.json`,
   `.codex-plugin/plugin.json`) and every plugin entry of the Copilot catalog
   `.github/plugin/marketplace.json`;
3. the `CHANGELOG.md` heading `## 1.18.0 - <date>` over the lines of `## Unreleased`; the version
   commit only moves lines. A `feat`, `fix` or `perf` pull request of the batch that landed
   without its line is a gap of that pull request, closed before the version commit as step 2 of
   the procedure says;
4. the release folder `docs/releases-notes/<date>-v1.18.0/` (section 5.2);
5. one commit `chore: version 1.18.0` holding the folder and the version, without a
   `Signed-off-by` trailer.

### 5.2 The release folder

`docs/releases-notes/<date>-v1.18.0/`, the date of the pull request:

- `release-notes.md`, written by "Release notes": the kind decided first (minor), the subtitle
  naming it, two to four highlights each with its picture, the smaller changes, the folded
  sections, every line of the version's changelog once. The `<sub>` count is
  `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.17.0..HEAD^` at the
  version commit;
- performance: a performance gain the user can see is a highlight with figures, before and after
  (a time, a size, a count), never only a folded line (answer 6). A figure is taken only from a
  report that gives a before and an after: the reports and pull request bodies of the performance
  CRs of the batch (CR-613, 614, 617, 619, 632, and 633 and 636 if they stay in the stack). A gain
  whose report has no before and after goes without a figure, and the body names it with why, as
  `no figure for <change>: <why>`. No figure is estimated or computed by the Release driver. The
  report `docs/performance/2026-12-11-performance-analysis.md` was measured before the batch-14
  fixes and is not a figure of batch-15;
- the CFM specification (CR-634) is published on the project site at `cfm/`: the notes link to
  that page as Pages will serve it after the release;
- a change of behaviour the user relies on gets its `Changed:` line in the visible part, at least
  the two the changelog names for the GFM gaps (`www.example.com` now opens as
  `http://www.example.com`; a written `<style>` or `<script>` now shows as text), and any other a
  CR of the stack adds;
- "Embedding API": `docs/embed/api.d.ts` does not differ from `v1.17.0` at the time of writing, so
  no such section is needed; if a CR of the stack changes it, the notes get the section the
  procedure asks for (`scripts/release_notes.py --check` decides);
- `tweet.md`, the three posts of "Announcement thread";
- the images of the notes and the thread, directly in the folder, built from the Verifier's
  captures of the merged changes or existing captures under `images/readme/`, cropped and sized by
  "Images"; no image shows a user name or a home folder. A change with no picture within the
  bounds is named in the body as `no picture for <change>: <why>`;
- the hero image of post 1 (answer 9): an existing capture (one of those images, or one already
  under `images/readme/`), or the CFM page's social card, which the site build writes as `og/cfm.png`
  (1200 x 630, CR-634); no new card is made for this release. It is cropped within the bounds of
  "Images". No dedicated showcase scenario is made (no fixture
  `test/visual/fixtures/<NN>-release-1-18-showcase.md`, no entry in
  `test/visual/releaseShowcaseScenarios.ts` or `README_BY_ID`). It shows no user name and no home
  folder;
- feature clip (answer 9): if a batch-15 CR of the stack made one under
  `docs/demo-video/clips/<clip>/`, its GIF and MP4 are copied into the folder, the GIF is the
  picture of that feature's highlight, and post 1 of `tweet.md` carries its `Video: <clip>.mp4`
  line in place of `Image:` (the hero image is still in the folder). None was added since
  `v1.17.0` at the time of writing. If none, the release ships without a clip; no new clip is
  made. If several, the clip of the first highlight is taken, the others are named in the body,
  and the owner may swap it at review. The body says which: `clip: <clip>, from CR-<n>` (with
  `other clips: …` when there are more) or `clip: none`.

### 5.3 The stack and the version pull request

- The version pull request targets the branch of the top pull request of the stack and is linked
  into the stack with `gh stack link --base main <bottom> … <version PR>`; it is opened as a
  draft.
- From the dispatch of the heavy run until the release is published, every other merge is held
  (procedure, "The version PR on top of a stack", point 2).
- Its body: the sections of `.github/PULL_REQUEST_TEMPLATE.md`; the version 1.18.0, agreed with
  the owner, and why it is minor (section 4); the `left out:` lines (section 3); the
  `no figure for …` and `no picture for …` lines; the `clip:` line; the section "Issues closed by
  this release"; then the rendered notes and the rendered thread, generated with the script of
  "The version PR body" from the files at the pull request head; then the closing line
  `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- "Issues closed by this release" (answer 10): one line per issue, `#<n>` with the pull request
  that closes it, gathered from `gh pr view <n> --json closingIssuesReferences` on every pull
  request of the stack and on the batch's pull requests already on `main` since `v1.17.0`, and from
  the `issue:` lines of the batch's CRs; `none` when there is none. A CR left out of the stack
  brings no issue to the list.

### 5.4 The heavy run

- `gh workflow run ci.yml --ref <top-branch> -f heavy=true`, found with
  `gh run list --workflow ci.yml --branch <top-branch> --event workflow_dispatch --limit 3`;
- its `headSha` is the version branch's head; a push to any pull request of the stack, a CR taken
  out of the stack included, starts this step again;
- each of `integration (1)`, `integration (2)`, `integration (3)`, every `acceptance` shard,
  `stress (1)`, `stress (2)` and `perf` is read one by one with the `gh run view … --jq` command of
  step 4 (a red `stress` does not turn the run red);
- a flake is re-run once (`gh run rerun <run-id> --failed`); red twice is red. A red job is fixed
  by a fix CR in the stack, or reported to the Chief of Staff with its diagnosis; it is never
  skipped (answer 8).

### 5.5 Ready

Only when that run is green on that head is the version pull request marked ready (answer 8). The
owner merges the stack with `gh stack merge <version PR> --rebase`.

The owner's remarks on `release-notes.md` or `tweet.md` (review comments in the diff, or direct
edits) are applied in the files; the version commit is amended (without `-s`), the body
regenerated from the files at the new head, the pull request goes back to draft
(`gh pr ready <n> --undo`), the heavy run is dispatched again on the new head as in section 5.4,
and the pull request is marked ready again only when that run is green (answer 8).

### 5.6 After the owner's merge

The merge starts the rest of the procedure, which the CR runs; the grant is none (answer 7), so
each irreversible action the Release driver would take (a re-run that tags and publishes, a
recovery dispatch that publishes, an issue comment) waits for the owner's approval, asked with
what it does:

- step 6: the version push's CI run (its heavy jobs and the tagging job, "How to Release" points
  5 and 6 of `CONTRIBUTING.md`), the **Release VSIX** run (`gh run list --workflow release.yml
  --limit 3`, `gh run watch <run-id>`), Pages (the CFM page at `cfm/` included), then both
  registries polled about once a minute for 10 to 15 minutes with the checks of record of step 6
  (Marketplace `vspackage` URL and Open VSX API URL, HTTP 200), each one's state reported;
- a red heavy job of the version push: the Release driver does not re-run the failed jobs alone,
  because that re-run tags and publishes ("Recovering from a red heavy job" of `CONTRIBUTING.md`);
  it reports the red job with its diagnosis and runs `gh run rerun <run-id> --failed` only on the
  owner's approval (answer 7). A red publication step is recovered as "Recovery and Release Notes"
  of `CONTRIBUTING.md` says, also only on the owner's approval;
- step 7 stays the owner's (only with a clip);
- step 8: `04-report.md` and `retro.md` in this CR's folder: tag, release URL, CI runs (heavy run
  of the top branch, version push, Release VSIX), each registry's state, the clip (name and step 7
  as the owner reports it, or none), the CRs left out, and the issues closed, checked again
  against the list of the version pull request body after the publication; a difference is
  written there with its cause;
- step 9: the "Released in 1.18.0" comment drafted for each listed issue, one owner approval for
  the whole list, posted with `gh issue comment` and read back; no issue: the line in
  `04-report.md`, no approval asked.

## 6. Decisions of the grill

From the owner (2026-12-17, `02-answers.md` answers 1 to 5):

1. A release CR on top of the batch-15 stack, ready in the morning (sections 1 and 5.3).
2. Version 1.18.0, minor, no break, agreed now; the body still says why it is minor (section 4).
3. Scope: everything merged in batch-15 since `v1.17.0`, plus the GFM gaps follow-up, 629, 637,
   638, 636, the stale data-line record fix and 628 (section 3).
4. A CR not ready in the morning leaves the stack for the next batch; the release goes with what
   is green; the body names what was left out (sections 3 and 5.3).
5. The running Chief of Staff session steers the night (section 3).

Settled by the Griller, as for the batch-14 release (CR-611, answers 6 to 10):

6. Procedure: the project's own, "The version PR on top of a stack"; notes in
   `docs/releases-notes/`; a performance fix gets a highlight with figures, taken only from a
   report with a before and an after (sections 2 and 5.2).
7. Grant: none; the tag and the publications wait for the owner; a red heavy job of the version
   push is reported with its diagnosis and re-run only on the owner's approval (sections 5.6 and
   7).
8. The heavy run on the top branch is green before the version pull request is marked ready;
   after the owner's remarks it goes back to draft and is marked ready again only on a new green
   heavy run (sections 5.4 and 5.5).
9. Hero image: an existing capture, or the CFM page's social card; no image shows a user name or a
   home folder; feature clip: one a batch-15 CR made, else none (section 5.2).
10. Issues closed by the release are listed in the body from the stack's closing references
    (section 5.3), checked again after the publication (section 5.6).

Carried from CR-611's critic-settled points, which `02-answers.md` reuses ("same shape as CR-611,
whose critic pass is reused"): the version files `scripts/version.py` updates (section 5.1); steps
1 to 9 with step 7 the owner's, and both recovery sections of `CONTRIBUTING.md` (section 2); the
clip of the first highlight when several exist (section 5.2); the owner's remarks handled by
amend, draft and a new heavy run (section 5.5). CR-611's statement that the version "was not agreed
beforehand" does not apply: 1.18.0 is agreed (answer 2). CR-611's "estimate said as such" does not
apply either: answer 6 takes figures only from a report with a before and an after.

## 7. Out of scope

- Any merge: the owner merges the stack and the version pull request; no agent merges, auto-merge
  is never enabled, no pull request outside the release is touched.
- Deciding which queued CR leaves the stack: the Chief of Staff's (section 3).
- Creating the tag or publishing by hand: the tag, the GitHub release, the Marketplace and Open VSX
  publications and Pages come from the CI of the owner's merge; the CR watches them (section 5.6)
  and acts on them only on the owner's approval (floor 6).
- A dedicated hero-image scenario, a new social card and a new feature clip.
- Posting the announcement thread and step 7 of the procedure (the owner's).
- Changes to product code: a fix needed by the heavy run is a fix CR of its own in the stack, not
  a commit of the version branch.

## 8. Evidence

Written in this CR's `work/` folder unless said otherwise. At the head of the version branch:

- `just release-notes-check` passes on the committed folder (it reads the shipped
  `docs/releases-notes/<date>-v1.18.0/` at that head, not a copy);
- `just check` passes (it fails without valid notes);
- `just preflight` passes (on Windows the static and security stages; CI runs the others);
- `git log -1 --format=%B` shows `chore: version 1.18.0` with no `Signed-off-by` trailer, and
  `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, every plugin entry of `.github/plugin/marketplace.json` and the
  `CHANGELOG.md` heading carry `1.18.0`;
- the body says the version is 1.18.0, agreed with the owner, and why it is minor;
- the body's `left out:` lines match the stack: every CR of section 3 is either a pull request of
  the stack (or already on `main`) or named as left out;
- every figure of the notes is a before and an after from a CR's report or pull request body,
  cited in `work/self-check.md`; a performance change without a figure is named in the body with
  why;
- `git merge-base --is-ancestor origin/main <bottom branch>` succeeds;
- the heavy run's id, its `headSha` equal to the version branch's head, and the conclusion of
  each job listed in section 5.4, in `work/heavy-run.md`;
- after any owner remark: the heavy run's `headSha` is the amended head, and the pull request was
  back to draft until that run was green;
- the answers of the "Self-check" of "Release notes", all yes, in `work/self-check.md`;
- the pull request body matches the files at the head: regenerating it with the script of "The
  version PR body" gives the same text;
- the version pull request is in the stack
  (`gh api repos/gsemet/markdown-okf-schema-studio/stacks`) and is ready;
- the hero image and every image of the folder show no user name and no home folder; the diff of
  the version branch adds no file under `test/visual/` and none under `docs/demo-video/clips/`;
- the `clip:` line of the body matches the folder: with a clip, its GIF and MP4 are in the folder
  and identical to `docs/demo-video/clips/<clip>/` at that head; with none, the folder holds no
  `.mp4`;
- the body's "Issues closed by this release" equals the union of the
  `gh pr view <n> --json closingIssuesReferences` of the batch's pull requests (stack and already
  merged since `v1.17.0`) and the `issue:` lines of its CRs in the release.

After the owner's merge:

- the version push's run id, the tag `v1.18.0` on the tested commit, the Release VSIX run id and
  conclusion, the Pages run, and each registry's HTTP 200 (or its state after 15 minutes), in
  `04-report.md`;
- `04-report.md` lists the CRs left out and the issues closed, checked against the body's list,
  and `retro.md` exists, both in this CR's folder;
- a red heavy job of the version push, if any: its diagnosis and the owner's approval before its
  re-run, in `04-report.md`;
- each issue comment is read back with `gh issue view <n> --comments`, posted only after the
  owner's approval of the list.

## 9. Open questions for the Chief of Staff

None. The version, the scope, what happens to a CR not ready in the morning and who steers the
night are the owner's answers 1 to 5; the procedure, grant, heavy run, hero image, clip and issues
are settled in answers 6 to 10, with CR-611's critic-settled points.
