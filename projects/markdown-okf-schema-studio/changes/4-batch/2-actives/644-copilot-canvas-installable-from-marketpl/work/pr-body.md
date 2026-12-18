## Summary

The Markdown Studio canvas for GitHub Copilot only opens when its bundle has been built (`npm run build:canvas`, about 32 MB). That bundle must stay out of `main`, so a marketplace install of the plugin gives users the skills but the canvas fails with `studio_not_built`.

This change prepares a way to publish the plugin with its canvas already built, on a separate `copilot-plugin` branch that is never merged into `main`. It publishes nothing itself: the first publication is the owner's, by a manual dispatch of the release workflow.

This PR follows the merge of the Copilot canvas PR (#742) and builds on it.

## Deliverables

```mermaid
flowchart LR
  T[release tag vX.Y.Z] --> P[npm run package:copilot]
  P --> F[out/reports/package/copilot-plugin/]
  F --> S[scripts/copilot-plugin-publish.mjs]
  S -->|orphan first commit, then fast-forward children| B[branch copilot-plugin]
  S --> G[tag copilot-plugin-vX.Y.Z]
  M[main: sources, no build] -. never merged .- B
```

- `scripts/copilot-plugin-publish.mjs`: builds the plugin tree with git plumbing (temporary index, `commit-tree`), as an orphan commit the first time and a child of the previous tip afterwards. Dry run by default (scratch ref, pushes nothing); `--push` pushes the branch and the tag in one atomic push. It refuses a tag already published with another tree, a version that does not match `package.json`, a missing `build/host.cjs` or `build/assets/`, a symlink, a Git LFS pointer, and a branch that is not a fast-forward.
- `.github/workflows/release.yml`: a `publish` input (`vsix`, the default, or `copilot-plugin`) and a job `copilot-plugin`, which runs only on that manual dispatch. The existing VSIX release, including the dispatch made by CI, behaves as before.
- `just copilot-plugin-publish TAG`: the same logic as a local dry run.
- Documentation, both skills' Copilot canvas references, and the plugin description now say how the canvas is installed; the owner's dispatch command is in the release guideline.

The owner's first publication, after a release tag exists:

```text
gh workflow run release.yml --ref main -f tag=vX.Y.Z -f publish=copilot-plugin
```

## Changes

- New publication script and its tests (`test/build/test_copilot_plugin_publish.py`, 15 tests on temporary repositories, plus one on the real package that skips when it was not built).
- Release workflow job and input, with their tests in `test/build/test_release_copilot_plugin_job.py` (`test_workflows.py` was already at the file size limit).
- `plugin.json` and the Copilot catalog entry: the description names the canvas. The Claude and Codex manifests are unchanged.
- `test/build/test_plugin_manifests.py`: the Copilot catalog test accepts the documented `github` source object with `ref: copilot-plugin`, and a new test checks that no file of the canvas build is tracked and that `.gitignore` still excludes it.
- Requirements: SwRS-MDOKFSTUDIO-DELIV-042 gains the publication scenario; StRS-MDOKFSTUDIO-DELIV-005 now says the canvas is installed from the marketplace without a build.
- `README.md`, `docs/copilot-canvas.md`, `CONTRIBUTING.md`, the release guideline and `CHANGELOG.md`.

## Impacts

No visual change. Nothing reaches users until the owner publishes the branch and a follow-up change points the Copilot catalog at it. Until then, installing from the marketplace gives the skills only, as today; the documentation says so.

## Blast radius

Grade: 2. The change touches the release workflow and the plugin manifests, but the new job runs only on a manual dispatch and the default release path is unchanged. A plain `git revert` removes it; once published, the `copilot-plugin` branch and its tags are not undone by a revert.

## Autonomous decisions

- The catalog `.github/plugin/marketplace.json` keeps `"./"` (description only) in this PR, so a marketplace install keeps working between this merge and the first publication. Switching it to the `copilot-plugin` branch is a follow-up after that publication; `test_plugin_manifests.py` already accepts both forms.
- The workflow tests are in a new file because `test_workflows.py` would exceed the 1500-line limit of the repository.

## Known gaps

- The first marketplace install of the plugin from the branch is not possible until the follow-up change switches the catalog.
- The `copilot-plugin` job and its push with `GITHUB_TOKEN` have never run on GitHub. **UNVERIFIED:** whether the repository's rules let that token create the branch and the tag.
- The local install proof ran on Windows with Copilot CLI 1.0.107 against a local bare repository. Not done: macOS and Linux, installation from github.com, `copilot plugin update`, and the Copilot App.
- Publication of later releases stays a manual dispatch by the owner.
- The script refuses a symlink in the package folder, but no test covers that refusal.

<details>
<summary>Details</summary>

## Human decisions

- The plugin is published to a dedicated `copilot-plugin` branch, the owner approves the first publication, and later publications stay manual dispatches.
- Existing installs from the source tree are told to reinstall or run `copilot plugin update`: documentation and changelog only, no test.
- The real install in the Copilot App is the owner's to check.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `0945a77`: `just check` steps all pass except `unit`, which does not finish on this machine under load; the build, site and node-services unit subset: 667 pass, 0 fail, 4 skipped; the local install proof with Copilot CLI 1.0.107 against a local bare repository passes. The full `unit` step is left to CI.
- [x] Review: approved at `0945a77` (the later commit changes only the changelog line and one docs sentence, approved at `0945a77` too)
- [x] Verified at `57141c4`
- [x] CI green at `57141c4`

</details>

## Internal references

CR-644, batch-15, after CR-643.
