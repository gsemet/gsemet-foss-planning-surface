# CR-542 verification

Head: 51fb773e768500c4828cf69926c98c528698f65d

Base: origin/main = a24b009b3cce1c4f30c613544c7628f4cca151df. Judged on Windows, 2026-12-03.
Every claim below was judged at 51fb773e. Nothing is carried from an earlier judgment.

`<wt>` is the CR's worktree, `<CR>` the CR folder, `<V>` is `<CR>/work/verifier`,
`<C>` is `docs/demo-video/clips/diagram-files-mermaid-plantuml-vega`.

## 0. State

SHA 51fb773e.
`git rev-parse HEAD`, `git status --porcelain`, `git ls-remote origin ...`

- HEAD and the remote branch are 51fb773e768500c4828cf69926c98c528698f65d; origin main is
  a24b009b3cce1c4f30c613544c7628f4cca151df.
- `git status --porcelain` was empty before and after the take, the compile, the tests and the
  requirements checks.
- `git diff --stat origin/main...HEAD`: 36 files, 1545 insertions, 28 deletions.
  `git diff --name-only ... | grep -cE "^(src|sphinx|requirements)/|CHANGELOG"`: 0.

## 1. The shipped clip is the approved draft: PASS

SHA 51fb773e. Draft: `<CR>/work/clip/diagram-files-mermaid-plantuml-vega/`.

- `diff --strip-trailing-cr` of `clip.md` against the draft: differences only in `status`
  (draft to approved), one added intro sentence and the review notes with their measured values.
  Every on-screen row is the same.
- `diff -r` of `stage/`: identical. `sha256sum` of `git show HEAD:<C>/stage/<f>` equals the draft for
  all four files (energy-note.md 9bed65f7, energy.mmd 0202b5eb, supply.puml 8a055cad,
  output.vl.json 5dbb8b17).
- `diff` of `scenario.mjs`: only STAGE, MMD, PUML, VEGA_LITE are written inline instead of read from
  `stage/`. A node import shows each constant equal to its stage file (true, no CR).
  `checks` is `{"editMode":"off","paste":false}`.

## 2. The committed outputs are what check.json describes: PASS

SHA 51fb773e.

- `sha256sum` and `stat -c %s`: gif 42db5a92..., 2605404 bytes; mp4 80622b6a..., 898091; webm
  d96bf7ee..., 552927. The LFS pointer oids at HEAD equal the worktree files (17 binaries). The raw
  links at the head answer HTTP 200 with the same sha256.
- `ffprobe`: MP4 h264 yuv420p 1280x720 24/1, 216 frames, 9.000 s, no audio; WebM vp9 1280x720 24/1,
  216 frames, 9 s; GIF 960x540 12/1, 108 frames, 9 s, NETSCAPE2.0 loop count 0. MP4 atoms
  ftyp,moov,free,mdat. Seam SSIM 0.988210 (check.json: 0.98821).
- `<C>/check.json`: passed true, all 20 lines ok, extensionSource marketplace, extensionVersion
  1.14.1, VS Code 1.147.0 pinned, verifyPassed true, readingMode off.
- Frames I extracted from the MP4 and the GIF (`<V>/frames/`), the committed key frames, contact
  sheet, first-last and poster, all opened: each beat shows what `clip.md` says. No user name, home
  folder, path or tooltip. The title bar reads "energy-note.md - workspace - Visual Studio Code".
- Search of the added lines of `git diff origin/main...HEAD -U0`, the commit messages and the 17
  binaries for the user name, drive paths, `Users` and `AppData`: no hit.

## 3. By the real flow: PASS

SHA 51fb773e. No app-window process was running beforehand (process query: 0 matches).

- `fnm exec -- node docs/demo-video/clip-kit/clip.mjs <V>/diagram-files-mermaid-plantuml-vega doctor`:
  all ok (`<V>/evidence/doctor.log`).
- The same with `all`, no `--vsix`, on a copy of the committed folder: exit 0
  (`<V>/evidence/take-all.log`, `retake-check.json`, `retake-contact-sheet.png`). Marketplace
  installed v1.14.1; VS Code 1.147.0; groups 579 and 581 px in 1161; filmed 9.06 s, 37 screencast
  frames; 20 `ok` lines, no FAIL; MP4 0.86 MB, WebM 0.53 MB, GIF 2.46 MB, seam 0.98809, playback
  1.007. The scenario's `verify` passed: it checks the workspace holds only the four stage files
  byte for byte, the three drawings, one text editor with the three directive lines, the end view
  and no dirty tab. The Sankey has no Tableau10 colour and the page has no error.
- Per-frame SSIM of my take against the committed MP4 (`<V>/ssim-frames.txt`): below 0.99 only in
  frames 100 to 112, the scroll (minimum 0.9046).
- Scroll step measured per frame (`<V>/scroll.py`): committed clip still at frames 103 and 108
  (4.29 s, 4.5 s), largest step 121 px, total 550; my take the same still frames, largest 120, total
  549; approved trial one still frame, largest 114. The disclosed figures are true.
- The Marketplace still serves 1.14.1; the take needed no change.
- Side effect: my take used the same folder name, so it replaced the kit's scratch data in
  `%TEMP%/okfclip/diagram-files-mermaid-plantuml-vega` (the data of the kept take had been restored
  there). No committed file is affected. A later `render` or `check` from that scratch would use my
  take's data, not the kept take's.
- The copy and its outputs are removed; the log, check.json and contact sheet are kept.

## 4. The kit; existing clips framed as before: PASS

SHA 51fb773e.

- `just clip-kit-test`: 68 tests, 68 pass, 0 fail (`<V>/evidence/clip-kit-test.log`).
- My comparison (`fnm exec --using 24 node <V>/camera-compare.mjs`) of origin/main's zoom formula in
  `Clip.tsx`, with the real Remotion `interpolate` and `Easing`, against `cameraAt` at the head:
  "clips with a zoom and no pan: 17; frames compared: 129480; frames that differ: 0". (The home
  path inside the kept script is now written `<home>`.)
- The guideline's cross-fade wording matches the code (`SEAM = 8 / 30`).

## 5. Docs pages and site tests: PASS

SHA 51fb773e.

- The GIF stands at the end of "Options" in `docs/user/mermaid.md` and of "Chart files" in
  `docs/user/charts.md`; `plantuml.md` is unchanged.
- `just compile`: exit 0. `node scripts/node-test.mjs unit "out/test/site/siteClips.test.js"`: 25
  tests, 25 pass, 0 fail, among them "the shipped Mermaid page plays the diagram files clip as video"
  and "the shipped charts page plays the diagram files clip as video" (`<V>/evidence/siteClips.log`).
  Both carry `// @tests_req SwRS-MDOKFSTUDIO-CORE-095#S1`.

## 6. The PR description (PR #602): PASS

SHA 51fb773e. `gh pr view 602`: open, draft, base main, head 51fb773e, mergeable, title "docs: add
the diagram files feature clip". It follows the project's template, plus "What the clip proves",
"Known gaps" and "Autonomous decisions"; no internal reference or role name in it.

- Links: GIF, MP4, WebM and clip.md at the head load (claim 2). GIF opened: no personal data.
- Table captions and times: match `clip.md` and the frames. Changes and Impacts match the diff.
- "They fail without the kit change and the clip files": TRUE. Head's tests on an export of
  origin/main's kit: exit 1, `camera.test.mjs` and `storyboard.test.mjs` fail on missing modules and
  the new `check.test.mjs` test fails (10 tests, 3 fail; `<V>/evidence/base-tests.log`). With the
  clip files added to the base kit: 54 tests, 5 fail, the four Pan tests and the shipped clip.md
  test (`base-tests-with-clip.log`). The site tests' condition on the base pages: "video of the
  diagram files clip: false" for both, true at the head (`site-base-vs-head.txt`, script
  `<V>/site-base.cjs`; the two tests themselves were not run on a base checkout).
- "`just requirements-update` leaves nothing to change": TRUE by the read-only form.
  `just requirements-lint`: exit 0, "0 indexes would change", "0 requirement OKF projections would
  change", "0 files would change" (`requirements-lint.log`). `requirements-update` itself was not
  run.
- Changelog: the three commits are `docs`, `docs`, `test`.
- Local gates: `<CR>/work/gates/preflight-51fb773e.log`, first line
  51fb773e768500c4828cf69926c98c528698f65d, second line "direct run of 'just preflight' by the
  cr-driver, not 'chantier gate'", last line "exit 0 after 516 s"; check and ci-static passed,
  security-scan "blocking findings 0, failures 0", "tracked or untracked changes: 0". The
  worktree's `out/reports/check/unit.log` from that run: 5887 tests, 5879 pass, 0 fail, 8 skipped;
  clip kit 68. Preflight and `gate` were not run again. No `handoff` entry for a chantier gate
  exists, since chantier.yaml names no long gate.
- Review: the pass is recorded in the CR's status at a24b009b, on the then uncommitted tree
  (09:22:52Z, 10:22:52 local). No changed file has a modification time after 10:13:01 local,
  and the three commits are at 10:22:58 and 10:22:59 local, seconds after that note:
  "committed unchanged" holds.
- CI: static, static-windows, security, viewer-graph, visual-scope and checks SUCCESS at the head;
  visual, visual-2, integration, acceptance, stress SKIPPED.
- #598: `git merge-tree --write-tree HEAD fea10a482f46d895c870955c84de86594ddb4c71`: exit 0, no
  conflict. #598 is now open and no longer a draft. Its branch was not touched.
- Known gaps: scroll figures re-measured (claim 3); `coder/r3-take1.log` shows the discarded first
  take with 20 `ok` lines and no FAIL; no test runs the pan from take to render; PlantUML keeps its
  own colours (frames). "The most even of five takes" and the out-of-order frames of take 1 come
  from the round notes (`coder/r3.md`, `r4.md`); the other takes were not re-measured.
- macOS and Linux "not proved": stated as such.

## Notes that do not change the verdict

- The "Proof" column of the host table names no SHA. Its Windows row is reproduced at 51fb773e by
  claim 3.
- `clip.md` choice 4's "about 84 px" strip is in window pixels (about 160 px of the 1280 frame); the
  text is the approved draft's.
- `clip.md`'s "rendered before and after the change gave the same pictures" was not re-run; claim 4
  covers the same point another way.
- Motion, rhythm and the loop as watched are not judged: they are the owner's.

VERIFIED

## 7. Description pass on the posted body of PR #602: PASS

SHA 51fb773e. A short pass on the description only: no take, render, preflight, gate or test was
run. Claims 0 to 6 above stand as judged at the same SHA.

- `gh pr view 602 --json ...`: open, draft, head 51fb773e768500c4828cf69926c98c528698f65d, base main,
  MERGEABLE, CLEAN. `git ls-remote`: main a24b009b, `refs/pull/602/head` 51fb773e,
  `refs/pull/598/head` fea10a48. The body judged is `<V>/evidence/pr-body-posted.md`
  (sha256 6e896ff5).
- Renders: `gh api repos/.../pulls/602` with the full media type, `body_html`
  (`<V>/evidence/pr-body-rendered.html`): every section, both tables, both code blocks, the six
  checked boxes, the inline GIF and the #598 links are there.
- Links: `curl -sL` of the GIF, MP4 and WebM at the head: HTTP 200, 2605404, 898091 and 552927
  bytes, sha256 42db5a92, 80622b6a, d96bf7ee, equal to the committed files. `clip.md` at the head and
  /pull/598: HTTP 200. The GIF is the one opened for claim 2.
- No internal reference or personal data: `grep -niE` of the body for CR ids, chantier, batch, role
  names, planning, worktree, the user name, drive paths, AppData, STALE and UNVERIFIED: no match
  (exit 1).
- New, the #598 paragraph: TRUE. `gh pr view 598`: open, not merged, head fea10a4, the draw.io and
  Excalidraw clip. `gh pr diff 598 --name-only` against `git diff --name-only origin/main...HEAD`:
  the shared files are `storyboard.test.mjs`, `check.test.mjs` and `siteClips.test.ts`.
  `git merge-tree --write-tree HEAD fea10a482f46...`: tree c248294c, exit 0, no conflict.
- New, "A second, separate take of the committed clip folder at `51fb773` also passes every check
  line": TRUE by claim 3. `<V>/evidence/retake-check.json`: passed true, 20 of 20 lines ok,
  marketplace 1.14.1, VS Code 1.147.0, verifyPassed true.
- New, the Windows row's proof cell ("the take and `check.json`; a second take at `51fb773`"): it
  now names the SHA, and both proofs exist (claims 2 and 3). This replaces the first note above
  about the "Proof" column.
- Review box: `chantier log CR-542`: "r4 inspector approved at a24b009b, committed as 51fb773e
  (3 commits)", which matches "Review at `51fb773` (the reviewed changes, committed unchanged)".
- CI line: `gh pr checks 602`: static, static-windows, security, viewer-graph, visual-scope and
  checks pass; visual, visual-2, integration, acceptance and stress skipping.
- Matches the diff: head and base are unchanged since claim 6.
- Known gaps: complete. No `UNVERIFIED` claim, no `before-after.md`, no failed claim accepted. The
  seven bullets cover the limits found in claims 3, 5 and 6 and in the notes above.

Wording notes that do not change the verdict:

- "both add tests to ... `check.test.mjs`": #598 adds no new `test(` there; it renames an existing
  test and adds two assertions for its clip (`git diff origin/main fea10a4 -- .../check.test.mjs`).
- "The same scenario was filmed five times": these are the five takes the kept one was chosen from
  (`coder/r4.md`). The separate take of claim 3 is a further one; its scroll was about as even
  (120 px against 121, the same still frames).

VERIFIED
