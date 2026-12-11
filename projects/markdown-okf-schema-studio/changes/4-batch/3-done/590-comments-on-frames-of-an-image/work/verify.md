# CR-590 verification (full pass)

Head: b2fce848c6c2ceff10bec2ceb550689b0e557ca2

Base: `origin/main` 0c1d79a91b3fb14787d9c8c668458e0f23fc3db5. PR #677 (draft), head b2fce848 (`gh pr view 677`).
`<worktree>` is the CR's worktree; `<verifier>` is `work/verifier/`. `$H` = b2fce84, `$A` = a62b23e, `$B` = 0c1d79a.
`NODE` = `fnm exec -- node --import file:///<worktree>/scripts/register-myst-patches.mjs`.
Nothing failed. The worktree is clean at b2fce848 after the pass; the base worktree and `out/verify` are removed.

## Gates and CI

- `work/gates/preflight-a62b23e7.log` ($A), first line `rm -rf out .artifacts`; `check:` unit, security, release-tests, requirements-lint and the others passed; ends `preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them`.
- `work/gates/ids-a62b23e7.log` ($A): `check-requirement-ids: passed (7 ids added, 39 refs compared)`.
- `$CHANTIER handoff CR-590`: head b2fce84, rounds 3 of 3; notes `before first push at a62b23e: just preflight: pass`, `... requirements-ids-check origin/main: pass`, `r3 inspector approved at a62b23e7d731a929534a889f689337e588717c9b`, `r3 approved at a62b23e, committed as b2fce848`, `CI: gh pr checks 677 at b2fce84: all run jobs pass`. No long gate is configured.
- `git diff --stat a62b23e b2fce84`: `CHANGELOG.md` only (2 insertions, 1 deletion: the line gains `PR #677`).
- `gh pr checks 677` (run 48687515761, $H): checks, report, security, static, static-windows, viewer-graph, visual 1-4, visual-scope pass; integration, acceptance, perf, stress, gallery, pages and release jobs skipping.
- `gh run view 48685277347` ($A, dispatch): success; static, static-windows, security, viewer-graph, checks, report, gallery, perf, acceptance (trust-security), integration 1-3, stress 1-2, visual 1-4, visual-scope. Its log: `passed: real-input/comment-frames (2512 ms)` and `passed: real-input/comment-retarget`.
- `git log origin/main..HEAD`: b2fce848, a62b23e7; no merge commit; 90 files, +4377/-141; no change under `sphinx/`, `.github/`, `scripts/`, `justfile`, `package*.json`, `uv.lock`.

## New tests

- $H: `NODE --test` on `out/test/{core/comments/imageTarget, core/comments/reviewSkillReply, core/render/writingSkill, session/imageComments, page/imageFramesInChromium, page/imageFramesShownInChromium}.test.js`: exit 0, tests 45, pass 45, fail 0, skipped 0 (`verifier/new-tests.log`).
- $B: the four new files (imageTarget, imageComments, the two page files) compiled at $H, run against the base build: exit 1, tests 26, pass 1, fail 25 (`verifier/new-tests-on-base.log`). `imageFramesInChromium` does not load (`Cannot find module '../../src/session/features/imageComments'`). The one pass is `a create keeps the rest of a CRLF document byte for byte`, behaviour the base already has.

## Behaviour, by the real flow

Probe `verifier/probe.cjs` (real renderer, page runtime and comments controller in Playwright Chromium); pairs and reproduction in `verifier/evidence/before-after.md`.

1. Drawing two frames ($H). `probe.cjs ... draw`: drag 1: Comment box, quote `1 frame on The settings page`, drafts 1, remove controls 1, native drags 0; drag 2: `2 frames on The settings page`, drafts 2, remove controls 2, Save enabled. Create message: block line 3, `kind image`, `image 1`, size 640x360, frames `{524.8,10.8,102.4,43.2}`, `{12.8,295.2,179.2,50.4}`; controller result `{ok:true}`; the written file shown again has 2 frames. Before ($B): no box, drafts 0, the browser's image drag starts.
2. Written file ($H), `verifier/evidence/written-by-create.md`: `Click <!-- COMMENT:t_ef63ed87:start -->![The settings page](images/settings.png)<!-- COMMENT:t_ef63ed87:end --> to open it.`, then the thread block with `<target kind="image" image="1" src="images/settings.png">`, two `<frame/>`, the comment. `git diff --no-index` from the source: 11 insertions, 1 deletion; the image Markdown is unchanged. One undo removes the thread in a real window: `test/integration/realInput/imageFrames.ts`, passed in run 48685277347 ($A), which also shows the mention after the image address is edited.
3. Native coordinates ($H). `probe.cjs ... native` (`verifier/native-frames.log`, `problems: []`): the same drag at zoom 70, 200, 100 % and widths auto, full, margin posts the same frame: SVG with size (800x400) `{160,80,320,200}`; viewBox only (300x120) `{60,24,120,60}`; PNG (96x96) `{19.2,19.2,38.4,48}`; inline SVG viewBox or numeric size (400x200) `{80,40,160,100}`; `width` option, drawn 240x96, native 300x120 `{60,24,120,60}`. Inline SVG with neither: `no Comment box (no frame)`. An SVG file with neither measures 300x150 in Chromium and takes frames, as the specification's "what the page measures" gives.
4. Saved threads ($H), `probe.cjs ... saved`, light and dark at 70 and 200 %: t_visual07 two frames, t_visual08 one frame on an inline SVG, t_visual09 resolved with a dotted 2px border, t_visual10 `notFound:true` with a 4px outline; `imgThread []`, `orphanBox []`, `problems []`. Popover of the outlined picture: `Target not found: the framed image is no longer here.` then the comment, Resolve, Delete, Reply.
5. Before ($B), same file: all four threads `orphaned:true`, reason `the thread block is not valid`, no frame, no outline. An invalid block is never rewritten: `test/session/documentComments.requirements.test.ts:224` (preflight $A, CI $H). This proves the Blast radius sentence on a revert.
6. Visual scenarios ($H): `npm run visual:render && capture.py --scenario review-annotations/v45... v46... v47...`: `{"status":"passed","scenario_count":3,"screenshot_count":3}` (`verifier/visual-v45-47.log`). v45 runs `capture_image_frame_checks.py` (same native frame at every zoom and width, saved frames over the same area).
7. Drawing rules ($H, in the 45 passing tests): no frame under 8x8; remove control per frame, Save disabled with none; Cancel and Escape drop the frames; a click on a linked image posts `previewLink`; a drag on a saved frame draws a new one; frames in edit mode and a click still opens the editor; no frame on a broken image, included content, a diagram file or in an open editor; every picture form and containers planned; a thread with frames marks nothing else. 20 maximum: `full = draft.frames.length >= MAX_IMAGE_FRAMES` (20) in `imageDrawing.ts`, and a message with 21 frames is rejected by test.
8. Host ($H, same tests): create is one undo step, CRLF kept, read-only and wrong picture refused with nothing changed; messages with 21 frames, 3 decimals, negative x, width 0 or a frame outside the native size are not page messages; reply, resolve, delete, marker repair and move keep or remove `<target>` byte for byte.
9. Picture, text, copy, export ($H): tests `a thread on a picture leaves the rendered document as it was`, `copy as Markdown gives the same text ...`, `Export to HTML gives the same content ...` pass. `verifier/export-lines.cjs` (a `<details>` picture and a `+++` picture): `rendered: 4 picture line attributes / after export content rules: 0 picture line attributes`.
10. Review skill ($H): `python -I <worktree>/skills/review/scripts/comment.py list verifier/evidence/written-by-create.md`: `t_ef63ed87 open`, `target: image 1, images/settings.png`, `frame 524.8 10.8 102.4 43.2`, `frame 12.8 295.2 179.2 50.4`; `--json` gives `{kind:image, image:1, src, frames:[x,y,width,height]}`; exit 0. `comment.py reply` on a copy: `replied: t_ef63ed87 c_0c4cfff2`, only the comment added, target lines same sha256 before and after (`b1e6a3ac...`).
11. Fixed on the way ($B and $H), `verifier/included.cjs`: base `<p data-line="3" data-end-line="4"><img src="a.png" alt="included">`; head adds `data-sphinx-preview-included="true"`.

## Requirements and documents ($H)

- `git diff origin/main...HEAD -- requirements`: StRS-MDOKFSTUDIO-REVIEW-003 changes "selects text" to "selects text or draws frames on an image" (description and normative sentence), adds the rationale line and a step option naming SwRS-249; `approved_at: 2026-12-11T00:27:00+01:00`. StRS-019 changes only a generated link title. SwRS-REVIEW-245 to 251 added; 021, 038, 049, 054, 218, 225, 226, 227, 228, 230, 233, 237, 244 and BLOCK-014 updated; `log.md` entry dated 2026-12-11. `just requirements-update` pass: `work/coder/r2.md`; requirements-lint pass in preflight ($A).
- Glossary: "Comment frame" added, "Comment target" and "not found" extended. `docs/user/review-comments.md`, the writing skill and the review skill are updated; `writingSkill.test.js` reads the shipped examples and passes (item "New tests").
- `CHANGELOG.md` `## Unreleased` has one `feat` line ending `(CR-590 image-comments, PR #677)`.

## PR description (posted, $H)

- `gh pr view 677`: body equals `work/pr-body.md` but one trailing empty line; unchanged at the end of the pass; title `feat(render): comment on frames drawn on an image`.
- Renders: the Mermaid flowchart draws its 5 nodes (`verifier/pr-flowchart.png`); the Markdown sample reads back (`verifier/pr-sample.cjs`: `pictureFound:true`, frame `1210 36 388.5 96`).
- Summary, Deliverables, the six Changes bullets, Blast radius (grade 2) and the nine Autonomous decisions agree with the diff and with items 1-11. "Approved requirements changed" agrees with the StRS diff. No CR number, no `issue:` line due, no `STALE` mark; all six Test plan boxes unchecked, Review not claimed.
- Known gaps: mouse or pen only (`imageDrawing.ts` ignores touch); frames after the content in Tab order (`imageOverlay.ts` header and layer); a picture first on its footnote line takes none (`imageDrawing.ts` `followsText`, page test passes); saved frames cannot be moved, resized or removed (no control in the diff). Drag during the toolbar hint: reproduced (`verifier/hint.log`): picture top 250 before the press, 158 at it, `frame none`; after the hint `frame {20,10,160,80}`; the bigger picture got a frame 218 native pixels lower than the same press after the hint. As disclosed.
- Impacts has no screenshot yet ("Screenshots are added before this pull request is marked ready."): not failed in this pass, the pictures were taken by it. `pull-request.guidelines.md` refuses a body whose Impacts has neither screenshots nor "No visual change", so the description pass must find them or answer NOT VERIFIED.
- Look: the 19 PNG of `verifier/evidence/` and `pr-flowchart.png` opened; no username, no home folder. The posted body carries no image.

## Wording

Wording: Impacts: "Screenshots are added before this pull request is marked ready." -> "Before (0c1d79a, where these threads show as orphaned and a drag draws nothing) and after (b2fce84), light and dark: <the pairs of verifier/evidence/before-after.md, uploaded and linked as in the guideline's \"Screenshots in the PR\">"
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code): at b2fce84"
Wording: Test plan: "- [ ] Requirements: SwRS added and updated, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS added and updated, markers in code and tests, `just requirements-update`: at a62b23e"
Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`: at b2fce84"
Wording: Test plan: "- [ ] Local gates" -> "- [x] Local gates: `just preflight` and `just requirements-ids-check origin/main` at a62b23e (on Windows the visual, integration, acceptance and performance stages are left to CI)"
Wording: Test plan: "- [ ] Review" -> "- [x] Review: approved at a62b23e"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: pull request checks at b2fce84; real VS Code integration, acceptance, performance and stress at a62b23e (b2fce84 differs by one changelog line)"

VERIFIED

## Short pass on the posted description (b2fce848c6c2ceff10bec2ceb550689b0e557ca2)

Everything above is the full pass, kept as written; its seven Wording lines are applied in the posted body. Only the
PR #677 description is judged here, at $H = b2fce84.

- Head: `git rev-parse HEAD` = b2fce848c6c2ceff10bec2ceb550689b0e557ca2; `gh pr view 677`: `headRefOid` the same, draft, `MERGEABLE`/`CLEAN`; `origin/main` still 0c1d79a.
- Posted body ($H): `diff` with `work/pr-body.md` differs by one trailing empty line. `diff` with `verifier/pr-body-posted.md` (the body of the full pass): only Impacts and the six Test plan boxes changed.
- Renders ($H, `gh api .../pulls/677` full media type, `body_html`): the eight sections, the Mermaid block, two image tables, ten `<img>`, six checked boxes.
- Image links ($H): the ten raw URLs answer `200 image/png`. `gh api .../git/trees/d8cccd325e7b6e92c198ee10648323b941abba60` blob SHAs equal `git hash-object --no-filters` of the same-named files of `verifier/evidence/` (10 of 10 same). `git ls-remote origin`: d8cccd3 is the head of `chantier/batch-14/cr-590-comment-one-or-several-frames-drawn-on-a-assets`.
- Captions ($H, the ten images opened): drawing before has no frame, after has two frames, remove controls and "2 frames on The settings page", light and dark; saved at 70 % before lists four orphaned threads, after shows the frames, light and dark; 200 % shows the frames over the same areas; the popover reads "Target not found: the framed image is no longer here."
- Look ($H): no username or home folder in the ten images, nor in the body (`grep` for the login, `C:\`, `Users\`: nothing).
- Test plan against the record: tests, item "New tests" ($H); requirements, `work/coder/r2.md` and `requirements-lint` in `preflight-a62b23e7.log` (it runs `update-coverage --check` and `lint --check`); changelog, `git diff a62b23e b2fce84` = `CHANGELOG.md` only, the line gains `PR #677`; local gates, `work/gates/preflight-a62b23e7.log` and `ids-a62b23e7.log`; review, driver notes `r3 inspector approved at a62b23e...` and `r3 approved at a62b23e, committed as b2fce848` (`log CR-590`); CI, `gh pr checks 677` at $H: all run jobs pass, and `gh run view 48685277347`: headSha a62b23e, success (integration 1-3, acceptance, perf, stress 1-2).
- Pre-post audit (chantier `references/pr-audit.md`, items 1-9, under the PR template): English; no empty or "None" section; no CR number, chantier role, planning path or `STALE` mark (`grep`); no `issue:` ticket due; one explained blast radius grade; no claimed change missing from the diff (full pass); nothing blocking.

Wording: Impacts: "Before is the main branch, where a thread with frames shows as orphaned and a drag draws nothing." -> "Before is the main branch at 0c1d79a, where a thread with frames shows as orphaned and a drag draws nothing; after is b2fce84."

VERIFIED
