# Release: build the VSIX in a job that cannot publish

Short name: `release-split`. Base: `origin/main`, read at `ab2b3c5a`. Destination: batch-16.

## Goal

The code that builds a release can no longer ask for the token that publishes it. Today one job of `.github/workflows/release.yml` does both, so a compromised build dependency could publish a VSIX of its own to the VS Code Marketplace and to Open VSX.

After this change, one job builds with no rights, and a second job checks that it received the files the first one made, then publishes them. The release publishes the same files to the same places, in the same order.

What the change does not promise:

- A compromised build dependency can still alter the VSIX it builds. The checksum protects the hand-over between the jobs, not the content of the build.
- The job that holds the token still installs and runs the packages of the publish tools (about 195, against 889 today). A compromised one of those could still publish.

## Today

The job `package` runs in the `release` environment with `id-token: write` and `contents: write`. In that job it:

1. installs the whole project lock (889 packages) with `npm ci --ignore-scripts`;
2. verifies the tag and prepares the release notes;
3. runs `npm run package` and `npm run package:embed`;
4. publishes to the Marketplace, writes the GitHub release, then publishes to Open VSX.

The job `comment-issues` follows, with `needs: package`. Release 1.18.0 went through this path on 2026-12-19: both registries were published with OIDC, and `package` took 1 min 48 s.

Read on 2026-12-25, the GitHub environment `release` has no protection rule and no branch restriction. It still holds the secrets `VSCE_PAT` and `COPILOT_GITHUB_TOKEN`, which no workflow reads.

## What changes

### 1. `package` builds, without rights

The job keeps its name and its steps up to `npm run package:embed`, in the same order. The checks of `Verify release tag` do not change and stay before the build.

- Permissions: `contents: read` only. No `environment`, no `id-token`.
- `timeout-minutes: 15`.
- The publish steps leave this job.
- A new last part gathers the files in `$RUNNER_TEMP/release-files/`:
  - `markdown-okf-schema-studio.vsix`;
  - `markdown-okf-schema-studio-embed-X.Y.Z.tgz`;
  - `release-notes.md`;
  - `assets/`, the images of the notes, when there are any (`notes: placeholder` gives none).
- It computes the sha256 of every file there, prints the list in the log and in the run summary, and gives it as the job output `checksums`.
- It uploads the folder as the artifact `release-files-<tag>-attempt-<n>`, with `if-no-files-found: error`, and gives that name as the job output `artifact`.

The list of checksums travels as a job output and is not in the artifact, so a changed artifact cannot bring its own list. The existing upload `release-notes-<tag>` stays.

### 2. `publish` publishes, and builds nothing

A new job with `needs: package`, `environment: release`, `contents: write`, `id-token: write` and `timeout-minutes: 15`. Its steps, in order:

1. Check out only `.nvmrc` and `.github/release-tools/` (part 3), with a sparse checkout and `persist-credentials: false`. No `ref` is given: the tools come from the workflow's own commit, so an older tag can still be published.
2. Set up Node.js from `.nvmrc` with no npm cache, neither `cache:` nor the action's automatic one: the build job writes that cache.
3. Install the publish tools: `npm ci --ignore-scripts` in `.github/release-tools/`.
4. Download the artifact named by `needs.package.outputs.artifact`.
5. **Check the files.** Every file must match `needs.package.outputs.checksums`. The step fails on a different sha256, a missing file, a file that is not in the list, or an empty list. The list reaches the script through `env`, never through `${{ }}` inside the script.
6. `Publish to VS Code Marketplace`, `Attach VSIX and images to GitHub release`, then `Publish to Open VSX`. The names, order and options are those of today (`--oidc`, `--trusted-publishing`, `--skip-duplicate`). Only the paths change: they point to the downloaded files.

The job runs no project script, installs none of the project's dependencies and has no `continue-on-error`.

`release.yml` and the environment `release` keep their names, because the Marketplace policy and the Open VSX trusted publisher match on them. `comment-issues` changes only its `needs`, from `package` to `publish`.

### 3. The publish tools have a lock file of their own

New folder `.github/release-tools/`, with a private `package.json` and its `package-lock.json`. It holds `@vscode/vsce` and `ovsx`, at the exact versions the root lock has when the change is written (4.1.1 and 1.4.0 at the base).

Why this choice, among those the answers leave open:

- **The root lock** would install all the build dependencies in the job that can publish.
- **`npx <tool>@<version>`** pins the tool but not its dependencies, so part of the download stays unpinned.
- **A lock of its own** pins every package with its integrity, and holds only what publishing needs: about 195 packages at the base.

With it:

- The two `overrides` that reach these tools, `@azure/msal-node` and `qs`, are copied from the root `package.json` with their reason.
- `ovsx` leaves the root `package.json` and lock: only the release used it. `@vscode/vsce` stays there, since it makes the VSIX.
- `.github/dependabot.yml` gets an npm entry for the folder, and `just update` upgrades it. Both follow what exists for `examples/embed-vite`. The header comment of `dependabot.yml` counts "four locked dependency sets": it becomes five.

The VSIX is unaffected: `.vscodeignore` already leaves `.github/` out.

### 4. A dry run of the build job

`release.yml` gets a boolean input `dry_run`, off by default, like the one of `pages.yml`. When it is on, the job `publish` is skipped whole, and so is `comment-issues`, which needs it. A tag push and the dispatch from `ci.yml` do not set it and publish as today.

It is needed because a dispatch of this workflow on a branch would otherwise publish for real.

The input is not the only guard. Before the first dry run, the owner restricts the environment `release` to the default branch and `v*` tags (see "The owner's steps"). A run on any other branch then cannot enter the environment, so it cannot publish even with a wrong flag or condition.

`publish` does not run in part during a dry run: that would let a branch run enter the environment with `id-token: write`. Its first steps are therefore proven only by the next release (see "Evidence").

### 5. Documentation

- **CONTRIBUTING.md, "How to Release" step 6**: the two jobs and what each does.
- **CONTRIBUTING.md, "GitHub Configuration"**:
  - `publish` is the job that holds `id-token: write` and the environment; `package` has neither.
  - The environment must allow the default branch, for the dispatch from CI, and `v*` tags, for a tag pushed by hand. This is written as a setting the owner makes, not as a fact.
  - An approval rule, if the owner adds one, pauses `publish` only: the files are already built.
  - No workflow reads a stored secret. The sentence that keeps `VSCE_PAT` until a release succeeds with `--oidc` goes, since 1.18.0 did; the owner deletes `VSCE_PAT` and `COPILOT_GITHUB_TOKEN`.
- **CONTRIBUTING.md, "Recovery and Release Notes"**:
  - The table of the next section, and the dry run command.
  - The emergency paragraphs stay: the owner can still publish by hand to the Marketplace (`vsce publish`, with the PAT they keep) and to Open VSX (`ovsx publish`, with a personal token). Both commands now run in `.github/release-tools/`, after `npm ci --ignore-scripts` there, as `npx --no-install vsce publish` and `npx --no-install ovsx publish`, with the path of the VSIX to publish. The unpinned `npx ovsx publish` of today goes.
- **`release-process.guidelines.md`, steps 6 and 9**: `publish` replaces `package` where the publication is meant, the `VSCE_PAT` sentence follows the one above, and a failure links to the recovery section.
- **`ci.guidelines.md`, rule 1**: the exception below.

**A conflict between two rules, reported here.** Rule 1 of `ci.guidelines.md` says "No inline scripts in the workflow beyond these calls", and this change adds two inline scripts to `release.yml`: the checksums in `package` and the file check in `publish`. Answer 1 forbids a project script in `publish`, so the check cannot move to the `justfile` or to `scripts/`. The checksums stay inline beside it, so that both halves of the hand-over are read and tested together.

Rule 1 therefore gets a named exception: in `release.yml`, the checksums and the file check are inline, like the steps that already are without the guideline saying so (`Verify release tag`, `Load the release notes script of the workflow ref` and `Write placeholder release notes`). The exception gives the reason and covers no other workflow. The pull request reports it too.

The project's documents name no process role: they say "the agent that runs the release".

## When a job of the release fails

This is what the release Driver does. The rule of the release guideline still holds: a red job is run again once; if it fails again, the release stops and the owner is called with the diagnosis.

| What failed | What is already public | What to do |
| --- | --- | --- |
| `package` | nothing | `gh run rerun <run-id> --failed` |
| `publish`, before the Marketplace step | nothing | `gh run rerun <run-id> --failed`. If the file check fails twice, stop: nothing is published from those files |
| `publish`, Marketplace step | nothing, or the Marketplace if the step failed after the upload | Fix the cause, then `gh run rerun <run-id> --failed` |
| `publish`, GitHub release step | the Marketplace | `gh run rerun <run-id> --failed`: the Marketplace step skips the version |
| `publish`, Open VSX step | the Marketplace and the GitHub release | Same command. The body of the GitHub release is written again, so an edit made by hand is lost and must be redone |
| The cause is in `release.yml` or in the publish tools | any of the above | Merge the fix, then dispatch **Release VSIX** with the existing tag: a re-run would use the old workflow |

`--failed` runs `publish` again on the same artifact, so the bytes are those already checked. Never use "Re-run all jobs": it builds a new VSIX. A new dispatch builds again too, so the file on one registry may then differ from the other; the release report says so. The tag is never moved.

## Tests

The tests read the shipped `release.yml`, `justfile` and lock files. Each new rule has a test that fails on the code before this change.

1. **Rights**: `package` has exactly `contents: read` and no `environment`. `publish` has exactly `contents: write` and `id-token: write`, and is the only job of the file with `id-token` or with an environment.
2. **`publish` builds nothing**: its only npm install is the one of `.github/release-tools/` with `--ignore-scripts`; it has no `npm run`, `uv` or `just`, and no npm cache. Its checkout is limited to the two paths.
3. **Order**: tag checks, build and upload in `package`; file check, Marketplace, GitHub release and Open VSX in `publish`.
4. **The file check**: the script of the step, read from `release.yml`, runs in bash on a prepared folder. It passes on the right files, and fails on a changed file, a missing file, an extra file and an empty list. The checksums come from the script of the `package` step, so the two are tested together.
5. **Dry run**: `dry_run` is a boolean, false by default; `publish` has the condition, and `package` and `comment-issues` have none. `ci.yml` does not pass it.
6. **Tools**: exact versions in `package.json`; every package of the lock comes from `https://registry.npmjs.org/` with an integrity; Dependabot and `just update` cover the folder.

Existing assertions of `test_workflows.py`, `test_release_comment_job.py` and `test_release_copilot_plugin_job.py` (all in `test/build/`) name the job `package` for the publish steps or list the jobs. They move to `publish` and keep their intent; the pull request says why. A new test file is added to the `release-tests` recipe.

## Requirements

Everything touched is `proposed`, so no approval is needed.

- A new SwRS in the `delivery` scope, made with `okfreq new` and derived from `StRS-MDOKFSTUDIO-DELIV-002`: a release is built by a job that cannot publish, and published only after its files match their checksums. Scenarios: the nominal release, a file that does not match, the dry run. The workflow is declarative, so it takes the marker exemption, as `SwRS-MDOKFSTUDIO-DELIV-030` does; its tests carry `@tests_req`.
- `SwRS-MDOKFSTUDIO-DELIV-047`: `comment-issues` runs once `publish` succeeded (scenario S1 and the verification notes).
- `SwRS-MDOKFSTUDIO-DELIV-006` (reviewed release notes): its behaviour does not change, its tests in `test_workflows.py` do. They compare the order of steps inside one job and the `files` paths of the GitHub release. The intent stays: the notes are prepared before anything is published, now because `publish` needs `package`, and the VSIX, the embed package and the images are attached.
- `SwRS-MDOKFSTUDIO-DELIV-042` (Copilot plugin): its behaviour does not change. Its test in `test_release_copilot_plugin_job.py` lists the jobs of `release.yml`, and the list gains `publish`. The intent stays: no job of `release.yml` publishes the plugin.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

The commit type is `ci`, with no scope. No `CHANGELOG.md` line: users see no difference.

## Coordination

CR-683 stacks the open Dependabot pull requests, and three of them touch the same files:

- **#759**: `softprops/action-gh-release` in `release.yml`. Whichever merges second keeps the newer version, in `publish`.
- **#798**: `ovsx` in the root `package.json` and lock. Whichever merges second keeps the newer version, in `.github/release-tools/`.
- **#797**: CR-683 adds to it an `ignore` for `playwright-core` in the npm entry of `/` in `.github/dependabot.yml`, and one for `playwright` in the uv entry. Whichever merges second keeps both edits: these `ignore` lists, and the new entry with the corrected count of this change.

## The owner's steps, named in the pull request

In the GitHub settings, made by the owner and never by an agent:

1. **Before the dry run of C4**: restrict the environment `release` to the default branch (`main`) and `v*` tags. A protection rule can be added if wanted.
2. **At any time**: delete the secrets `VSCE_PAT` and `COPILOT_GITHUB_TOKEN` from it.

The release works before and after these steps. The pull request says which are done.

## Decisions kept from `02-answers.md`

| Answer | Where |
| --- | --- |
| 1. Two jobs, with their rights | Parts 1 and 2 |
| 2. sha256 of each file checked before any publication | Parts 1 and 2 |
| 3. Publish tools from a lock file, install scripts off, and why | Part 3 |
| 4. `release.yml` and environment `release` stay | Part 2 |
| 5. The tag checks stay before the build | Part 1 |
| 6. Proof before the release, and what to do when `publish` fails | Evidence, "When a job of the release fails" |
| 7. "GitHub Configuration" in line; the settings are the owner's | Part 5, "The owner's steps" |
| 8. The two other workflows are out, and named | Out of scope |
| 9. The input `dry_run`, off by default | Part 4 |
| 10. The owner restricts the environment first; the Driver starts the dry run on the owner's word | Part 4, "The owner's steps", C4 |
| 11. In a dry run `publish` is skipped whole; the file check is replayed by hand | Part 4, C5, "What only the next release proves" |

## Out of scope

- The tag job of `ci.yml` and `copilot-plugin-candidate.yml`. They have the same shape (project code runs in a job that can write to the repository); the pull request names them as not done.
- The GitHub settings above.
- A reproducible build, or a signature of the VSIX.
- `just audit` on the publish tools: it leaves them out today, as development dependencies, and still does.

## Evidence

The jobs run on `ubuntu-latest`. A local machine lacks the OIDC token, the `release` environment and the token that writes the GitHub release.

- **C1**: at the head, `release.yml` gives `package` the single permission `contents: read` and no environment, and `publish` is the only job with `id-token: write` and `environment: release`.
- **C2**: `just release-tests` passes with the tests above, and the new tests fail on the base.
- **C3**: workflow lint. `actionlint`, run once on `release.yml` and not added to the project, reports nothing new compared with the base; `just ci-security` passes.
- **C4**: the build job runs on the branch. `package` is green, `publish` and `comment-issues` are skipped, and the run shows the artifact and the checksums. The Driver goes in this order:
  1. It checks, read-only, that the owner's step 1 is in place: `gh api repos/gsemet/markdown-okf-schema-studio/environments/release` shows a custom branch policy, and the same path with `/deployment-branch-policies` lists only the branch `main` and the tags `v*`. The output is kept as evidence. If the restriction is missing, the Driver reports it, starts nothing and changes no setting.
  2. It asks for the owner's word.
  3. On that word, it runs `gh workflow run release.yml --ref <branch> -f tag=v1.18.0 -f dry_run=true`.
- **C5**: the hand-over works on real files, replayed by hand because `publish` is skipped in C4. The artifact of C4 is downloaded with `gh run download`, and the check script of `release.yml` passes on it with the checksums of that run. It fails after one byte of the VSIX is changed.
- **C6**: C4 published nothing: the GitHub release v1.18.0 has the same body, assets and update times before and after.
- **C7**: from an empty folder, `npm ci --ignore-scripts` in a copy of `.github/release-tools/` succeeds. `vsce --version` and `ovsx --version` print the locked versions, and the `publish` help of each lists the options the workflow uses. The same install succeeds with `--os=linux --cpu=x64`.
- **C8**: the published files are the same: the names in the artifact of C4, `release-notes.md` aside (it is the body), are those the release run attached to the GitHub release v1.18.0. A file the owner added by hand, such as a clip, is not counted.
- **C9**: "GitHub Configuration", "How to Release", "Recovery and Release Notes" and the release guideline match the workflow at the head, and no sentence still says that `package` publishes. The emergency commands run from `.github/release-tools/`, and no unpinned `npx` download of a publish tool is left. Rule 1 of `ci.guidelines.md` names the exception.
- **C10**: the pull request names:
  - the owner's two steps, and which are done;
  - the two workflows left out;
  - the exception to rule 1 of `ci.guidelines.md`;
  - that the job that holds the token still installs and runs the packages of the publish tools (about 195);
  - what only the next release proves.

**What only the next release proves**, all in `publish` and `comment-issues`:

1. The first steps of `publish` on the runner: the install of the tools, the download of the artifact by the name in the job output, the list of checksums passed from one job to the other, and the file check.
2. The OIDC exchange with both registries.
3. The writing of the GitHub release.
4. The comments on the closed issues.

A failure in 1 publishes nothing. The release Driver watches the four points and records them in the release report.

## Questions for the Chief of Staff

None.
