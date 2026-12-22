## Summary

After each release, the issues it closed were commented by hand: the maintainer's agent drafted the list, the owner approved it, and each "Released in" comment was posted one by one. This adds a `comment-issues` job to the release workflow that posts one fixed comment on each issue closed by a pull request of the release, once per issue, and writes what it did in the run summary.

## Deliverables

The comment is the text the owner approved once for every release:

```text
Released in 1.19.0: https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.19.0

<!-- release-comment:1.19.0 -->
```

- `scripts/release_comments.py vX.Y.Z [--dry-run]` finds the pull requests merged between the previous stable tag and the tag, reads the issues they close, and posts the text. It skips an issue of another repository, an issue open again, and an issue that already has the comment for this version (automatic or manual). A failed post gives a warning and the run stays green; so does a list that cannot be read. Only the version of `package.json` on `origin/main` posts; any other tag gets a dry run.
- The `comment-issues` job needs `package`, has no `environment:` key, and is the only job with `issues: write`. The `package` job and the workflow's default permissions are unchanged.
- The release, pull request and contributing guidelines describe the new step 9, the recovery cases and the one exception to "only owner-approved text on an issue".
- New requirement `SwRS-MDOKFSTUDIO-DELIV-047`.

Local dry runs from the branch (only read requests, nothing posted):

- `v1.18.0` (range `v1.17.0..v1.18.0`): would comment #605 (closed by PR #742, merged inside that range); the empty case is covered by a unit test.
- `v1.17.0`: would comment #413; reports that v1.17.0 is not the current version, so nothing is posted.
- `v1.16.0`: would comment #636; same report. Neither #413 nor #636 has a "Released in" comment yet.

## Blast radius

Grade: 2. A new CI job with write access to issues, and changes to release guidelines. The job runs only after `package` succeeded; a failed post or an unreadable pull request or issue list keeps the run green; `git revert` removes it. The first real post happens at the next release and is the only proof of the real token and permissions.

## Autonomous decisions

- The version is written without the `v`; a list that cannot be read gives a warning and a green run; `needs: package` is kept; the job runs outside the `release` environment; only the current version of `package.json` on `main` posts; the job is named `comment-issues`. The script runs in the release workflow and locally, finds the issues from each pull request's closing references, uses a hidden marker to avoid a second comment, and treats a failed post as a warning.
- The new job tests are in `test/build/test_release_comment_job.py`, because `test/build/test_workflows.py` is at its line limit. The persist-credentials test there now covers every job of `release.yml`.
- `test_release_copilot_plugin_job.py` now expects the jobs `package` and `comment-issues`; it still checks that no job publishes the plugin.

## Known gaps

- A git range that cannot be read after a green `package` job makes the script exit 1, so that run goes red. The rule that the run stays green covers only the pull request and issue lists.
- `just release-tests` has 10 failures in `test_copilot_plugin_publish.py` on the Windows machine used ("Cannot open shim file for read"); they also fail on a clean checkout of `main`.
- `--dry-run` needs an existing tag, so it checks the list before any post, not before the tag exists; the release guideline says so.
- **UNVERIFIED:** the job's real run (token, permissions, posting) before the next release.

<details>
<summary>Details</summary>

## Changes

- `scripts/release_comments.py`, `.github/workflows/release.yml` (`comment-issues`), `justfile` (`release-tests` recipe).
- Tests: `test/build/test_release_comments.py`, `test/build/test_release_comment_job.py`, `test/build/test_workflows.py`.
- Guidelines: `release-process`, `pull-request`, `change-requests-lifecycle`, `CONTRIBUTING.md`.
- Requirements: `SwRS-MDOKFSTUDIO-DELIV-047`, its markers, the log.

## Human decisions

- The owner approved the fixed text of the comment once, for every release.

## Impacts

Release maintainers no longer approve and post the comments by hand. No visual change; no user-facing change.

## Test plan

- [x] New or changed tests (the new ones and the plugin-job assertion fail on the previous code)
- [x] Requirements: SwRS added, markers in code and tests, `just requirements-update`
- [x] Changelog: no user-facing change
- [x] Local gates at `317a39d`: `just requirements-lint`, `just requirements-ids-check`, and the release, workflow and guideline-isolation tests (185 passed) pass; `just release-tests` has the 10 environment failures above
- [x] Review: approved at `317a39d` (committed as `317a39d`; carried from `fb10a8a`)
- [x] Verified at `317a39d`
- [x] CI green at `317a39d`

</details>

## Internal references

CR-659, batch-16.
