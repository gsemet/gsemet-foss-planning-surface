# Install the Copilot canvas from the marketplace without a build

## Goal

A user adds the marketplace `gsemet/markdown-okf-schema-studio` in GitHub Copilot (CLI or App),
installs `markdown-okf-schema-studio@markdown-okf-schema-studio`, and opens the `markdown-studio`
canvas at once: no clone, no `just dev`, no `npm run build:canvas`, no `studio_not_built` error.
The about 32 MB of built canvas files (`com.github.copilot/extensions/markdown-studio/build/`) never
enter the history of `main`.

## Base and placement

- Batch-15, directly before the release CR (CR-640), after CR-643 (validation of the owner's PR
  #742); the owner's word, 2026-12-18 (answer 1).
- The base is `main` with PR #742 merged, by the owner. PR #742 brings the canvas
  (`com.github.copilot/extensions/markdown-studio/extension.json`, `extension.mjs`,
  `scripts/copilot-canvas.mjs`, the `build:canvas`, `package:copilot` and `dev:canvas` npm
  scripts, `docs/copilot-canvas.md`, SwRS-MDOKFSTUDIO-DELIV-042 and StRS-MDOKFSTUDIO-DELIV-005).
  This CR does not start before #742 is on `main`, and its PR says so (answer 2). On 2026-12-18
  #742 is still open.

## What we know of how Copilot fetches a plugin

Read on 2026-12-18 from Copilot CLI 1.0.107 (`copilot plugin install --help`,
`copilot plugin marketplace add --help`) and the CLI plugin reference
(https://docs.github.com/en/copilot/reference/cli-plugin-reference, section `marketplace.json`):

- A plugin comes only from git: a marketplace entry, `owner/repo`, `owner/repo:path` or a git URL.
  Direct installs (all but the marketplace entry) are deprecated. No build or `npm` step is
  documented; PR #742 already observed that the install copies the tracked files without a build.
- A marketplace entry's `source` is a relative path string or an object
  `{"source": "github", "repo": "owner/repo", "ref": "...", "path": "...", "sha": "..."}`
  (the documented example uses a tag as `ref`); a `url` source type also exists.
- A GitHub release asset or a tarball is not a documented source.
- Not documented: whether `ref` accepts a branch name, how the install fetches, and how
  `copilot plugin update` decides a newer version exists. The coder proves what can be proved
  locally (Evidence); the rest is named as not done.

## Decision: the distribution mechanism

The built plugin is published to a dedicated branch of the same repository, never to `main`:

- **Branch `copilot-plugin`**, append-only: its first commit is an orphan (no parent, no link to
  `main`'s history); each later publication is a new commit whose parent is the previous tip (a
  fast-forward, never a force-push). Its tree is exactly the content of
  `out/reports/package/copilot-plugin/` built from a release tag: `plugin.json`, `LICENSE`,
  `skills/` and `com.github.copilot/extensions/markdown-studio/` with its `build/` (`host.cjs`,
  `assets/`, `LICENSE`, `THIRD-PARTY-NOTICES.md`). No `.gitattributes` there: every file is a plain
  git blob, none behind Git LFS (the repository's LFS rules cover `*.png`, `*.woff2` and others,
  and an install may not fetch LFS objects). The commit message names the release tag and the
  source commit it was built from.
- **Tag `copilot-plugin-vX.Y.Z`** on each publication commit, `X.Y.Z` the package version, for
  traceability and a reproducible install.
- **The Copilot catalog** `.github/plugin/marketplace.json` points its single plugin entry at that
  branch: `"source": {"source": "github", "repo": "gsemet/markdown-okf-schema-studio", "ref": "copilot-plugin"}`.
  A branch rather than the version tag, so the catalog on `main` never names a tag that the
  version commit precedes and that does not exist yet; `copilot plugin update` follows the
  branch. If the coder's proof shows that `ref` refuses a branch, the coder stops and reports it as
  a finding (the tag form, then bumped by `scripts/version.py`, is the fallback the Chief of Staff
  decides).
- The other hosts are unchanged: `.claude-plugin/marketplace.json` and
  `.agents/plugins/marketplace.json` keep `"./"` (their clients do not use the canvas), and the
  root `plugin.json` stays where it is on `main` for them and for source builds.
- A direct install of `gsemet/markdown-okf-schema-studio` (deprecated by the CLI) still takes the
  default branch, without the build: the docs say so and point to the marketplace path.

## What changes, area by area

### Publication script

- New `scripts/copilot-plugin-publish.mjs` (the name may differ if the coder finds a closer
  existing convention; it is named in the PR). Input: a release tag `vX.Y.Z` and the folder
  `out/reports/package/copilot-plugin/` that `npm run package:copilot` built from that tag.
  It checks that the tag matches `package.json`'s version and the folder's `plugin.json` version,
  that the folder holds `com.github.copilot/extensions/markdown-studio/build/host.cjs` and
  `build/assets/`, then builds the commit with git plumbing (a temporary index, `git write-tree`,
  `git commit-tree`, the previous tip of `origin/copilot-plugin` as parent when it exists), sets
  `refs/heads/copilot-plugin` and the tag `copilot-plugin-vX.Y.Z`.
- `--dry-run` (the default) does all of that in the local repository's object store under a
  scratch ref and prints the tree's file count, size, the commit and what a push would update; it
  pushes nothing. `--push` pushes the branch (fast-forward only) and the tag, and is the only mode
  that writes outside the machine.
- Idempotent and refusing: when the tag already exists and names the same tree, it reports "already
  published" and does nothing; when the tag exists with another tree, or the remote branch is not
  an ancestor of the new commit, it fails with a message naming the tag or the branch.
- The marker `@implements_req` of the SwRS below sits on the code that builds the publication tree.

### Release workflow (`.github/workflows/release.yml`)

- A new `workflow_dispatch` input `publish`, a choice: `vsix` (default) or `copilot-plugin`.
- The existing `package` job runs only when `publish` is `vsix` or the event is a tag push: the
  dispatch from CI's `release` job (`gh workflow run release.yml ... -f tag="$TAG"`) passes no
  `publish` and behaves exactly as today.
- A new job `copilot-plugin` runs only on `workflow_dispatch` with `publish == 'copilot-plugin'`:
  it checks out the tag with the same verification as `package` (stable `vX.Y.Z`, tag commit on the
  default branch, tag equals `package.json` and lock versions), runs `npm ci --ignore-scripts`,
  `npm run package:copilot`, then the publication script with `--push`. It has
  `permissions: contents: write`, no `id-token`, a `timeout-minutes` (CI guideline rule 11), and
  does not run the `release` environment's publish steps.
- So the workflow never tags or publishes the plugin by itself: only the owner's dispatch
  `gh workflow run release.yml --ref main -f tag=vX.Y.Z -f publish=copilot-plugin` does. This PR
  prepares it; the owner approves and runs the first publication (answer 4).
- A recipe for the local dry run, `just copilot-plugin-publish TAG` (dry run), so the job's logic
  runs locally (CI guideline rule 2). The workflow calls the script, not inline logic.

### Plugin metadata

- `plugin.json` and the entry of `.github/plugin/marketplace.json`: the description names the
  `markdown-studio` canvas besides the two skills (for example "Agent plugin with two skills ... and
  a Markdown Studio canvas for GitHub Copilot App ..."). `.claude-plugin/plugin.json` and
  `.codex-plugin/plugin.json` keep their description (no canvas there); if
  `test_plugin_manifests.py` requires the descriptions to be equal, the coder reports it rather
  than adding the canvas to hosts that do not have it.
- `.github/plugin/marketplace.json`: the `source` object above; `version` stays the package version,
  kept by `scripts/version.py`.

### Tests

- `test/build/test_plugin_manifests.py`:
  - `test_copilot_catalog_follows_the_copilot_cli_reference` accepts the documented `github` object
    and checks `repo` is this repository and `ref` is `copilot-plugin`.
  - `test_hosts_share_one_names_and_one_skill_tree`: the Copilot assertion changes from
    `(PLUGIN, "./")` to the `github` source. Why (constitution section 3): the Copilot catalog
    deliberately stops pointing at the source tree; the Claude and Codex assertions are unchanged.
  - The VSIX exclusion (`com.github.copilot/**` in `.vscodeignore`, `VSIX_EXCLUDED`) is kept as is.
  - A new test: no file under `com.github.copilot/extensions/markdown-studio/build/` is tracked on
    the head under test (`git ls-files`), and `.gitignore` still excludes it.
- A test of the publication script (Python under `test/build/` or Node, the coder's choice by the
  project's conventions), on a temporary git repository and a small prepared package folder (a
  prepared text for the refusal cases only, paired with the check on the real package below):
  first publication is an orphan commit whose tree equals the folder; a second is a fast-forward
  child; same tree twice is "already published"; a tag with another tree, a version mismatch and a
  missing `build/host.cjs` are refused; `--dry-run` moves neither `copilot-plugin` nor a tag.
- `test/build/test_workflows.py`: the `copilot-plugin` job runs only on a dispatch with
  `publish == 'copilot-plugin'`, has `contents: write`, a timeout, runs `package:copilot` then the
  script with `--push`; `package` is skipped on that dispatch; the CI `release` job's dispatch
  passes no `publish`. `test_release_job_keeps_dependency_install_scripts_off` also covers the new
  job.

### Documentation and skills

- `README.md` (Copilot section, ways (a) to (c)): the marketplace install gives the skills and the
  ready canvas without a build; the direct `owner/repo` install does not carry the canvas build.
  The VS Code local Copilot harness path (b) is re-read against the new `source` object and kept
  true, or its limit is stated.
- `docs/copilot-canvas.md`, "Build and enable": the install path without build first
  (`copilot plugin marketplace add gsemet/markdown-okf-schema-studio`, then
  `copilot plugin install markdown-okf-schema-studio@markdown-okf-schema-studio`, enable, reload);
  the source build and `dev:canvas` stay as the development path; the sentences "a prebuilt
  marketplace release is not provided yet" and "automatic plugin binary distribution are not
  supported" are replaced; a short note on the `copilot-plugin` branch and its tags; existing
  installs from `"./"` reinstall or update.
- `skills/review/references/copilot-canvas.md` and
  `skills/writing-for-markdown-okf-schema-studio/references/copilot-canvas.md`: the install without
  build, so an agent tells the user to install from the marketplace rather than to build. The
  writing skill stays self-contained (no link into the repository).
- `CONTRIBUTING.md` (release section) or `.agents/guidelines/release-process.guidelines.md`: the
  owner's dispatch that publishes the plugin after a release, and that it is irreversible.
- `CHANGELOG.md`: one line.

### Requirements

- SwRS-MDOKFSTUDIO-DELIV-042 gains a scenario: from a release tag, the publication builds a
  plugin tree on the `copilot-plugin` branch that holds the canvas manifest, runtime entry and
  built assets, outside `main`'s history, and refuses a tag already published with another tree.
  Its `implemented_in_files` and `tested_in_files` name the script and its test.
- StRS-MDOKFSTUDIO-DELIV-005: the rationale says the canvas is installed from the marketplace ready
  to open, without a build; the "discovers it directly from the repository" wording is corrected.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

## Out of scope

- The canvas's behaviour, its messages (the `studio_not_built` text stays for source checkouts)
  and the VS Code VSIX content.
- The Claude and Codex catalogs and manifests (beyond what the tests require).
- Publishing: the PR publishes nothing, pushes no branch or tag other than its own CR branch; the
  first publication is the owner's dispatch.
- Chaining the publication automatically to later releases (open question 2).
- A GitHub release asset, a separate marketplace repository or Git LFS for the bundle.
- The real install in Copilot App: the owner's to check (answer 3).

## Evidence

- `just preflight` passes (on Windows its static and security stages; CI runs the rest).
- The tests above pass, and each fails on the code before the change (the catalog test, the
  publication script tests, the workflow tests).
- On the head under test: `git ls-files com.github.copilot/extensions/markdown-studio/build` is
  empty; `.vscodeignore` still holds `com.github.copilot/**`; `just package` builds a VSIX
  without `com.github.copilot/` (the existing allowlist check).
- A local proof by the coder, its commands and output in the CR's `work/` folder (paths with the
  home folder written as `~`, no username):
  1. `fnm exec -- npm run package:copilot` from the head under test, then the publication script
     in dry run against it: the printed tree has `plugin.json`,
     `com.github.copilot/extensions/markdown-studio/{extension.json,extension.mjs,build/host.cjs,build/assets/}`
     and `skills/`, about 32 MB, and no LFS pointer file (no blob starting with
     `version https://git-lfs`).
  2. The dry-run commit pushed only to a local bare repository in a scratch folder; a scratch
     marketplace folder whose `.github/plugin/marketplace.json` entry points at that bare
     repository on branch `copilot-plugin` (a `url` source, the form the CLI accepts locally); then
     `copilot plugin marketplace add <scratch folder>` and
     `copilot plugin install markdown-okf-schema-studio@<scratch marketplace>`. The installed
     folder under `~/.copilot/installed-plugins/` holds `build/host.cjs` and `build/assets/`. The
     proof records how the CLI fetched (clone of the ref or not) and whether it accepted a branch
     `ref`. Afterwards the scratch plugin and marketplace are removed (`copilot plugin uninstall`,
     `copilot plugin marketplace remove`), and the owner's own install is left as it was. If the CLI
     cannot be isolated from the owner's install, the coder stops at step 1 and reports it.
  3. From the installed folder, `import("./build/host.cjs")` in Node resolves and exports
     `CanvasFiles`, `CanvasDocument` and `startCanvasServer`: the path that throws
     `studio_not_built` is not taken.
- Host matrix, one line per cell:
  - Windows, Copilot CLI 1.0.107, local bare repository: proved by the coder (steps 1 to 3).
  - macOS and Linux, Copilot CLI: not done (the publication tree is OS-independent; no run).
  - GitHub source `ref: copilot-plugin` on github.com: not done before the owner's first
    publication.
  - Copilot App, real install, `plugin:markdown-okf-schema-studio:markdown-studio` opening without
    the local wrapper `.github/extensions/markdown-studio/`: not done, the owner's check (answer 3).
- The release workflow's new job is proved by its tests only; its first real run is the owner's
  first publication. What only that run can prove: the push of `copilot-plugin` and its tag with
  the job's `GITHUB_TOKEN` (no branch rule blocking it), and the install from github.com.
- The PR body lists what is not done and the owner's dispatch command for the first publication.

## Questions for the Chief of Staff

1. Between this CR's merge and the owner's first publication, the Copilot catalog on `main` names a
   branch `copilot-plugin` that does not exist yet, so `copilot plugin install
   markdown-okf-schema-studio@markdown-okf-schema-studio` fails for everyone (skills included) for
   that time. Is that window accepted (the release CR-640 follows directly), or should the catalog
   switch land in a second, small change after the first publication?
2. After the first publication, should later releases publish the plugin in the same run (the CI
   `release` job dispatching `publish=copilot-plugin` after the VSIX), or does each publication stay
   a dispatch by the owner?
3. Existing users who installed from the `"./"` source: is a note in the docs and the release notes
   ("reinstall or `copilot plugin update`") enough, or does the owner want it tested?
