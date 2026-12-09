# Intent

The owner, 2026-12-09: a pull request of chantier must contain screenshots. Chantier needs a screenshot system, above all when a change touches what the user sees. Today the owner does not get the good-looking screenshots they have in the markdown-okf-schema-studio project.

## What already exists

- chantier: `pr-template.md` says "Screenshots are attached with the forge's own CLI (a link into a commit of the branch is lost at a restack)". The Verifier card and the QA Driver card forbid an image showing the username or home folder. AGENTS.md owes one screenshot of the CR board pane from a real session at the PR's head (a change to the pane). `docs/` holds a few board screenshots, taken by hand.
- markdown-okf-schema-studio (reference): the Verifier takes before (on a detached worktree of the base) and after (at the pushed head) screenshots from a targeted run of the scenarios that show the change, or from CI's visual artifacts, light and dark when themes matter; they sit in `work/verifier/evidence/`; the agent opening the PR pushes them as raw blobs to a side branch `<change branch>-assets` and links the raw URLs in the PR's Impacts section; the Verifier fails a body whose Impacts has neither screenshots nor "No visual change" with its reason. A site gallery with stable capture ids.

## Record of the grill

See `02-answers.md`.
