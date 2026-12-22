# Support the Studio editor in a GitHub Copilot App canvas

GitHub issue 605, by the owner, who asked on 2026-12-03 to implement it directly, with a branch of
his own where the development is nearly done: `origin/gsemet/copilot-canvas-prototype` (one commit,
5209792e, "chore: prototype the Studio editor in Copilot Canvas", everything under
`prototypes/copilot-canvas/`, 6 commits behind `main` on 2026-12-03). This change turns that
prototype into the first supported version the issue describes. It starts from that branch's work.

Expected behaviour: the issue's own list ([intake/request.md](intake/request.md)). It does not
require changing the review comment storage format; that change is issue 604
(`comment-threads-in-file`), made first.

formerly CR-544 of batch-11
