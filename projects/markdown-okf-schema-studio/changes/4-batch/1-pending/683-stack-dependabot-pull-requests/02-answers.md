# Answers

Short name: `dependabot-stack`

The owner (2026-12-25, Chief of Staff session): rebase the open Dependabot pull requests into one
stack. This is the owner's word to rebase and force-push (with lease) the four Dependabot branches and
to change their base branch.

Routine points (Chief of Staff): rebase only, never a merge commit. Keep the four pull requests (one
stack, one PR per update); do not squash them into a new one. Order them so that the lowest ones are the
least risky. Each must be green at its head; a red check caused by an update is fixed in that update's
pull request, or the update is left out of the stack and reported with its error. Commit messages follow
the project's commit guideline if the checks require it. The owner merges.

Spec critic: not due (dependency updates only).

Destination: running batch batch-16.

## Spec questions (2026-12-25)

1. Stop Dependabot from splitting the Playwright pair (npm `playwright-core` and Python `playwright`)? Owner: **"Dans cette stack"**: the Dependabot configuration change is part of one of the four pull requests.

Decided by the Chief of Staff:
2. The real VS Code jobs run once on the top branch before the owner merges.
3. If reference pictures change, the owner sees before and after before they are accepted.
4. The pull request bodies follow the project template (CI rule 10), keeping the Dependabot release information below it.
