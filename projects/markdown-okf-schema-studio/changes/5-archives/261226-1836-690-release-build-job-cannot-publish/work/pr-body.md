## Summary

One job of the release workflow built the extension and published it, so any build dependency could ask for the token that publishes to the VS Code Marketplace and to Open VSX. The build now runs in a job with no publishing rights, and a second job publishes the files the first one made, after checking them.

## Deliverables

```mermaid
flowchart LR
  subgraph package["package: contents read only"]
    build["npm ci, tag checks, build"] --> files["release files + sha256 list"]
  end
  subgraph publish["publish: environment release, OIDC"]
    check["check every sha256"] --> mkt["VS Code Marketplace"] --> gh["GitHub release"] --> ovsx["Open VSX"]
  end
  files -- artifact --> check
  files -- "checksums (job output)" --> check
  publish --> comments["comment-issues"]
```

| | Before | After |
| --- | --- | --- |
| Job that runs the build | holds the OIDC token and writes releases | `contents: read`, no environment |
| Job that holds the token | installs the whole project lock | installs only the publish tools, from their own lock, with install scripts off |
| Dry run | none | `gh workflow run release.yml --ref <branch> -f tag=<existing tag> -f dry_run=true` builds and publishes nothing |

The published files, their destinations and the order of publication are unchanged.

## Changes

- `.github/workflows/release.yml`: `package` gathers the VSIX, the embeddable Studio package, the release notes and their images, and hands over their sha256 list as a job output. `publish` fails on a changed, missing or extra file and on an empty list, then publishes. `comment-issues` follows `publish`. New input `dry_run`, off by default, skips `publish`.
- `.github/release-tools/`: a private `package.json` and lock holding `@vscode/vsce` and `ovsx` at exact versions, covered by Dependabot and `just update`. `ovsx` leaves the root lock.
- `CONTRIBUTING.md` and the release guideline: the two jobs, what to do when a job fails, and the manual publication commands, which now run from `.github/release-tools/`.
- Existing release tests named the job `package` for the publication steps or listed the jobs of the workflow. They now point to `publish` and keep their intent, because the publication moved there.
- The `release-notes` artifact upload of `package` overwrites its earlier copy, so a failed build job can be run again.
- CI guideline, rule 1 ("no inline scripts beyond these calls"): a named exception for the checksums and the file check of `release.yml`, which also covers the three inline steps the workflow already had. The publishing job runs no project script, so the check cannot move to the `justfile` or to `scripts/`, and both halves of the hand-over are read and tested together.

## Impacts

No visible change: users get the same release files.

Maintainer steps in the GitHub settings, not made by this pull request (read on 2026-12-26):

1. **Done:** the environment `release` is restricted to the branch `main` and the tags `v*`. This was needed before the first dry run.
2. **Not done:** at any time, delete the secrets `VSCE_PAT` and `COPILOT_GITHUB_TOKEN` from that environment.

The release works before and after these steps.

## Blast radius

Grade: 3. It changes how releases are published. A plain revert restores the single job; a failure of the new hand-over shows only at the next release, before anything is published.

## Autonomous decisions

- The `release-notes` upload gets `overwrite: true`: without it, running a failed `package` job again could collide with the artifact of the first attempt.
- `ovsx` is locked at 1.5.0, the version the root lock held when this change was written.

## Known gaps

- The checksums protect the hand-over between the jobs, not the content of the build: a compromised build dependency can still alter the VSIX it builds.
- The job that holds the token still installs and runs the third-party packages of the publish tools: `npm ci` adds 164 of them on a Linux x64 install (their lock lists 195 entries, all platforms included).
- The `tag` job of `ci.yml` and `copilot-plugin-candidate.yml` still run project code in a job that can write to the repository; they are not changed here.
- Only the next release proves the first steps of `publish` on the runner (tool install, artifact download, checksums passed between jobs, file check), the OIDC exchange with both registries, the writing of the GitHub release and the comments on closed issues. A failure in those first steps publishes nothing.

## Test plan

- [x] Dry run on GitHub at 789b81a, before the branch was rebased; `release.yml` and the publish tools are the same at a5698cc ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/51950645619), tag `v1.18.0`): `package` green, `publish` and `comment-issues` skipped, artifact and checksums produced
- [x] File check of `release.yml` replayed on that artifact: passes on the downloaded files and fails once one byte of the VSIX is changed (run in Git Bash, with `sha256sum --text` for the Linux line format)
- [x] The dry run published nothing: body, assets and update times of release v1.18.0 are identical before and after; the artifact's files, the notes aside, have the names of the files of that release
- [x] New or changed tests: `test/build/test_release_split.py`; the release tests of this pull request, run on a copy of the base tree, report 34 failures (at a5698cc)
- [x] Requirements: one software requirement (SwRS) added, two updated, markers in tests, `just requirements-update`; `just requirements-lint` passes in CI at a5698cc
- [x] Changelog: no user-facing change
- [x] Local gates at a5698cc: `just release-tests` passes 1016 tests
- [x] Publish tools from their own lock: `npm ci --ignore-scripts` from an empty folder, also with `--os=linux --cpu=x64`, and `actionlint` reports nothing on `release.yml`, on the base branch or on this one (run at 789b81a; these files are the same at a5698cc)
- [x] Review: approved at a5698cc
- [x] CI green at a5698cc: every required job passes; the jobs that need a real VS Code window do not run on a pull request

🤖 Generated with [Claude Code](https://claude.com/claude-code)
