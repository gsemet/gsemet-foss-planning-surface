# The release comments on the issues it closes by itself

Source: owner, 2026-12-19, after release 1.18.0.

The release procedure asks for a comment "Released in <release URL>" on every issue closed by the release, posted by
hand after one owner approval of the list.

Wanted: the release workflow (or a step after it) lists the issues closed by the pull requests of the release
(`closingIssuesReferences` and the `issue:` lines of the changes) and posts the comment itself, once per issue, safe
to re-run (no duplicate comment). Say in the release report when no issue was closed. Update the release procedure.
