# Answers (2026-12-21)

Intent: when a release is published, every issue it closes gets a fixed "Released in" comment. Today this is a manual step (step 9 of the release process).

- Q2 Approval (owner, with AskUserQuestion): the fixed text is approved once, for every release: "Released in <version>: <release URL>". The workflow posts it. The rule "only text the owner approved" stays for any other text. The release process guideline and the lifecycle guideline say so.
- Q1 Where it runs (Chief of Staff): a new job in `.github/workflows/release.yml`, after publication. It runs a script that can also run locally.
- Q3 Finding the issues (Chief of Staff): the `closingIssuesReferences` of every PR merged between the previous tag and this one. The planning surface's `issue:` lines are not read: the PR bodies carry "Closes #n".
- Q4 Not posting twice (Chief of Staff): the comment carries a hidden marker (`<!-- release-comment:<version> -->`). An issue that already has a "Released in" comment for this version, manual or automatic, is skipped. An earlier release's comment does not prevent this one.
- Q5 Permissions (Chief of Staff): `issues: write` on that job only, with the rest of `release.yml` unchanged. Only issues of this repository are commented. An issue that is open again is skipped and listed.
- Q6 Release report (Chief of Staff): the job's run summary lists the issues commented and skipped, or says that no issue was closed. The release CR's report copies that list.
- Q7 Failures (Chief of Staff): a comment that fails to post gives a warning, not a red run. The run summary names it, and the Chief of Staff posts it by hand with the same fixed text.
- Q9 (Chief of Staff): the version is written `1.19.0`, without the v, both in the text and in the marker.
- Q10 (Chief of Staff): when the list cannot be read, the job warns, posts nothing and stays green. The run summary says so and gives the local `--dry-run` command, and the Chief of Staff runs the script by hand.
- Q11 (Chief of Staff): `needs: package` is unchanged. After a recovered publication, running the script by hand is enough, and the recovery step of the release process says so.
- Q12 (Chief of Staff): the job runs outside the `release` environment.
- Q8 Evidence (Chief of Staff): a dry-run mode lists the issues and the text without posting. It is run against the 1.18.0 range, and the script has unit tests. Nothing is posted before a real release (floor 6: a release stays the owner's word).

## After the spec-critic (Chief of Staff, 2026-12-21)

- Q13: the job posts only for the tag of the current `package.json` version on `main`. A dispatch on an older tag runs the script in dry-run mode, reports what it would post and posts nothing. There are no retroactive comments.
- Q14: the job is named `comment-issues`.
- Q11, refined after the critic: a recovery dispatch with the existing tag posts the comments itself. The script is run by hand only when the publication was finished outside the workflow.
