# Change Specification: Release v1.14.0

## 1. Goal

Publish version 1.14.0 of the extension: everything on `main` since v1.13.0 reaches the users through
the VS Code Marketplace and Open VSX, with release notes on GitHub and an announcement thread the
owner posts. The release runs by the project's own procedure; this specification fixes only what is
settled in `02-answers.md` and what the Release driver checks.

The procedure, which rules wherever this text is silent:

- `.agents/guidelines/release-process.guidelines.md` (rules, release folder, steps 1 to 9, "The
  version PR body", "Release notes" with its "Self-check", "Announcement thread", "Hero image");
- `CONTRIBUTING.md`, "How to Release", "Recovering from a red heavy job" and "Recovery and Release
  Notes";
- `.agents/guidelines/ci.guidelines.md` rules 12 to 14 and "Recovering from a red heavy job on a
  release push";
- `.agents/guidelines/pull-request.guidelines.md` ("CHANGELOG line", "Draft until mergeable",
  "Merging");
- `.agents/constitution.md` section 4 (linear history, `--force-with-lease`, preflight).

## 2. Settled (02-answers.md)

| Answer | What it fixes here |
| --- | --- |
| A1, "Tout est mergé. On va faire une release." | The procedure's default way: the version PR is based on `main`, a stack of one. No CR is under it. |
| A2, v1.14.0 | The version. The Driver never changes it (section 4 says what it reports instead). |
| A3, no docs diagram | No docs diagram in `release-notes.md`. |
| A4, "auto" | The steering session merges the version PR and runs the steps the procedure asks a go for, this release only. The thread is drafted, never posted, by an agent. |
| A5, the long check | The heavy run of procedure step 4 on the exact `main` HEAD is the one long check before the version commit. No heavy dispatch on the version branch, no other long gate. The version push's own heavy run (CI rule 14) stays the final gate, as the procedure says. |

## 3. Facts at the time of writing (2026-12-02)

- `origin/main` HEAD `635af780` (merge of PR #588); last tag `v1.13.0` (`b9b29c5a`, 2026-11-27);
  `package.json` 1.13.0. 48 commits in `v1.13.0..origin/main`, without merges and without
  `chore: version` commits.
- Version files that `just bump-version` / `just version` write (`scripts/version.py`):
  `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json` (new since v1.13.0) and `.github/plugin/marketplace.json`.
- `CHANGELOG.md` `## Unreleased` holds 10 lines. Each was checked against the forge: every PR it
  names exists, was merged after v1.13.0 and carries the commit the line describes.

  | Line (short) | References in the line | PR checked |
  | --- | --- | --- |
  | Code block caption shown once | CR-537 deps1202, PR #588 | #588 holds `fix(render): show a code block caption given as an inline option once` |
  | Site pages retouched | CR-531 site, PR #563 | #563 |
  | Mermaid, PlantUML, chart files | CR-528 diagram-align, PR #573, issue #557 | #573 |
  | Excalidraw drawn natively | CR-527 diagrams-native, PR #561, issue #557 | #561 |
  | Scroll kept after a height change | CR-532 scroll-after-layout, PR #564 | #564 |
  | draw.io drawn natively | CR-535 drawio-rendering, PR #570, issue #557 | #570 (closes #557) |
  | PlantUML `!include` from the file | CR-526 include-fix, PR #560, issue #557 | #560 |
  | Videos page, README GIFs | CR-522 pages-video-gallery, PR #555 | #555 |
  | No source section under a drawn figure | CR-521 remove-diagram-source-disclosure, PR #553 | #553 |
  | Charts and diagrams in theme colours | CR-536 chart-theme, PR #567 | #567 |

  Every `feat` and `fix` commit since v1.13.0 is covered by one of these lines (the four `fix`
  commits of PR #553 by the CR-521 line). The other PRs since v1.13.0 are `ci`, `build`, `docs`
  or `test` only and add no line: #554, #559, #562, #565 (security scan, closes #556), #566
  (Dependabot), #571, #576.
- Issues the release closes: #556 (by PR #565) and #557 (by PR #570). Both are already closed.
- CI run of `main` HEAD: [46893033237](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46893033237)
  on `635af780`, attempt 1. `integration (1)`, `integration (2)`, `acceptance (trust-security)` (the
  only acceptance shard), `stress (1)` and `stress (2)` are `success`. `visual` (part 1) is
  `failure`, so `checks` is `failure`: `test/page/readerScrollInChromium.test.ts` failed with
  "the key reached the page after the hold started" (the scroll test of CR-532, green on the three
  previous `main` runs). See Q1.
- Repository settings read with `gh api`: Dependabot security updates, secret scanning and secret
  scanning push protection are `enabled`; private vulnerability reporting is `enabled: false`.
  `VSCE_PAT` is still in the `release` environment.
- No feature clip was added since v1.13.0 (`docs/demo-video/clips/` gained no folder): no clip, no
  `Video:` line, no step 7.
- Known: `npm run test:integration` and `npm run test:acceptance` fail locally on the author's
  Windows machine, on `main` too (inbox item `local-integration-acceptance-fail-on-windows`).
  `just preflight` on Windows runs the static stage only; the heavy run of `main` HEAD is the
  real-window proof.

## 4. The version against the content

The Driver decides the kind before writing a line ("The kind" of the guideline) and checks it
against v1.14.0:

- `feat` commits since v1.13.0: `c12af7dc`, `32333607` (common renderer, Excalidraw), `e5aeec83`
  (draw.io), `eb022a66` (diagram files), `c2914386` (theme colours), `1dede756` (source only when a
  figure fails), `fbcf825e` (videos page). No commit has `!` before its colon or a
  `BREAKING CHANGE:` footer (the Driver re-checks with
  `git log --format='%h %s%n%b' v1.13.0..origin/main | grep -E '^[0-9a-f]+ [a-z]+(\(.+\))?!:|BREAKING CHANGE'`).
- So the kind is **feature**, with fixes; Commitizen computes a minor bump, 1.14.0. **v1.14.0
  fits.** The Driver checks that `just bump-version` writes 1.14.0; a different number is reported
  in the hand-back and `just version 1.14.0` sets the agreed one.
- Bad news to carry: since this release a Mermaid or PlantUML diagram or a chart that draws has no
  source section under it any more (the CR-521 line; charts already lost theirs in 1.13.0). It gets
  a `Removed:` line in the visible part, one sentence, with what the user does instead (the source
  is in the text editor and in edit mode). It is not "breaking" in the guideline's sense: no
  document stops rendering and nothing must be done. If the Driver judges otherwise, the version
  PR body says the version is probably wrong and why; the version is not changed.

## 5. What the Release driver does, step by step

### 5.0 Before starting

- The Chief of Staff's `report.md` (latest batch-11 Progress report) and `conversation.md` (chosen
  excerpts) are in this CR's folder. Missing: hand back `blocked` naming the file; no notes are
  drafted without them (no fallback).
- Work in a worktree of the repository at `origin/main`, on the CR's branch
  (`chantier/batch-11/<cr>`), after `just dev` (`.agents/guidelines/local-worktree.guidelines.md`).
- From now until the release is published, every other merge on `main` is held (procedure step 2),
  Dependabot PRs included.

### 5.1 Procedure step 2: the changelog

- Re-run the safety net: `git fetch origin --tags`, then
  `git log --format='%h %s' v1.13.0..origin/main | grep -E '^\S+ (feat|fix)'`; each commit is covered by
  a line of `## Unreleased`.
- For each line, check its PR number against the forge (`gh pr view <n> --json commits`): the PR
  holds the commit that the line describes. Section 3's table is the state on 2026-12-02; the
  Driver re-checks it at its own start, and again if `main` moved.

### 5.2 Procedure step 4: the heavy run of `main` HEAD

- `gh run list --workflow ci.yml --branch main --limit 3`; the run's `headSha` equals
  `git rev-parse origin/main`; read each job with the `gh run view <run-id> --json jobs --jq ...`
  command of step 4: `integration (1)`, `integration (2)`, every `acceptance (...)` shard,
  `stress (1)`, `stress (2)`, each `success` (a red `stress` does not turn the run red: read it).
- The state on 2026-12-02 is in section 3: those jobs are green, `visual` and `checks` are red.
  What the Driver does with the red `visual` is Q1.
- A flake: `gh run rerun <run-id> --failed` once; red again is red (section 8).
- The version commit is made only after this. The Driver dispatches no heavy run on the version
  branch (A5).

### 5.3 Procedure step 3: notes and thread

In `docs/releases-notes/<date>-v1.14.0/` (`<date>` the day the version PR is opened):

- `release-notes.md`, drafted from `CHANGELOG.md` `## Unreleased` and the batch-11 reports
  (`report.md`, `conversation.md` in this CR's folder; the CRs' `delivery.md` and Verifier
  evidence under `changes/4-batch/3-done/`), by "Release notes" of the guideline:
  - title `<h1 align="center">Markdown OKF-Schema Studio 1.14.0</h1>` (the full version; 1.13.0
    used "1.13", which self-check 2 rejects);
  - subtitle naming the feature kind in its first words, at most 16 words;
  - `<sub>` line `N changes since 1.13.0 · VS Code 1.95 or later · MIT`, N from
    `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.13.0..origin/main`
    at the version commit's parent (48 on `635af780`);
  - the links line with `blob/v1.14.0/CHANGELOG.md`;
  - two to four highlights chosen by what the user gains. Candidates: Excalidraw and draw.io drawn
    natively in the preview (the answer to issue #557), Mermaid, PlantUML and chart files drawn like
    any diagram, charts and diagrams in the theme's colours;
  - the `Removed:` line of section 4 in the visible part;
  - the smaller changes and the folded sections (`🐞 All fixes`, `🔎 Details`, `🛠 For
    contributors`): the three fixes start "Fixed:"; the CI, security scan, okf-schema 0.19.0,
    dependency and site changes go to "For contributors" when the reports give them a line a
    contributor needs;
  - every one of the 10 changelog lines appears exactly once; no CR, PR, issue or requirement
    number; no docs diagram (A3).
- `tweet.md`: three posts by "Announcement thread". Post 1 in the first person, from a concrete
  moment with a coding agent (`conversation.md` is the source), at most three changes, with an
  `Image:` line (no clip, so no `Video:` line). Post 2 the release URL
  `https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.0`. Post 3 the
  Marketplace and Open VSX links. At most two emoji in the thread.
- The "Self-check" of "Release notes", ten questions answered yes or no, every "no" fixed, before
  the PR is opened and again before each regeneration of its body. The answers go in the version
  PR body (under "Test plan").

### 5.4 Procedure step 5: the version commit and the version PR

On the CR's branch, based on the `origin/main` whose heavy run was read in 5.2:

1. `just bump-version` (or `just version 1.14.0`, section 4);
2. `just changelog-refs` (base `origin/main`; every commit is on `main`, so no `--skip-missing`);
3. the heading `## 1.14.0 - <date>` right under `## Unreleased`, which stays empty;
4. the notes folder added; one commit `chore: version 1.14.0`, amended without `-s` (no
   `Signed-off-by`);
5. `just release-notes-check`, then `just preflight` (the static stage on Windows); both pass at the
   head;
6. push, `gh pr create --draft`, title `chore: version 1.14.0`, body per
   `.github/PULL_REQUEST_TEMPLATE.md` and "The version PR body" of the guideline (rendered notes
   and thread, image links on `media.githubusercontent.com` at the head SHA), plus:
   - "Owner actions": the repository settings still off when the PR is opened, re-read with
     `gh api repos/gsemet/markdown-okf-schema-studio --jq .security_and_analysis` and
     `gh api repos/gsemet/markdown-okf-schema-studio/private-vulnerability-reporting` (on
     2026-12-02: private vulnerability reporting, which the report link of `SECURITY.md` needs);
     and the deletion of `VSCE_PAT` from the `release` environment once a release published with
     `--oidc` has succeeded (guideline step 6);
   - one `no picture for <change>: <why>` line per visible change without a picture;
   - "Autonomous decisions" (the highlights chosen, the hero image, the before | after tool);
   - "Internal references" last, before the attribution line;
7. the PR recorded in chantier (`ship`) before the hand-back (the v1.13.0 retro: a `ready` without
   a recorded PR showed the release as merged);
8. `gh pr ready <n>` once the PR checks have all **completed** green at the head, the Verifier's
   verdict at that head is `Verdict: VERIFIED`, and the head contains `origin/main`; then hand back
   `ready`.

## 6. Images

Each picture follows "Images" of the guideline: one per visible change, cropped to the changed
element, 900 to 1200 px wide and at most 600 px high, alt text as the caption, in the notes folder,
linked by file name, stored in Git LFS. No image shows a username or the home folder.

| Highlight candidate | Source of the picture |
| --- | --- |
| Excalidraw drawn natively | visual scenario `diagrams/v23-excalidraw-cream-900` (dark `v24`) |
| draw.io drawn natively | visual scenario `diagrams/v31-drawio-cream-900` (dark `v32`) |
| Mermaid, PlantUML and chart files | visual scenario `diagrams/v35-diagram-files-cream-900` (dark `v36`) |
| Theme colours | before / after: scenarios `diagrams/v27-chart-theme-light-900` and `v28-chart-theme-dark-900` after; the before is the same fixture rendered by v1.13.0 |

- The after captures come from the visual artifacts of the CI run of `main` HEAD
  (`e2e-visual-attempt-<n>`, `e2e-visual-2-attempt-<n>`, `gh run download <run-id>`), so they show
  the shipped code. The Verifier evidence of the CRs is a second source:
  `changes/4-batch/3-done/527-excalidraw-drawio-rendering/work/verifier/evidence/v23-excalidraw-cream-900.png`,
  `535-drawio-rendering/work/verifier/evidence/head5fe4ab7/after-v31-drawio-cream-900.png`,
  `528-align-diagram-integration/work/verifier/evidence/v35-diagram-files-cream-900.png`.
- The theme colours replace a visible behaviour, so their picture is one joined before | after
  image, both halves cropped to the same region at the same scale. The before is the chart-theme
  fixture (`test/visual/chartThemeScenarios.ts`) rendered on a detached worktree of `v1.13.0`; no
  file of that worktree is committed. If no before can be rendered within the bounds, the body
  names `no picture for the theme colours: <why>`.
- The three fixes are lines, not highlights, so they carry no picture.
- Hero image: recommended for a minor release, not required; post 1 takes the first highlight's
  picture or a dedicated showcase scenario, as the Driver judges by "Hero image", and names the
  choice under "Autonomous decisions". A dedicated scenario is a change under `test/visual/` in the
  version commit and must pass the PR's visual job.
- No docs diagram (A3), no clip.

## 7. Irreversible steps and who runs them

| Step | Who | When |
| --- | --- | --- |
| Merge of the version PR, by rebase (the repository's only method) | The steering session, under the owner's "auto" (A4). Never auto-merge. | The PR is ready (5.4 step 8): all PR checks completed green at the head, `Verdict: VERIFIED` at that head, the head contains `origin/main`, nothing else merged since the heavy run of 5.2. |
| Tag `v1.14.0` | CI, job `tag-release` of the version push, only when `checks`, `integration`, `acceptance` and `stress` succeed (CI rule 14) | Automatic after the merge. No agent runs `git tag`, pushes a tag or moves one. |
| GitHub release, Marketplace, Open VSX | The **Release VSIX** run (`release.yml`) that CI dispatches | Automatic. No agent runs `gh release create`. |
| Pages deploy of the tag | CI | Automatic. |
| Re-run of the failed jobs of the version push, once | The Release driver, under "auto" | A red heavy job on the version push (guideline "After the merge"; ci.guidelines "Recovering..."). |
| Recovery dispatch or re-run of **Release VSIX** with the existing tag | The Release driver, under "auto" | A red publication step, per "Recovery and Release Notes"; its use is reported as a failure of the version-push path. |
| "Released in" comments on issues #556 and #557 | The agent that talks to the owner, after one owner approval of the list (step 9; "auto" does not cover it) | After the publication. |
| Posting the announcement thread | The owner | After the publication. |

Under "auto" the chantier approval asks do not arise: the procedure has no `just tag` nor
`gh release create` step for an agent; the merge starts everything.

## 8. Failure cases

- **Heavy run red on `main` HEAD** (a step-4 job): one re-run of the failed jobs. Red again: the
  release stops before the version commit. The defect goes back to the CR that owns it (a test of
  CR-532 for the current `visual` failure) or becomes a fix CR; a fix needs the owner's word or a
  fix grant ("auto" covers no fix). After its merge, the run of the new HEAD is awaited and the
  release is redone (next case).
- **A merge on `main` during the release** (a fix, or a merge that slipped through the hold): the
  release is stale. The Driver rebases its branch on the new `origin/main` (`--force-with-lease`,
  its own branch only), re-checks the changelog (5.1), re-runs `just changelog-refs`, recounts N,
  updates the notes and the thread when the content changed (self-check again), waits for the
  heavy run of the new HEAD (5.2), amends the version commit, regenerates the PR body, and the
  Verifier runs again at the new head. In chantier: `note`, then `take <release> --note "redo: <why>"`.
- **A changelog line names a wrong PR number** (or a wrong CR or issue): the version commit only
  moves lines, so the correction is a `docs` PR on `main` before the version commit, merged with
  the owner's word ("auto" covers no fix), then the previous case (a new `main` HEAD). None is wrong
  on 2026-12-02 (section 3).
- **A `feat` or `fix` commit without its line**: a gap of its PR, fixed the same way, before the
  version commit.
- **`just release-notes-check` or a self-check answer fails**: fixed in the notes, the commit
  amended, the body regenerated.
- **Owner remarks on the notes or the thread** in the PR before the merge: applied in the files, the
  commit amended, the body regenerated from the files at the new head, the checks awaited again.
  After the publication, a typo is fixed by editing the GitHub release (guideline "Publishing").
- **Red heavy job on the version push**: re-run the failed jobs of the same run once
  (`gh run rerun <run-id> --failed`); red again: the release stops and the owner is called with
  the diagnosis. Never a manual tag. Once the tag exists, re-run only `release` or `pages`.
- **A registry not serving 1.14.0 after 15 minutes**: read the step's log; a red step is recovered
  as in "Recovery and Release Notes"; a green step not yet served is reported to the owner, not
  retried.

## 9. After the merge (procedure steps 6, 8, 9)

- Monitor the version push: the CI run on `main` (tag `v1.14.0` created by `tag-release`), the
  Release VSIX run (`gh run list --workflow release.yml --limit 3`, its Open VSX step green without
  a recovery dispatch), the GitHub release with its notes and images, Pages.
- Poll both registries about once a minute for 10 to 15 minutes, HTTP 200 each:
  `https://marketplace.visualstudio.com/_apis/public/gallery/publishers/GaetanSemet/vsextensions/markdown-okf-schema-studio/1.14.0/vspackage`
  and `https://open-vsx.org/api/GaetanSemet/markdown-okf-schema-studio/1.14.0`; report each one's
  state and minute.
- `04-report.md` in this CR's folder: tag, release URL, CI runs (heavy run of `main` HEAD, version
  push, Release VSIX), each registry's state, the issues closed (#556, #557, from
  `gh pr view <n> --json closingIssuesReferences`), the owner actions still open (section 5.4), the
  `visual` failure of run 46893033237 and what was done with it. `retro.md` next to it: what cost
  time, its root cause, the process fix. Then `release published` recorded with the version and
  link.
- Step 9: the "Released in https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.0"
  comment drafted for #556 and #557, for the one owner approval of the list.

## 10. What stays the owner's

- Posting the announcement thread on X, with its image (only the owner posts and uploads).
- The clip publication: none in this release (no clip).
- The approval of the "Released in" comments.
- The repository settings: enable private vulnerability reporting (still off on 2026-12-02);
  Dependabot security updates and secret scanning with push protection, read as already enabled,
  stay listed if the Driver's read finds them off; deleting `VSCE_PAT` per guideline step 6.
- A fix's start and merge, and any decision a real blocker raises.

## 11. Out of scope

- Any code, test or requirement change, except a dedicated hero scenario if the Driver chooses one
  (section 6). Fixes are their own CRs.
- A docs diagram (A3), a new feature clip.
- A heavy run dispatched on the version branch, or any long gate other than 5.2 (A5).
- Merging any PR other than the version PR, Dependabot PRs included; enabling auto-merge.
- Changing repository settings; posting on issues or on X.
- The Windows-local failure of the integration and acceptance runs (its own inbox item).

## 12. Acceptance: what the Verifier checks at the head of the version PR

Every check reads the files at the PR head, not a copy.

1. **History**: the branch is `origin/main` plus one commit `chore: version 1.14.0`, with no
   `Signed-off-by` trailer and no merge commit (`just check-no-merge-commits`).
2. **Version files**: `package.json`, `package-lock.json` (top level and `packages[""]`),
   `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and
   `.github/plugin/marketplace.json` all say 1.14.0; nothing else says 1.13.0 where the version
   belongs.
3. **CHANGELOG.md**: `## Unreleased` is empty; `## 1.14.0 - <date>` follows it and holds every line
   that `## Unreleased` held at `origin/main`, each ending with
   `(commit <sha>, CR-..., PR #..., issue #...)` in that order; each `commit` SHA is on
   `origin/main` and belongs to the PR the line names (`gh pr view <n> --json commits`).
4. **Notes folder** `docs/releases-notes/<date>-v1.14.0/`: `release-notes.md`, `tweet.md` and every
   image they name, directly in the folder; `just release-notes-check` passes; the title says
   1.14.0; N on the `<sub>` line equals the `git rev-list` count at the commit's parent; each
   changelog line appears once; no CR, PR, issue or requirement number in the notes; the
   `Removed:` line of section 4 in the visible part; no docs diagram.
5. **Self-check**: the ten answers are in the PR body, all yes, and the Verifier agrees with each.
   The images are within the sizes (a dimension read on each file), cropped, with alt text, and
   show no username or home folder.
6. **Thread**: three posts under `## 1/`, `## 2/`, `## 3/`; post 1 has an `Image:` line naming a
   file of the folder; the release and install URLs; at most two emoji.
7. **PR body**: the template sections filled; the rendered notes and thread after `---` rules, with
   `media.githubusercontent.com` links at the head SHA, equal to the committed files; "Owner
   actions"; the `no picture for` lines; "Autonomous decisions"; attribution line last.
8. **Heavy run of `main` HEAD**: the run id, its `headSha` equal to the version commit's parent, and
   `integration (1)`, `integration (2)`, every `acceptance` shard, `stress (1)`, `stress (2)` read
   as `success` (plus what Q1 settles for `visual` and `checks`).
9. **PR checks**: all completed and green at the head; `just preflight` passed at the head (static
   stage on Windows).
10. **Nothing irreversible early**: before the merge, `git ls-remote --tags origin v1.14.0` is
    empty and `gh release view v1.14.0` finds no release. After the merge, the tag points to the
    version commit as `main` holds it, made by `tag-release`, and the GitHub release carries the
    notes and their images as assets.

## 13. Questions for the Chief of Staff

- **Q1. The red `visual` job on `main` HEAD.** Run 46893033237 on `635af780` has every job of
  step 4 green, but `visual` failed on the reader-scroll test of CR-532, so `checks` is red. Read
  literally, step 4 is met. But the version push needs `checks` green to tag, and CI rule 12 calls
  a flake a bug. Recommended: re-run the failed jobs once before the version commit
  (`gh run rerun 46893033237 --failed`). Green: go on, and the flake is reported for an inbox CR.
  Red again: the release waits for a fix of that test (an owner word or a fix grant). Or go on
  with the step-4 jobs green, and leave a repeat to the version push's own re-run?
- **Q2. The owner's read of the notes.** Under "auto" (A4) the steering session merges the version
  PR. Does the merge wait for the owner to read the notes and the thread in the PR? Reading A4: no;
  remarks after the publication are edits of the GitHub release, and the thread stays a draft the
  owner can change before posting.
- **Q3. A rule to report.** `release-process.guidelines.md` ("Rules of a release", step 5) says the
  owner merges the version PR. A4 is the owner's own word that the steering session merges it, this
  release only. The constitution leaves the merge decision to the maintainer, who gave it. Recommended:
  the owner's word stands, and `04-report.md` states the merge was made under "auto".
