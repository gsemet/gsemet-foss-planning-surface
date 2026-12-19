## Summary

Version 1.18.0 of Markdown OKF-Schema Studio. It is a minor version: new behaviour (the Collaborative Flavored Markdown specification, movable comment edges, closer GitHub Markdown, more palette buttons, much less work per edit on large documents) and no break. The release notes and the announcement thread are rendered below, from the files of this pull request.

## Deliverables

- `just version 1.18.0` applied: `package.json`, `package-lock.json`, the plugin manifests and the Copilot catalog entries.
- `CHANGELOG.md` heading `## 1.18.0` over the lines of `## Unreleased`, plus the lines the release found missing.
- Release folder `docs/releases-notes/2026-12-18-v1.18.0/`: `release-notes.md`, `tweet.md` and four images.
- Performance highlight with figures, taken from the performance report of 2026-12-20 only (one Windows campaign, 3 launches pooled per document; its load caveat and gaps are in the notes).
- Issues closed by this release: #605 (PR #742).
- Performance highlight: a before and after figures table and one chart picture built from the same medians. No picture yet for the Copilot canvas (placeholder), the palette buttons or the GFM gaps: smaller changes, not highlights.
- No figure for the render of large documents (#709), the edit-mode handles (#722), the comment actions in place (#716) and the paragraph labels (#710): their pull requests give no before and after.
- Clip: none. Embedding API: unchanged, no section.

## Blast radius

Grade: 2. A version commit touches the version files, the changelog and a docs folder, no source code. The risk is the release itself (tag, publication), which waits for the owner; before the merge a plain revert restores the previous state.

## Autonomous decisions

- The minor version 1.18.0 was kept: no commit of the stack carries a break.
- The performance section quotes one measured campaign only and names its gaps rather than claim more.

## Known gaps

- Performance, one campaign run not repeated, on one Windows machine, 11 of 16 launches began at or above the 20 percent load target; no profile was taken. On the 2 MB document with 400 threads the compose box, saving a comment, the source-editor keystroke, opening a block, the edit-mode toggle and leaving edit mode are still over their limits, and the first thread action, Reply and Delete are over 500 ms; saving a comment with threads still reloads the page; the compose box got slower (420 to 487 ms).
- Six scenarios of the delivery requirements differ on the new requirements site and are accepted for 1.18.0 (DELIV-001 S1 plain code excerpts; DELIV-001 S3 and DELIV-011 S2 a missing or invalid report stops a hand-run `npm run site`; DELIV-014 S3 a diagram error comes from the chunks step; DELIV-036 S2 no waived badge in the project's coverage mode; DELIV-008 S4 a map at 84.97 percent where the requirement asks at least 85). A fix is filed for the next batch.
- Canvas in GitHub Copilot App: installing it from the Copilot marketplace does not work yet; it is verified on macOS, Windows and Linux need platform runs. Its three screenshots, sent by the owner, are in the notes.
- The release workflow stays a manual dispatch for later releases and the symlink refusal has no test (gaps of PR #746).

<details>
<summary>Details</summary>

## Changes

The version commit and the release folder only; every other change of 1.18.0 is a pull request of the stack or already on `main`.

## Impacts

Users see the version and the release notes at publication. No other behaviour changes in this pull request.

## Test plan

- [x] No behaviour change in this pull request
- [x] Requirements: none touched
- [x] Changelog: `## 1.18.0` carries every user-facing line of the release
- [x] Local gates at `96ee895`: `just release-notes-check` pass; the other checks (`just check`, integration, acceptance, perf, stress, visual, embed) ran in the CI run below
- [x] Review: pass approved at `c10e98ca`, committed as `96ee895` (version commit amended)
- [x] Verified: VERIFIED at `96ee895`
- [x] CI green: heavy run 50539972560 (workflow_dispatch, heavy=true) at `96ee895`: every job passed; the pull_request run at that head lists 12 pass, 10 skipping (the heavy jobs, run by the dispatch)

</details>

## Internal references

CR-640. Stack: CR-647 (PR 753, test fix, open, targets main), CR-645 (PR 750, bff19da), CR-646 (PR 751, da431c1), this release (PR 752). left out: CR-636, for the next batch. Hero image: hero-cfm.png from the CFM social card.
