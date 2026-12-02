# Change Specification: Release v1.14.1

## 1. Goal

Publish version 1.14.1 of the extension on all three channels (VS Code Marketplace, Open VSX, GitHub
release): it carries the fix of CR-539, so Open VSX accepts the VSIX, and Open VSX users, who are
still on 1.13.0, get 1.14.1. The owner's word (2026-12-02): "Corrige et fait une release .1". This
release is CR-540; it replaces CR-538 (v1.14.0), which the owner had abandoned ("L'abandonner, la
1.14.1 la remplace").

The release runs by the project's own procedure; this specification fixes only what
`02-answers.md` settles and what the Release driver proves. The procedure rules wherever this text
is silent, and a project rule wins over this text (the conflict is reported):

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
| A1, v1.14.1 | The version, a patch. The Driver never changes it (section 4 says what it reports instead). The tag v1.14.0 is never moved, re-made or re-published. |
| A2, no docs diagram | No docs diagram in `release-notes.md`. |
| A3, scope and long check | The release waits for CR-539's merge; the version PR is based on `main` after it (a stack of one). The CI run of `main` HEAD is green before the version commit; red is fixed first (section 5.2). |
| A4 and A9 (Q1), the grant | The owner's word: he agreed to the plan "the steering session merges the release PR alone, and runs the steps the procedure asks a go for, this release only". The Chief of Staff orders it at `order add --release` ("releases=1"). The thread is drafted, never posted, by an agent. |
| A5 and A9 (Q2), Open VSX | "Published" means HTTP 200 for 1.14.1 on Open VSX, the Marketplace and as a GitHub release (section 9). Only the "Registry is in read-only mode" error gets re-runs, at least 30 minutes apart, 4 tries in all; any other refusal is a stop to the owner; a second secret finding is a new fix, never a retry or a bypass (section 8). |
| A6 and A9 (Q3), notes, clips, comments | The notes say 1.14.0 never reached Open VSX and 1.14.1 carries the fix. The owner approves clips; an approved clip is a short highlight with its GIF, a clip not approved when the PR is prepared stays out and holds nothing (section 6). No "Released in" comment; the Driver posts on no issue. |
| A7, settings | Private vulnerability reporting: an owner action in the PR body, not a release step. |
| A8, report and conversation | `report.md` and `conversation.md` in this CR's folder, written by the Chief of Staff; the Driver needs them (section 5.0). |
| A9 (Q1), CR-538 | Abandoned on 2026-12-02 (`order abandon CR-538`), its grant lapsed. CR-540 runs after it: no fold-in, no redo of CR-538. |

## 3. Facts at the time of writing (2026-12-02, 15:57Z)

- `origin/main` HEAD `afe15734` ("chore: version 1.14.0", PR #595, merged 14:35Z) is the commit the
  tag `v1.14.0` points to: no commit since v1.14.0. `CHANGELOG.md` `## Unreleased` is empty.
  CI run [46904332610](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46904332610)
  (push, `afe15734`) is `success`.
- v1.14.0 state: GitHub release published; Marketplace
  `.../markdown-okf-schema-studio/1.14.0/vspackage` answers 200; Open VSX
  `https://open-vsx.org/api/GaetanSemet/markdown-okf-schema-studio/1.14.0` answers 404 and
  `.../latest` serves 1.13.0. Release VSIX run
  [46906766507](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46906766507):
  attempts 1 and 2 failed at "Publish to Open VSX" with "Registry is in read-only mode"; attempt 3
  with the scan refusal (`gcp-api-key` in `extension/out/bundle/excalidrawPreview.js:1`). CR-538's
  `work/fix-1.md` and `work/retro.md` hold the detail. CR-538 is abandoned (A9).
- CR-539 (`4-batch/2-actives/539-open-vsx-refuses-the-vsix-a-firebase-key`) is in round 1, no PR
  yet. By its specification it ships two commits, `fix(render): build the Excalidraw drawer without
  excalidraw.com's Firebase configuration` and `build: scan the packaged VSIX for secrets before
  publishing`, and one `## Unreleased` line covering both the fix and the scan. Its scan runs in
  `npm run package` (so in the job of `release.yml`, before `vsce publish`, the GitHub release and
  `ovsx publish`) and in `just check` (so in the `static` and `static-windows` jobs of `ci.yml`). It
  has no `issue:` line.
- `.github/workflows/release.yml`, one job, in order: `npm run package`, "Publish to VS Code
  Marketplace" (`vsce publish --oidc --skip-duplicate`), "Attach VSIX and images to GitHub
  release", "Publish to Open VSX" (`ovsx publish --trusted-publishing --skip-duplicate`), last. A
  re-run of the failed job runs them all again: the Marketplace step skips the duplicate, the
  GitHub release body is rewritten from the reviewed notes (a hand edit made on GitHub in between
  is lost), Open VSX is retried (CONTRIBUTING.md, "Recovery and Release Notes").
- `scripts/version.py` writes `package.json`, `package-lock.json`, `plugin.json`,
  `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `.github/plugin/marketplace.json`.
  `pyproject.toml` `[tool.commitizen]`: `feat` is MINOR, a `!` or `BREAKING CHANGE` is MAJOR,
  every other type PATCH.
- Repository settings (`gh api`): private vulnerability reporting `enabled: false`; Dependabot
  security updates, secret scanning and push protection `enabled`.
- Issues #556 and #557 already carry a "Released in v1.14.0" comment.
- Inbox, filed 2026-12-02: `clip-draw-io-and-excalidraw-drawn-from-a`,
  `clip-mermaid-plantuml-and-vega-drawn-fro` (not started; no clip folder for them under
  `docs/demo-video/clips/`); `set-up-gitleaks-on-the-repository-and-on` is a P1 backlog item that
  starts from CR-539's merged state.
- Batch-11 is a stack batch steered by a Foreman.

## 4. The version against the content

The Driver decides the kind before writing a line ("The kind" of the guideline):

- Re-check at the version commit's parent:
  `git log --format='%h %s%n%b' v1.14.0..origin/main | grep -E '^[0-9a-f]+ [a-z]+(\(.+\))?!:|BREAKING CHANGE|^[0-9a-f]+ feat'`
  prints nothing.
- Expected content: CR-539's two commits. The user-facing change is a **fix** (the extension is
  published on Open VSX again; Excalidraw draws as before). Commitizen computes a patch: **v1.14.1
  fits**. The Driver checks that `just bump-version` writes 1.14.1; a different number is reported
  in the hand-back, and `just version 1.14.1` sets the agreed one.
- A `feat` commit on `main` before the version commit (merges are held, so none is expected): the
  notes take the real kind and the PR body says the version is probably wrong and why; the version
  is not changed.

## 5. What the Release driver does, step by step

### 5.0 Before starting

- `report.md` and `conversation.md` are in this CR's folder (A8). Missing: hand back `blocked`
  naming the file; no notes are drafted without them (no fallback).
- CR-539 is merged on `main` (the forge shows its PR merged, `status` shows it ended). Not yet: the
  release waits. CR-538 is abandoned and is not waited for (A9).
- Work in a new worktree of the repository at `origin/main`, on the CR's branch
  (`chantier/batch-11/<cr>`), after `just dev` (`.agents/guidelines/local-worktree.guidelines.md`).
- From CR-539's merge until the release is published, every other merge on `main` is held
  (procedure step 2), Dependabot PRs and the gitleaks P1 item included.

### 5.1 Procedure step 2: the changelog

- `git fetch origin --tags`, then
  `git log --format='%h %s' v1.14.0..origin/main | grep -E '^\S+ (feat|fix)'`: each commit is
  covered by a line of `## Unreleased` (expected: CR-539's one line covers its `fix(render)` commit).
- The line's PR number is checked against the forge (`gh pr view <n> --json commits`): the PR holds
  the commit the line describes.
- Any other commit in `v1.14.0..origin/main` is named in the hand-back note with its type.

### 5.2 Procedure step 4: the CI of `main` HEAD (A3)

- `gh run list --workflow ci.yml --branch main --limit 3`; the run's `headSha` equals
  `git rev-parse origin/main`.
- Read every job with `gh run view <run-id> --json jobs --jq '.jobs[] | "\(.name) \(.conclusion)"'`:
  `integration (1)`, `integration (2)`, every `acceptance (...)` shard, `stress (1)` and
  `stress (2)` are `success` (a red `stress` does not turn the run red: read it), and so are
  `checks`, `static`, `static-windows`, `security` and, when they run, `visual` and `visual-2`.
  A job skipped by the workflow's own condition (`visual-scope`) is named as skipped.
- A flake: `gh run rerun <run-id> --failed` once; red again is red: the release stops before the
  version commit (section 8). Never a release on red.
- The version commit is made only after this. No heavy run is dispatched on the version branch;
  the version push's own heavy run (CI rule 14) stays the final gate.

### 5.3 Procedure step 3: notes and thread

In `docs/releases-notes/<date>-v1.14.1/` (`<date>` the day the version PR is opened):

- `release-notes.md`, drafted from `CHANGELOG.md` `## Unreleased`, CR-539's delivery and Verifier
  evidence (`changes/4-batch/3-done/539-...` once merged), `report.md` and `conversation.md`, by
  "Release notes" of the guideline:
  - title `<h1 align="center">Markdown OKF-Schema Studio 1.14.1</h1>`;
  - subtitle starting with the fix kind ("A bug-fix release: ..."), at most 16 words;
  - `<sub>` line `N changes since 1.14.0 · VS Code 1.95 or later · MIT`, N from
    `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.14.0..<parent>`
    at the version commit's parent;
  - the links line of the guideline (its "Install from Open VSX" link included) with
    `blob/v1.14.1/CHANGELOG.md`;
  - in the visible part, said plainly (A6): 1.14.0 never reached Open VSX, because the registry's
    scan refused a key of a bundled library, and 1.14.1 is on Open VSX with everything 1.14.0
    brought; a link to the 1.14.0 release
    (`https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.0`) for what that is.
    The fix's wording starts "Fixed:" and says the consequence for the user, not the mechanism;
  - CR-539's single changelog line is rendered once, in two halves: the fix half in the visible
    part, the scan half (the package step refuses a VSIX that holds a secret) as the one
    "🛠 For contributors" sentence; the visible part does not repeat the scan half;
  - an approved clip only as section 6 says;
  - no CR, PR, issue or requirement number; no docs diagram (A2); the visible part within the fix
    budget of "Length" (120 words; a clip highlight counts in it).
- `tweet.md`: three posts by "Announcement thread". Post 1 in the first person, from a concrete
  moment (`conversation.md` is the source): the Open VSX refusal and what 1.14.1 changes for
  VSCodium and Cursor users. An `Image:` line only if a picture exists (section 6), a `Video:` line
  instead with an approved clip. Post 2: one sentence and the release URL
  `https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.1`. Post 3 as the
  guideline says: one sentence (install or update, free, MIT) and the Marketplace URL
  (`https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio`).
  The Driver may add the Open VSX URL
  (`https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio`) to post 3, as the
  1.12.1 thread did, since Open VSX is what this release is for; that addition is a deliberate
  one, recorded under "Autonomous decisions". At most two emoji in the thread.
- The "Self-check", ten questions answered yes or no, every "no" fixed, before the PR is opened and
  again before each regeneration of its body; the answers go in the version PR body (under "Test
  plan").

### 5.4 Procedure step 5: the version commit and the version PR

On the CR's branch, based on the `origin/main` whose run was read in 5.2:

1. `just bump-version` (or `just version 1.14.1`, section 4);
2. `just changelog-refs` (base `origin/main`; no `--skip-missing`);
3. the heading `## 1.14.1 - <date>` right under `## Unreleased`, which stays empty;
4. the notes folder added; one commit `chore: version 1.14.1`, amended without `-s` (no
   `Signed-off-by`);
5. `just release-notes-check`, `just package` (CR-539's scan of the written VSIX finds nothing,
   exit 0), then `just preflight` (the static and security stages on Windows); all pass at the
   head;
6. push, `gh pr create --draft`, title `chore: version 1.14.1`, body per
   `.github/PULL_REQUEST_TEMPLATE.md` and "The version PR body" of the guideline, plus:
   - "Owner actions" (A7): private vulnerability reporting, re-read with
     `gh api repos/gsemet/markdown-okf-schema-studio/private-vulnerability-reporting` (off on
     2026-12-02; the report link of `SECURITY.md` needs it; the owner has not said whether to
     enable it); the other settings of
     `gh api repos/gsemet/markdown-okf-schema-studio --jq .security_and_analysis` only if found
     off; the deletion of `VSCE_PAT` from the `release` environment once a release published with
     `--oidc` has succeeded (guideline step 6);
   - one `no picture for <change>: <why>` line per visible change without a picture;
   - "Autonomous decisions" (wording of the Open VSX sentence, hero image or none, the Open VSX URL
     in post 3 if added, each approved clip or none);
   - "Internal references" last before the attribution line: CR-539 and its PR, CR-538 (abandoned)
     and its Release VSIX run 46906766507, and the rule conflict of A4 (the guideline says the
     owner merges the version PR; the owner agreed that the steering session merges it, this
     release only);
7. the PR recorded in chantier (`ship`) before the hand-back;
8. the PR stays a draft (the release-ship card: under a grant in a stack batch, only the steering
   session turns it ready). The hand-back `ready` comes once the PR checks have all completed green
   at the head and the head contains `origin/main`.

## 6. Images and clips

- The fix has nothing to show in the preview (Excalidraw draws as before): no picture, and the PR
  body says `no picture for the Open VSX fix: nothing changes on screen`. No hero image is required
  for a patch ("Hero image": recommended for a minor or major release); the Driver may reuse an
  existing capture for post 1 and names the choice under "Autonomous decisions".
- Clips (A6, A9 Q3): the Driver makes no clip, and the owner approves them. When the PR is
  prepared, a clip joins only if its change is merged on `main` and the owner's approval for this
  release is recorded (an `order note` or a line appended to `02-answers.md` by the Chief of
  Staff). An approved clip goes where the guideline's step 3 and step 7.1 put it: its GIF and MP4
  copied into the notes folder ("The release folder"), the GIF the picture of a short highlight in
  `release-notes.md` saying that these 1.14.0 features reach Open VSX users with 1.14.1 (the fix
  tone kept: never "you can now"), the MP4 dragged by the owner into the release at that highlight
  (step 7), and post 1 carries its `Video:` line. A clip not approved when the PR is prepared stays
  out: no highlight, no `Video:` line, no step 7, and nothing waits for it.
- No docs diagram (A2). Every image follows "Images" of the guideline and shows no username or
  home folder.

## 7. Irreversible steps and who runs them

| Step | Who | When |
| --- | --- | --- |
| Merge of the version PR, by rebase (the repository's only method) | The steering session, under the owner's word (A4, A9) and the Chief of Staff's grant order. Never auto-merge. | After the `ready` hand-back: PR checks all green at the head, the head contains `origin/main`, nothing merged since the run read in 5.2. |
| Tag `v1.14.1` | CI, job `tag-release` of the version push (CI rule 14) | Automatic after the merge. No agent runs `git tag`, pushes, deletes or moves a tag; `v1.14.0` is never touched. |
| GitHub release, Marketplace, Open VSX | The **Release VSIX** run that CI dispatches | Automatic. No agent runs `gh release create`, `vsce publish` or `ovsx publish`. |
| Pages deploy of the tag | CI | Automatic. |
| Re-run of the failed jobs of the version push's CI run, once | The Release driver, under A4 | A red heavy job (guideline "After the merge"). |
| Re-runs of the failed job of Release VSIX for v1.14.1 | The Release driver, under A4 and A5 | Only for "Registry is in read-only mode", as section 8 says. Never a re-run or dispatch of Release VSIX for `v1.14.0` (its VSIX holds the key). |
| "Released in" comments | Nobody (A6) | Step 9 writes "no issue closed by this release" in `04-report.md`. |
| Posting the announcement thread; step 7 for an approved clip | The owner | After the publication. |

## 8. Failure cases

- **CI of `main` HEAD red** (5.2), after one re-run: the release stops before the version commit.
  The defect goes back to the CR that owns it or becomes a fix CR (the owner's word or a fix grant;
  A4 covers no fix). After its merge, the run of the new HEAD is awaited and the release goes on.
- **A merge on `main` during the release**: the Driver rebases its branch on the new `origin/main`
  (`--force-with-lease`, its own branch only), re-checks 5.1, re-runs `just changelog-refs`,
  recounts N, updates the notes and thread if the content changed (self-check again), waits for
  the run of the new HEAD (5.2), amends the version commit and regenerates the PR body
  (`take <release> --note "redo: <why>"`).
- **A secret finding before the publication** (CR-539's scan fails in the local `just package` or
  `just check`, in the version push's `static` / `static-windows` jobs, or in `npm run package` in
  Release VSIX): a product defect, written in `work/fix-<n>.md`, hand back `blocked fix:`. Never a
  bypass, an exclusion added by the Driver, or a release without the scan.
- **Release VSIX red at "Publish to Open VSX" with "Registry is in read-only mode"** (A5, A9 Q2):
  the Marketplace and the GitHub release are already done. 4 tries in all: the first publication
  attempt plus at most 3 re-runs of the failed job (`gh run rerun <run-id> --failed`), each at
  least 30 minutes after the previous failure; between tries the Driver waits (a typed wait, never
  a poll loop in the foreground). Still read-only after the fourth try: `handback blocked` to the
  owner with the run id, each attempt's time and text; nothing else is tried. These re-runs go
  beyond the guideline's "re-run once"; `04-report.md` states that conflict.
- **Release VSIX red at "Publish to Open VSX" with any other refusal**: a stop to the owner, no
  re-run (A9 Q2). A scan refusal (`Extension publication blocked: Potential secret found ...`) is
  also a new fix: `work/fix-<n>.md` with the exact text (the key redacted), hand back
  `blocked fix:`. Never an Open VSX exception or a bypass (A5).
- **Release VSIX red at another step**: recovered as in "Recovery and Release Notes" of
  CONTRIBUTING.md, one re-run; red again: blocked to the owner with the diagnosis. Its use is
  reported as a failure of the version-push path.
- **Red heavy job on the version push**: re-run the failed jobs of the same run once; red again:
  the release stops and the owner is called with the diagnosis. Never a manual tag.
- **A registry not serving 1.14.1 after 15 minutes** with its step green: reported to the owner,
  not retried (guideline step 6). The release is not declared published (A5).
- **`just release-notes-check` or a self-check answer fails, or owner remarks on the notes**:
  fixed in the files, the commit amended, the body regenerated from the files.

## 9. After the merge (procedure steps 6, 8, 9)

- Monitor the version push: the CI run on `main` (tag `v1.14.1` by `tag-release`), the Release
  VSIX run (`gh run list --workflow release.yml --limit 3`; in its log, CR-539's scan of the VSIX
  passes before "Publish to VS Code Marketplace"), the GitHub release with its notes, Pages.
- Poll the registries about once a minute for 10 to 15 minutes, each HTTP 200, and report each
  one's state and minute:
  - `https://marketplace.visualstudio.com/_apis/public/gallery/publishers/GaetanSemet/vsextensions/markdown-okf-schema-studio/1.14.1/vspackage`;
  - `https://open-vsx.org/api/GaetanSemet/markdown-okf-schema-studio/1.14.1`;
  - `gh release view v1.14.1 --json url,tagName,isDraft` (found, not a draft).
- `release published` is recorded only when all three answer (A5).
- `04-report.md` in this CR's folder: tag, release URL, CI runs (run of `main` HEAD, version push,
  Release VSIX, each re-run with its time and text), each registry's state and minute, "no issue
  closed by this release" (A6), the owner actions still open (A7), the two rule conflicts (the
  merge made by the steering session against the guideline's "the owner merges the version PR";
  the Open VSX re-runs of A9 Q2 against its "re-run once"), that 1.14.0 is not on Open VSX and
  CR-538 was abandoned, and for an approved clip its name and whether step 7 was done. `retro.md`
  next to it.

## 10. What stays the owner's

- Posting the announcement thread on X, with its image or clip.
- Approving each clip for this release (A9 Q3), and step 7 for an approved one.
- The repository settings: private vulnerability reporting (A7); deleting `VSCE_PAT`.
- A fix's start and merge (CR-539's PR included), and any decision a real blocker raises,
  including every Open VSX refusal other than the read-only window.

## 11. Out of scope

- v1.14.0: its tag, GitHub release, notes and Marketplace version stay as published; no re-run or
  dispatch of its Release VSIX; no Open VSX exception asked for any version. CR-538 is abandoned,
  not redone.
- Any code, test or requirement change: the fix is CR-539's; a new defect is its own fix CR.
- Making a clip; a docs diagram (A2).
- A heavy run dispatched on the version branch, or a long gate other than 5.2.
- A read-only pre-check of Open VSX before the merge (CR-538's retro proposes one for a later
  change; no probe is proved today).
- Merging any PR other than the version PR; enabling auto-merge; changing repository settings;
  posting on issues or on X.
- The gitleaks set-up (P1 backlog item).

## 12. Evidence: what the Driver proves at the head of the version PR

Every check reads the files at the PR head, not a copy.

1. **History**: the branch is `origin/main` (CR-539 merged) plus one commit `chore: version
   1.14.1`, no `Signed-off-by`, no merge commit (`just check-no-merge-commits`).
2. **Version files**: the six files of section 3 say 1.14.1 (`package-lock.json` top level and
   `packages[""]`); none still says 1.14.0 where the version belongs.
3. **CHANGELOG.md**: `## Unreleased` empty; `## 1.14.1 - <date>` under it holds every line
   `## Unreleased` held at `origin/main`, each ending with `(commit <sha>, CR-..., PR #...)`; each
   SHA is on `origin/main` and in the PR the line names; `## 1.14.0` unchanged.
4. **Notes folder** `docs/releases-notes/<date>-v1.14.1/`: `release-notes.md`, `tweet.md` and every
   file they name; `just release-notes-check` passes; title 1.14.1; N equals the `git rev-list`
   count at the parent; the Open VSX sentence of 5.3 in the visible part; CR-539's line rendered
   once (fix half visible, scan half in "For contributors"); a clip highlight only for a clip the
   owner approved; no CR, PR, issue or requirement number; no docs diagram.
5. **Self-check**: ten answers in the PR body, all yes.
6. **Thread**: `## 1/`, `## 2/`, `## 3/`; post 2 the release URL; post 3 one sentence and the
   Marketplace URL, plus the Open VSX URL only when "Autonomous decisions" names that addition; at
   most two emoji; an `Image:` or `Video:` line only for a file of the folder.
7. **Package scan**: `just package` at the head exits 0 (CR-539's scan of the written VSIX finds
   nothing).
8. **PR body**: template sections; rendered notes and thread after `---` rules with
   `media.githubusercontent.com` links at the head SHA, equal to the committed files; "Owner
   actions"; the `no picture for` line; "Autonomous decisions"; attribution line last.
9. **CI of `main` HEAD**: the run id, its `headSha` equal to the version commit's parent, every job
   read as in 5.2.
10. **PR checks** all completed green at the head; `just preflight` passed at the head (the static
    and security stages on Windows).
11. **Nothing irreversible early**: before the merge, `git ls-remote --tags origin v1.14.1` is
    empty and `gh release view v1.14.1` finds nothing; `v1.14.0` still points to `afe15734`.
12. **After the merge**: the tag points to the version commit as `main` holds it, made by
    `tag-release`; the three checks of section 9 answer 200 / found.
