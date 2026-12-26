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

Maintainer steps in the GitHub settings. Neither is done by this pull request, and neither was done when it was read on 2026-12-26:

1. Before the first dry run, restrict the environment `release` to the branch `main` and the tags `v*`.
2. At any time, delete the secrets `VSCE_PAT` and `COPILOT_GITHUB_TOKEN` from that environment.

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
- **UNVERIFIED:** the build job on a GitHub runner (the dry run), its artifact and checksums; the file check replayed on that artifact; that the dry run publishes nothing; that the artifact's files are those release 1.18.0 attached. The dry run waits for the first maintainer step above.
- Only the next release proves the first steps of `publish` on the runner (tool install, artifact download, checksums passed between jobs, file check), the OIDC exchange with both registries, the writing of the GitHub release and the comments on closed issues. A failure in those first steps publishes nothing.

## Test plan

- [x] New or changed tests: `test/build/test_release_split.py`; the release tests of this pull request, run on a copy of the base tree, report 34 failures (at 6af9f9f), and `just release-tests` passes 1016 tests at 6af9f9f
- [x] Requirements: one software requirement (SwRS) added, two updated, markers in tests, `just requirements-update`; `just requirements-lint` passes at 6af9f9f
- [x] Changelog: no user-facing change
- [x] Local gates at 6af9f9f: `just check`, where every step passed but one timing test of the review skill (untouched here) under load; `just release-tests` run again passes 1016 tests
- [x] Publish tools from their own lock: `npm ci --ignore-scripts` from an empty folder, also with `--os=linux --cpu=x64`, and `actionlint` on `release.yml` reports nothing on either side (at 6af9f9f)
- [x] Review: approved at 6af9f9f
- [x] CI green at 6af9f9f: every required job passes; the jobs that need a real VS Code window do not run on a pull request

🤖 Generated with [Claude Code](https://claude.com/claude-code)
