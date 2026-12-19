## Summary

Version 1.18.0 of Markdown OKF-Schema Studio. It is a minor version: new behaviour (the Collaborative Flavored Markdown specification, movable comment edges, closer GitHub Markdown, more palette buttons, much less work per edit on large documents) and no break. The release notes and the announcement thread are rendered below, from the files of this pull request.

## Deliverables

- `just version 1.18.0` applied: `package.json`, `package-lock.json`, the plugin manifests and the Copilot catalog entries.
- `CHANGELOG.md` heading `## 1.18.0` over the lines of `## Unreleased`, plus the lines the release found missing.
- Release folder `docs/releases-notes/2026-12-18-v1.18.0/`: `release-notes.md`, `tweet.md` and four images.
- Performance highlight with figures, taken from the performance report of 2026-12-19 only (one Windows campaign, 3 launches pooled per document; its load caveat and gaps are in the notes).
- Issues closed by this release: #605 (PR #742).
- No picture for the performance highlight: times and counters have nothing to show. No picture for the Copilot canvas, the palette buttons or the GFM gaps: smaller changes, not highlights.
- No figure for the render of large documents (#709), the edit-mode handles (#722), the comment actions in place (#716) and the paragraph labels (#710): their pull requests give no before and after.
- Clip: none. Embedding API: unchanged, no section.

## Blast radius

Grade: 2. A version commit touches the version files, the changelog and a docs folder, no source code. The risk is the release itself (tag, publication), which waits for the owner; before the merge a plain revert restores the previous state.

## Autonomous decisions

- The minor version 1.18.0 was kept: no commit of the stack carries a break.
- The performance section quotes one measured campaign only and names its gaps rather than claim more.

## Known gaps

- **UNVERIFIED:** the heavy CI run on this head is not done yet; the version pull request stays draft until it is green.
- Six scenarios of the delivery requirements differ on the new requirements site and are accepted for 1.18.0 (DELIV-001 S1 plain code excerpts; DELIV-001 S3 and DELIV-011 S2 a missing or invalid report stops a hand-run `npm run site`; DELIV-014 S3 a diagram error comes from the chunks step; DELIV-036 S2 no waived badge in the project's coverage mode; DELIV-008 S4 a map at 84.97 percent where the requirement asks at least 85). A fix is planned for the next batch.
- Performance: the thread journey (Reply, Resolve, Reopen, Delete) is not measured; saving a comment on a 2 MB document with threads still reloads the page; the compose box got slower (420 to 487 ms).
- Canvas in GitHub Copilot App: installing it from the Copilot marketplace does not work yet.
- The release workflow stays a manual dispatch for later releases and the symlink refusal has no test (gaps of PR #746).

<details>
<summary>Details</summary>

## Changes

The version commit and the release folder only; every other change of 1.18.0 is a pull request of the stack or already on `main`.

## Impacts

Users see the version and the release notes at publication. No other behaviour changes in this pull request.

## Test plan

- [ ] No behaviour change in this pull request
- [ ] Requirements: none touched
- [x] Changelog: `## 1.18.0` carries every user-facing line of the release
- [ ] Local gates at `19f32936`: `just release-notes-check` pass; `just check` passed on every step except `unit`, which did not finish in the tool's time limit and runs in CI
- [ ] Review: no pass cited yet in this body
- [ ] Verified: not yet
- [ ] CI green: not yet; heavy run to dispatch once the stack below is final

</details>

## Internal references

CR-640. Stack: CR-645 (PR 750), CR-646 (PR 751), this release. left out: CR-636, for the next batch. Hero image: hero-cfm.png from the CFM social card.
