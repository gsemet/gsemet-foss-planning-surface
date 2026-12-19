# Intent

Validate the owner's PR #742 ("feat: add Markdown Studio canvas for GitHub Copilot App") at its
pushed head, the way CR-613 validated PR 706: a Verifier proves that it does what its description says,
CI at the head is green, the PR respects the project guidelines (requirements and markers, CHANGELOG
line, PR body). Small fixes the Verifier finds are listed to the owner, not written by this CR unless
the owner says so.

The CR does not start until the owner says the PR is ready (it is a draft now). The owner's branch is
not a chantier branch: never push to it; ask before any rebase onto main.
The CR sits in the stack directly before the release CR (CR-640).
