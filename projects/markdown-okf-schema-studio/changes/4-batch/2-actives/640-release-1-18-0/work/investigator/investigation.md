# Investigation CR-640 release 1.18.0 (base origin/main c108dff8, tag v1.17.0)

Smallest change: one commit `chore: version 1.18.0` = `just version 1.18.0` files + `CHANGELOG.md` heading + `docs/releases-notes/<date>-v1.18.0/` (notes, tweet, images). No product code.
Questions for the user: none.
Risks:
- `scripts/version.py` commits only `VERSIONED_PATHS` (`git commit --only`): the CHANGELOG heading and the release folder are NOT in its commit; amend them in (spec 5.1 wants one commit).
- CR-636 is NOT in the release (dropped, in `3-ready`, no PR); spec sections 3 and 5.2 still list it. Name it `left out`.
- PR 706 (draft, the author's figures) is not merged; only PR 709 is. Its "-90.8%" is UNVERIFIED in the PR: never use it.
- Only 3 figured performance items exist (CR-613 PR 709, CR-632 PR 735, CR-633 PR 739); none is a user-visible time/size gain with a measured campaign (see 3).
- No clip, no embed API change, no break.
open: none

## 0. Facts
- `git log --no-merges v1.17.0..HEAD` = 73 commits (the `<sub>` count is computed at the version commit, spec 5.2). Worktree clean at c108dff8; `package.json` is 1.17.0; `node_modules` absent here (run `just dev` first, per AGENTS.md).
- Merged PRs since v1.17.0 (gh): 707 708 709 710 711 713 715 716 717 718 719 721 722 725 727 731 732 733 735 736 737 738 739 740 741 742 743 744 745. Open: 746 (CR-644, ready, not in), 747 (CR-642, draft, not in), 706 (draft, base of 709), dependabot 728-730.
- CRs in `4-batch/3-done`: 612-635, 637-639, 641, 643 (+628). Not merged: 636 (3-ready, dropped on user's word, precondition unmet: no profile/failing test), 642, 644 (actives).
- PR to CR map (from branch names): 709=613, 710=614, 716=617, 722=619, 735=632, 739=633, 736=635, 741=639, 743=638, 744=629, 731=634, 725=631, 718=618, 708=616, 711=612 (batch-14 branch, merged after v1.17.0), 742 = owner's canvas PR (no CR), 745=641, 740=628, 737=627, 738=637.

## 1. CHANGELOG `## Unreleased` and missing lines
15 bullets in `## Unreleased` (`git diff v1.17.0 HEAD -- CHANGELOG.md`). By subject: canvas (PR #742, issue #605), whole-code-block thread (CR-638, #743), comment edge grips (CR-629, #744), GFM gaps (one line, no ref), palette buttons (no ref), CFM 0.1 docs (no ref), CR-633 (#739), CR-632 (#735), CR-631 (#725), CR-619 (no PR), in-place comment actions (#716), CR-613 (#709), CR-616, CR-612 (#711), CR-618.
- Lines with no commit/PR item that `just changelog-refs` will blame: GFM gaps, palette buttons, CFM, CR-619, CR-616, CR-618, and the `#716`/`#742` lines (reference group is not `commit`-typed; `ITEM` regex accepts `PR #`/`CR-`, so lines holding them are left alone: check by running it).
- Line for CR-619 lacks `PR #722`. Lines for CR-635/CR-634 and CR-639 have no number in the text (PRs 736, 741, 731).
- feat/fix/perf commits since v1.17.0 (23) vs lines. Covered: all except the following, with my judgement:
  - `7636b0eb fix: measure the table width again after the handles are built near the view` (PR 722 body says it is part of CR-619): covered by the CR-619 line in substance, not named. Possible gap, small.
  - `0d42bec4 fix(render): keep labels and links on the chunked render` (CR-614, PR 710: a reference no longer forces a full render): no line names it; CR-613/632 lines are the nearest. Possible gap (a perf-visible fix).
  - `5ba6fcef`, `f6d3fa31` (CR-613): inside the CR-613 line. `06ceb671 fix(preview) table rules marker` and `af303b7d` (scanner): build-only, no line needed.
  - `5582c487`/`7aaaacad` (CR-612): covered. `fed8c274` (CR-639): covered by the GFM line; `2e4f9b8b`, `0b393dbd`: covered.
- docs: CR-634 line exists; CR-620..626, 630 requirements rewrites, 627/628 pruning rules, 615 test guideline: docs only, no line (by convention). Not a gap.
- Verifier: re-run the comparison (`git log --no-merges --format=%h%x20%s v1.17.0..HEAD` filtered on feat|fix|perf against the lines) and judge the two possible gaps above.

## 2. Visible changes and candidate pictures
`images/readme/` unchanged since v1.17.0 (29 pngs). No new png/gif/mp4 anywhere since v1.17.0 (`git diff --name-status v1.17.0 HEAD -- '*.png' '*.gif' '*.mp4'` empty).
Visible, with candidates:
- GFM gaps (CR-635/639): `Changed:` lines (www.example.com, `<style>`/`<script>` as text); capture exists in the CR folder (not shareable as is: check for home paths): `changes/4-batch/3-done/635-close-the-gfm-gaps/work/verifier/evidence/gfm-rendering.png`, `gfm-probe-rendering.png`.
- Palette buttons (CR-635): `.../635-close-the-gfm-gaps/work/verifier/evidence/palette-buttons-h6.png`, `palette-icon-crop.png`, `slash-alert-icons.png`, `slash-h6.png`, `slash-inline-code.png`; repo images `images/readme/toolbar-expanded.png`, `slash-menu.png` (old: before the new buttons).
- Comment edge grips (CR-629): `.../629-move-a-text-comment-edges/work/verifier/evidence/v49-text-grips-paragraph-light-900.png`, `v50 ...-dark-900.png`, `v51 ...-cell-light-900.png`, `v52 ...-cell-dark-900.png`; repo `images/readme/showcase-comment-thread.png` (old).
- CFM 0.1 spec (CR-634): `.../634-annotatable-markdown-flavour-spec/evidence/cfm-0.1-top-wide.png`, `cfm-example-*-wide.png` (1, 21, 24, 35, 43, 55). The social card `og/cfm.png` is written by the site build (`test/site/cfmSpec.ts` `CFM_CARD_IMAGE`), not committed: the Verifier or release writer must build the site to get it; the v1.17.0 folder has examples of crops (`comment-on-code-passage.png`, `comment-on-image-frames.png`).
- Whole-code-block thread outline (CR-638): capture likely in `.../638-*/work/verifier/evidence` (not checked, none found by my search of png in 638; none).
- Canvas (PR 742): no capture in the repo; Copilot App only, likely `no picture`.
- Not visible (no picture, name `no picture for`): perf items, embed schema validator (CR-612), undo in raw YAML (CR-618, could be shown but low value), radio aria (CR-631), review watcher (CR-616).
All CR evidence pngs must be checked for user name / home folder before use (floor 8).

## 3. Performance CRs, before AND after
Reports are the PR bodies (`gh pr view <n> --json body`); the CR `delivery.md` files are 153 bytes (links only). `docs/performance/2026-12-11-performance-analysis.md` is pre-batch, not usable.
- CR-613, PR 709: before AND after for the `perf` job only: "`comment-create` median 191 ms (the base, run 49086722846: 310.3 ms), `comment-selection` 17.6 ms (base 17.55 ms), elements restyled at comment creation 36 (median of 44, 36, 36; base 58)". Also states "the size of the gain is not claimed here" and "UNVERIFIED: ... the large-document campaign ... has not run; the speed and memory claims are unmeasured". Usable only for comment-create 310.3 ms to 191 ms and restyled elements 58 to 36 (a comment-creation figure, not the large-document edit claim). Note the figure is from a CI perf job on the base vs head.
- CR-614, PR 710: tests and campaign tooling; no figure. No before/after.
- CR-617, PR 716: "UNVERIFIED: no speed or memory figure is claimed. The before and after figures are unmeasured". Changelog line already says "without a figure" (commit bc94f6d0). No figure.
- CR-619, PR 722: table with Before/After in words only; "No figure: no `just perf-campaign` run was made ... no speed or memory gain is claimed". No figure.
- CR-632, PR 735: counters, "(red outputs on the previous code are in the evidence folder; **no measured campaign**)": Page parses per keystroke 1 to 0; Page parses per frontmatter refresh 1 to 0; Whole-page texts built per keystroke 1 to 0; Full plans run per keystroke 1 to 0; characters of `previewContentPatch` after a thread-only change "grows with the document" to "equal within 10 %". Counts, before and after, usable as counters (not times). Evidence also in `changes/4-batch/3-done/632-part-a-steps-2-and-3/evidence/*red-on-old-code.txt`.
- CR-633, PR 739 (Chromium test, one word changed in a threaded block, 100 threads, 250 / 1,000 blocks): "Elements added, removed or changed 120 / 420 to 24 / 24"; "Elements returned by queries 315 / 1,215 to 216 / 216"; "Nodes the page walks under the content 1,698 / 4,473 to 113 / 113". The body itself says "no gain of speed or memory is claimed". Counts, before and after, usable verbatim as counts.
- CR-636: not in the release (3-ready). No figure; name it left out.
Conclusion for the writer: no time or memory gain of a large document has a measured before and after. Candidate figures are counts (CR-632, CR-633) and the comment-create 310.3 ms to 191 ms (CR-613). Other gains: `no figure for <change>: <why>` with the reasons above.

## 4. Feature clips
`git diff --name-status v1.17.0 HEAD -- docs/demo-video/clips` lists only `M` (clip.md of block-editor-modes, export-html, figure-editor, keyboard-navigation, radio-buttons...), no `A`. No new clip, no GIF/MP4. Body line: `clip: none`. The release folder holds no `.mp4`.

## 5. Embedding API
`git diff --stat v1.17.0 HEAD -- docs/embed/api.d.ts` is empty: no "Embedding API" section needed. `scripts/release_notes.py --check` re-checks this against the latest tag below the version.

## 6. Issues closed
`closingIssuesReferences` (gh) for 28 merged PRs listed in 0 (709 710 711 716 718 722 725 731 735 736 737 738 739 740 741 742 743 744 745 708): all `[]` except PR 742: `[605]` ("Support the Studio editor in GitHub Copilot App Canvas", now CLOSED). PR 742 says "Fixes #605". Not queried: 707 713 715 717 719 721 727 732 733 (docs/test; the Verifier should query all 29 once). `issue:` lines of the batch CRs: none found in `3-done`, `2-actives/640`, `644` (grep of `issue:` and `issues/<n>`; the `#NNN` hits in intake of 613/614/632/637/643/644 are PR/CR references, not looked at one by one: Verifier to confirm 643 -> PR 742 and 644 -> #605 follow-up). CR-644 (PR 746) is left out: it brings no issue. Expected list: `#605` with PR 742.

## 7. Breaks
`git log v1.17.0..HEAD --format='%h %s%n%b'` has no `BREAKING` and no `!:` subject. Not run: `commitizen bump --get-next` (needs `just dev`); the Verifier runs `uv run --group release python -m commitizen ... bump --get-next` only if wanted (spec 4). Two changelog `Changed:`-type behaviours exist but are not breaks by commit.

## 8. Commands
- `just changelog-refs origin/main --skip-missing`: `uv run --no-sync python scripts/changelog_refs.py --base origin/main --skip-missing`; needs a clean `CHANGELOG.md`, `uv` env (`just dev`), git blame. All stack commits are already on main, so `--skip-missing` should skip nothing: a line that is skipped is a signal. Output: one line per bullet changed.
- `just version 1.18.0`: `uv run --group release python scripts/version.py 1.18.0`; imports commitizen; needs: clean `VERSIONED_PATHS` (package.json, package-lock.json, 3 plugin manifests, `.github/plugin/marketplace.json`), no tag `v1.18.0`, git identity (`git var GIT_AUTHOR_IDENT`), and 1.18.0 newer than the max of package.json and merged tags. It creates `chore: version 1.18.0` with `commit --only` of those paths (no `-s`). It does not touch CHANGELOG or docs.
- `scripts/release_notes.py --check` (`just release-notes-check`): reads `package.json` version, needs exactly one `docs/releases-notes/YYYY-MM-DD-v1.18.0/release-notes.md`, first line `# ` or `<h1` containing `1.18`, every image `![]()` or `<img src>` a plain file name existing in the folder (no `/`), and the Embedding API check (passes here, API unchanged). `just check` runs it, so it fails before the notes exist.

## Evidence plan (for the Verifier)
Kind: release (version commit and notes); no product change, nothing to see before and after in the product.
1. Static, at the version branch head: `just release-notes-check`; `just check`; `just preflight` (Windows: static and security); `git log -1 --format=%B` (no Signed-off-by); `grep '"version"'` in the 7 version files and the `## 1.18.0` heading; `git merge-base --is-ancestor origin/main HEAD`; diff adds no file under `test/visual/` or `docs/demo-video/clips/`; the folder has no `.mp4`.
2. Figures: for every number in the notes, cite PR number and the verbatim text from section 3 in `work/self-check.md`; any gain without a pair gets `no figure for ...`. Do not use PR 706's figures.
3. Issues: `gh pr view <n> --json closingIssuesReferences` for all merged PRs since v1.17.0 (29), union with `issue:` lines; expected `#605` / PR 742.
4. Left out lines: CR-636 (dropped, no PR), CR-642 (#747), CR-644 (#746), as `not in this release` with PR numbers; CR-633, 637, 629, 638, 628, 639 are on main.
5. Images: from section 2 candidates; check no user name or home path (open each png), crop per "Images" of the release guideline. The CFM card `og/cfm.png` needs the site build: otherwise a CR-634/635/629 capture is the hero.
6. Heavy run: `gh workflow run ci.yml --ref <branch> -f heavy=true`, record id, `headSha` equal to branch head, each job read one by one (spec 5.4) into `work/heavy-run.md`.
7. PR body regenerated from the files at head equals the posted body (script of "The version PR body").
Cannot be shown: a speed or memory gain of large documents (no campaign run, owner's machine); the canvas in GitHub Copilot App (no capture in repo); the post-merge steps (tag, registries), which wait for the owner.
