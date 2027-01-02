# Release 1.19.0: report (2027-01-01)

**State: partly published.** The VS Code Marketplace and the GitHub release carry 1.19.0. Open VSX
does not: it refused the publication.

## Tag and release

- Release PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/926 (merged by rebase).
- Tag `v1.19.0`: `e1b58718693199fa4136a93ba81be385123ab311`, created by the `tag-release` job.
- Release: https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.19.0 (published
  2027-01-01T09:35:40Z).

## CI runs

- Push CI on `main`, success:
  https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/53118156892
- Release VSIX, **failure**:
  https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/53119946121
  (`package` success; `publish` failed at "Publish to Open VSX"; `comment-issues` skipped). Not re-run.

## Open VSX refusal, exact text

> ❌  You must log in with Eclipse and sign the publisher agreement before publishing any extension.
> See the documentation for more information:
> https://github.com/eclipse/openvsx/wiki/Publishing-Extensions

## Claims

- **C12**: push run 53118156892 green, `integration (1)` to `(3)`, every `acceptance` shard,
  `stress (1)`, `stress (2)` and `perf` included. Deviation: the tag is on `e1b587186`, the last commit
  of the pushed range, not on the version commit `4a5802fd3` (`chore: version 1.19.0`). Accepted by the
  Surface CoS.
- **C13**: **not met.** The Release VSIX run is red. The GitHub release does carry the notes, the five
  images, `markdown-okf-schema-studio.vsix` and `markdown-okf-schema-studio-embed-1.19.0.tgz`.
- **C14**: **half met.** Marketplace check URL: HTTP 200, first check at 09:38:42Z, about 3 minutes
  after the publish step (09:35:33Z), and again at 09:40:29Z. Open VSX: HTTP 404.
- **C15**: met. `pages / deploy-pages` succeeded in run 53118156892; the `github-pages` deployment is at
  `e1b587186`, the tag's commit (its recorded ref is `main`).
  https://gsemet.github.io/markdown-okf-schema-studio/cfm/0.2/ answers HTTP 200.
- **C16**: this report and `retro.md`. `comment-issues` did not run: no issue has been commented yet.
  No agent posted the announcement thread.

## Issues closed by the release

Not available: `comment-issues` was skipped. It runs once `publish` succeeds.

## Left to do

1. The owner signs the Eclipse publisher agreement for the Open VSX publisher account.
2. `gh run rerun 53119946121 --failed` (CONTRIBUTING.md, "Recovery and Release Notes": the
   Marketplace step skips the version, the release body is written again from the reviewed notes).
   Never "Re-run all jobs".
3. Check Open VSX (HTTP 200), read the `comment-issues` summary, complete this report.
4. The owner posts the announcement thread
   (`docs/releases-notes/2026-12-31-v1.19.0/tweet.md`).

No feature clip in this release.
