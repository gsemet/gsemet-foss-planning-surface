# The release comments on the issues it closes by itself

## Goal

When a release is published, every issue it closes gets one fixed "Released in" comment, posted by the
release workflow and not by hand. Today this is step 9 of the release procedure: the agent drafts the comments,
the owner approves the list, and the Chief of Staff posts them one by one. After this change, the owner has
approved the fixed text once for every release. The workflow finds the issues, posts the text once per issue,
never posts it twice, and says in its run summary what it did, including when no issue was closed.

## The fixed text (owner's decision, Q2)

The comment body is the text the owner approved once, for every release, followed by a hidden marker:

```
Released in <version>: <release URL>

<!-- release-comment:<version> -->
```

- `<release URL>` is `https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/vX.Y.Z`.
- `<version>` is written without the `v`, for example `1.19.0`, both in the text and in the marker (Q9).
  For 1.19.0, the comment reads "Released in 1.19.0:
  https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.19.0" and its marker is
  `<!-- release-comment:1.19.0 -->`.
- The rule "only text the owner approved goes on a tracker issue" still holds for every other text. This
  fixed text is the one approved exception, and both guidelines say so (see "Guidelines").

## What changes

### A new script: `scripts/release_comments.py`

A Python script like `scripts/select_e2e_run.py`, which calls `gh api` through `subprocess`. It runs in the
release workflow and also locally (Q1), as `uv run --no-sync python scripts/release_comments.py vX.Y.Z
[--dry-run]`, with `gh` authenticated (`GH_TOKEN` in CI).

1. **The range.** It takes a stable `vX.Y.Z` tag and refuses anything else. The previous tag is the highest
   stable `vX.Y.Z` tag below it. The range is `<previous tag>..<tag>` of the checkout (a full clone, with tags).
2. **The pull requests (Q3).** It lists every PR merged in that range: the merged PRs linked to the commits of
   the range (`repos/{owner}/{repo}/commits/{sha}/pulls`), each counted once. This finds the PRs of a rebase
   merge as well. It does not read the planning surface's `issue:` lines: the PR bodies carry
   "Closes #n".
3. **The issues (Q3, Q5).** For each PR it reads `closingIssuesReferences`, the same data
   `gh pr view <n> --json closingIssuesReferences` returns, and keeps each issue once. Then:
   - an issue of another repository gets no comment and is listed as skipped, with that reason;
   - an issue that is open again gets no comment and is listed as skipped, with that reason (Q5);
   - an issue that already has a "Released in" comment for this version gets no comment and is listed as
     skipped, with that reason. That comment may be automatic (it contains the marker
     `<!-- release-comment:<version> -->`) or manual (it contains "Released in" and this release's URL).
     A comment from an earlier release does not count: that issue still gets this release's comment (Q4).
4. **Posting (Q4, Q7).** It posts the fixed text on each remaining issue. If a post fails, the script writes a
   GitHub Actions warning (`::warning::`) naming the issue and the error, carries on with the other issues,
   and still exits 0: the run does not go red. Running the script again posts nothing twice, because of the
   marker check.
5. **A list that cannot be read (Q10).** If steps 2 or 3 fail before any post (a `gh api` error or malformed
   data), the script writes a warning, posts nothing and exits 0: the run stays green. Its report says that the
   list could not be read and gives the local command
   `uv run --no-sync python scripts/release_comments.py vX.Y.Z --dry-run`, with the real tag. The Chief of
   Staff then runs the script by hand.
6. **The report (Q6).** It writes a Markdown report to `$GITHUB_STEP_SUMMARY` when that variable is set, and
   to standard output in every case:
   - the range and the PRs it read;
   - the issues commented, each with its link;
   - the issues skipped, each with its reason;
   - the comments that failed, each with the exact text to post by hand;
   - when no PR of the range closes an issue, the line "No issue was closed by this release.";
   - when the list could not be read, that line and the local `--dry-run` command (Q10).
7. **Dry run (Q8).** `--dry-run` does steps 1 to 3 and prints the report with the text each issue would get.
   It posts nothing and sends no write request.

### The release workflow: `.github/workflows/release.yml` (Q1, Q5, Q11, Q12)

- A new job, for example `comment-issues`, with `needs: package`: it runs only once the `package` job
  (Marketplace, GitHub release, Open VSX) has succeeded. `needs: package` stays like this even when only the
  Open VSX step failed after the GitHub release exists: running the script by hand after the recovery is enough
  (Q11).
- The job runs outside the `release` environment (it has no `environment:` key), because it only needs
  `GITHUB_TOKEN` with `issues: write` (Q12).
- Its own `permissions:` give `issues: write` and nothing more than the read access the script needs
  (`contents: read`, and `pull-requests: read` for the PR data). Only this job has `issues: write`.
  Everything else in `release.yml` stays as it is: the workflow's `contents: read` default, and the `package`
  job's permissions, environment and steps.
- It checks out with `fetch-depth: 0`, tags included, and `persist-credentials: false`, like `package`. It
  runs the script of the workflow's own ref (`github.sha`), so the version push dispatch runs the script from
  `main`, as the notes script does. It uses `actions/setup-python` or `astral-sh/setup-uv`, pinned to a
  commit SHA with the tag in a comment (`test_actions_are_pinned_to_a_commit_sha_with_the_tag_in_a_comment`).
  The script gets `RELEASE_TAG` (`inputs.tag || github.ref_name`) and `GH_TOKEN: ${{ github.token }}`.
- It runs on a tag push and on a dispatch, with no other condition. The `concurrency` group of the workflow
  is unchanged.

### Tests

- `test/build/test_release_comments.py` (new), added to the `release-tests` recipe of the `justfile`. It
  replaces `gh` with recorded answers: no network, nothing posted. It covers:
  - the range from the previous stable tag, and a refused tag;
  - PRs read once each, and issues read once each when two PRs close the same issue;
  - the text and the marker, with the version written without the `v`;
  - the skip for each reason: another repository, open again, an automatic comment for this version, a manual
    comment for this version;
  - an earlier release's comment, which does not cause a skip;
  - a second run that posts nothing;
  - a failed post: a warning, the other issues still commented, exit 0, and the failure with its text in the
    report;
  - a list that cannot be read: a warning, nothing posted, exit 0, and the report with that line and the
    `--dry-run` command;
  - the "No issue was closed by this release." line;
  - `--dry-run`, which sends no write request;
  - the report written to `$GITHUB_STEP_SUMMARY`.
- `test/build/test_workflows.py`: tests that read `.github/workflows/release.yml` from the repository at the
  head under test, not a copy, and check that:
  - the new job needs `package`;
  - the new job has no `environment:` key;
  - only this job has `issues: write`;
  - the permissions of the `package` job and the workflow's default permissions are unchanged;
  - its checkout keeps `persist-credentials: false` (extend `test_release_checkout_does_not_persist_credentials`
    to every job of `release.yml`);
  - it runs `scripts/release_comments.py` with the release tag and no `--dry-run`.

### Requirements (okfreq)

Following `requirements/guidelines/project.guidelines.md` ("During a change"), the behaviour gets a new SwRS
in the `delivery` scope, deriving from `StRS-MDOKFSTUDIO-DELIV-002` ("A maintainer ships a version after green
checks and reviewed notes"). okfreq gives it the next free `SwRS-MDOKFSTUDIO-DELIV-NNN` id
(`just requirements-ids-check`). It has scenarios for:

- the nominal post;
- the skips and a second run;
- a failed post, a list that cannot be read, and an empty release.

The behaviour also needs:

- `@implements_req` markers in `scripts/release_comments.py` and `@tests_req` markers in both test files;
- `just requirements-update`;
- a dated entry in `requirements/tiers/log.md`.

### Guidelines

- `.agents/guidelines/release-process.guidelines.md`:
  - Step 8: the list of closed issues in `04-report.md` is copied from the run summary of the
    `comment-issues` job: the issues commented, the issues skipped, the failed posts, or "No issue was closed
    by this release". It is no longer gathered by hand from `gh pr view` and the `issue:` lines.
  - Step 9 is rewritten:
    - the workflow posts the fixed text, which the owner approved once for every release;
    - no list is drafted and no approval is asked;
    - the Chief of Staff reads the run summary and reads back one posted comment;
    - each failed post is posted by hand with `gh issue comment`, with the same fixed text and marker;
    - when the run summary says that the list could not be read, the Chief of Staff runs the script by hand,
      first with `--dry-run`, then without it;
    - the dry run is named as the way to check the list before a release.
  - The recovery step says what to do when the `package` job failed and the comments job was skipped
    (Q11): after the publication is recovered, the Chief of Staff runs
    `uv run --no-sync python scripts/release_comments.py vX.Y.Z` by hand.
- `.agents/guidelines/change-requests-lifecycle.guidelines.md` ("Planning a release", lines 217-219):
  - the "Released in" comments are posted by the release workflow with the text the owner approved once;
  - only the Chief of Staff posts any other text on a tracker issue, and only text the owner approved.
- `CONTRIBUTING.md` "Recovery and Release Notes", if it describes the manual comments, follows the same wording.
- `AGENTS.md`: no new `just` target, so the "Main targets" list is unchanged.

## Out of scope

- Reading the planning surface's `issue:` lines (Q3).
- Comments on issues of other repositories, and on issues that are open again (Q5): they are listed, not
  commented.
- Any other text on a tracker issue: it still needs the owner's approval.
- Closing, reopening or labelling issues.
- Running the job when the `package` job failed (Q11), and running it in the `release` environment (Q12).
- A post before a real release: nothing is posted to a real issue by this CR's tests or checks. The first real
  post is at the next release, which is the owner's word (Q8, floor 6).
- Changes to the `package` job, to the notes, the VSIX or the publication steps.

## Evidence

1. `just release-tests` passes, with `test/build/test_release_comments.py` and the new tests in
   `test/build/test_workflows.py`. Paste their pass lines.
2. The dry run against the 1.18.0 range, run locally from the branch with an authenticated `gh`:
   `uv run --no-sync python scripts/release_comments.py v1.18.0 --dry-run`. Paste its output in the PR:
   - the range `v1.17.0..v1.18.0` and the PRs read;
   - each issue with the text it would get (`Released in 1.18.0: ...`) or its skip reason.

   Issues that already have a manual "Released in" comment for 1.18.0 show as skipped: compare them with the
   comments on those issues. Confirm that no comment was posted.
3. `just requirements-lint` and `just requirements-ids-check` pass with the new SwRS.
4. The diff of `.github/workflows/release.yml` shows a new job with no `environment:` key, and leaves the
   `package` job and the top-level `permissions` unchanged.
5. `just preflight` passes (on Windows, its static and security stages; CI runs the others).
6. The job's first real run, at the next release, is the only proof of the real token, permissions and posting.
   That run is outside this CR: the release report of the next release records it.

## Decisions taken after the grill

Q9 to Q12 are the Chief of Staff's answers of 2026-12-21 to this specification's open questions:

- Q9: the version is written without the `v`.
- Q10: a list that cannot be read gives a warning and a green run.
- Q11: `needs: package` is unchanged, and the script is run by hand after a recovery.
- Q12: the job runs outside the `release` environment.

No question is open.
