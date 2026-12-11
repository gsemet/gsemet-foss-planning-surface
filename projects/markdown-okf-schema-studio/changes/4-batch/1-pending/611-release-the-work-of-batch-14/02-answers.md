# Answers

## Request of the user (2026-12-12)

- Prepare a release CR on top of the batch-14 stack, green, so the owner finds the stack and the release pull request ready in the morning; no interruption before it is there. The full request is in `intake/request.md`.

## Settled by the Chief of Staff (2026-12-12)

- The release version: not asked. The Release driver picks it from the kind of the changes and says why in the pull request body (the chantier rule for a release; the project's "version agreed with the owner" is met by the owner's review and merge of the version pull request).
- Scope: everything merged and queued in batch-14, including the CRs added after this one, which it waits for.
- Procedure: the project's own, `.agents/guidelines/release-process.guidelines.md`, the way "The version PR on top of a stack". Release notes in `docs/releases-notes/`, the highlights the owner's earlier notes asked for (a performance fix gets a highlight with figures).
- Grant: none. The tag and the publications wait for the owner; the release driver asks for no approval before the version pull request is ready.
- The long check: the heavy run dispatched on the top branch must be green before the version pull request is marked ready; a red heavy run is fixed (fix CRs) or reported, never skipped.

## Settled after the spec (2026-12-12)

- After the owner's merge: the CR goes on, as every release CR does: the merge starts the rest of the procedure (the version run, the two registries, `04-report.md`, `retro.md`); each irreversible action still waits for the owner's approval, as the grant is none. Until the owner merges, the goal is the version pull request ready, with the heavy run green.
- Hero image: an existing capture is enough; no dedicated showcase scenario. No image shows a user name or a home folder.
- Feature clip: reuse a clip a batch-14 CR made, if one exists; otherwise ship without a clip. No new clip is made for this release.
- Issues closed by the release: listed now in the body of the version pull request, from the closing references of the stack's pull requests; checked again in `04-report.md` after the publication.

## Settled after the spec critic (2026-12-12)

- Version (critic 1): the version pull request body says plainly that the version was not agreed beforehand (a deviation from step 1 of the release process, made at the owner's request), that it is a proposal, and that only the owner's word changes it.
- Red heavy job of the version push (critic 2), from the owner's own words "every irreversible action (tag, publication) waits for the owner": the Release driver does not re-run the failed jobs alone, because that re-run tags and publishes; it reports the red job with its diagnosis and re-runs only on the owner's approval.
- Owner's remarks applied (critic 3): the version commit is amended, the pull request goes back to draft, the heavy run is dispatched again on the new head, and it is marked ready again only when that run is green (the guideline's letter).
- Version files (critic 4): section 5.1 and the evidence name `package.json`, `package-lock.json`, the three plugin manifests (`plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`) and the Copilot catalog entry `.github/plugin/marketplace.json`, as `scripts/version.py` updates them.
- Section 2 (critic 5): "steps 1 to 9 of The steps of a release (step 7 is the owner's)", and it names both recovery sections of CONTRIBUTING.md.
- Several clips (critic 6): the driver takes the clip of the first highlight, names the others in the body, and the owner may swap it at review.
- Figures (critic 7): a figure is taken from a CR's report only when that report gives a before and an after; otherwise it is said to be an estimate, or the change goes without a figure and the body says why. The report of CR-592 in `docs/performance/` was measured before the fixes and is not a figure of them.
