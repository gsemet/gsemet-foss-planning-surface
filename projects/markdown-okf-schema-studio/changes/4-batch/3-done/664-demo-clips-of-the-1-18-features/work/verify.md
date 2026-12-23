# CR-664 verification

Result: VERIFIED (PR 785, batch-16)
Head: 2d02aea9b25f0fc3bf2254af84a4008060b26c03
Base: origin/main 99fb2d839785293cd25b699a98e7bb9c18d68316
open: none

## Terms

`<repo>` is the CR's worktree; `<work>` is this folder; logs and pictures named `evidence/...` are in
`<work>/verifier/evidence/`. Every claim below was judged at the head above.

`git -C <repo> rev-parse HEAD origin/main` gave the two SHAs above, `git log origin/main..HEAD` one
commit, `git status --short` nothing, before the probes and after them. `gh pr view 785` at the end:
head 2d02aea9..., base 99fb2d83..., draft, open.

## 1. The four clips pass `check` and match check.json and the body (SHA 2d02aea9)

- Media copied to `<work>/verifier/clips/`; the sha256 of each of the 16 files equals its LFS oid at HEAD.
- `fnm exec -- node docs/demo-video/clip-kit/clip.mjs <copy> check`, four times: exit 0, 20 ok and 0 FAIL
  each (`evidence/check-<clip>.log`). The check.json each run wrote has no difference from the committed one.

| Clip | Seconds | MP4 bytes | WebM bytes | GIF bytes |
| --- | --- | --- | --- | --- |
| discussions-in-markdown | 19.5 | 1407134 | 872845 | 2765435 |
| comment-edge-grips | 9 | 226406 | 205645 | 560328 |
| comment-picture-frame | 8 | 109834 | 80844 | 325052 |
| comment-whole-code-block | 10 | 218308 | 203248 | 618913 |

These match the body's figures (decimal MB) and are within 5 to 30 s, MP4 10 MB, WebM and GIF 3 MB.
19.5 s is over 12 s; its `clip.md` line 73 gives the reason. check.json records extension 1.18.0 and
VS Code 1.147.0 on win32. No retake was made and no VS Code window opened.

## 2. The new test fails on the base page and clips, passes at the head (SHA 2d02aea9)

One test run, because the CR adds this check. After `npm run compile` (exit 0):
`fnm exec -- node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec --test-name-pattern="review comments page" out/test/site/siteClips.test.js`

- Head (`evidence/test-head.log`): tests 1, pass 1, fail 0.
- Base `docs/` (`git archive origin/main docs`) with the head's compiled test, in an ignored folder under
  `out/`, removed afterwards (`evidence/test-base.log`): fail 1,
  "AssertionError: the page holds the video of discussions-in-markdown".
- Head `docs/` with the old `comment-thread` folder put back (`evidence/test-head-oldfolder.log`): fail 1,
  "AssertionError: the comment-thread clip folder is gone". Folder removed again
  (`evidence/test-head-fixture.log`): pass 1.

## 3. The built site plays each clip; the Videos page (SHA 2d02aea9)

`fnm exec -- just requirements-chunks`, then `node ... out/test/site/buildSite.js`: exit 0, "Built static
site at ...\out\site" (`evidence/site-build.log`).

- `out/site/docs/user/review-comments.html`: 4 `<video>` with a .webm source, a poster,
  `autoplay loop muted playsinline controls`, `aria-label` equal to the alt text; 0 matches of
  `comment-thread.gif` or `clips/comment-thread/`.
- `out/site/videos.html`: 24 videos, the four new clips and `comment-thread-in-file` among them, no
  `comment-thread`; `out/site/docs/demo-video/clips` has no `comment-thread` folder.
- Headless Chromium on both pages (`<work>/verifier/play.mjs`, `evidence/play.log`): the four videos load
  at 1280x720 (19.534, 9, 8, 10 s), `currentTime` advances about 1.5 s, restarts after the end
  (`ended` false), `loop` true, poster file present, `error` null. On the documentation page
  `autoplay` is true; on the Videos page it is false (that page starts on the reader's click).

## 4. Pushed media are real and GitHub shows them (SHA 2d02aea9)

- The 20 raw links of the body, downloaded without credentials: 20 answers 200. The 16 LFS files match
  their LFS oid (GIF89a, MP4 `ftyp`, WebM EBML, PNG); the 4 check.json match their git blob
  (`evidence/links.log`).
- `<work>/verifier/github.mjs` (`evidence/github.log`): the page's blob view at the head shows the four new
  GIFs complete at 960x540 and no `comment-thread.gif`; the PR page shows the same four, complete at
  960x540, and no old one. Pictures: `evidence/github-page-*.png`, `evidence/github-pr-*.png`.

## 5. Privacy look (SHA 2d02aea9)

Each image opened once, looking for the login name, the home folder (any form), a path, or an author name
other than `Reviewer`. Result: none found.

- PR and page images: in each of the four clip folders `contact-sheet.png`, `first-last.png`, `poster.png`
  and every file of `frames/`.
- The pushed clips themselves, sampled: `evidence/<clip>-gif-2fps.png`, `evidence/discussions-gif-2fps.png`,
  and the CFM transition at 9 frames per second (`evidence/discussions-cfm-transition.png`,
  `evidence/discussions-cfm-top.png`). Window titles read `<file>.md - workspace - Visual Studio Code`.
  The CFM page shows the specification's top, then "A thread has two parts" under "Example 16"; no
  example author name is on screen.
- My captures: `evidence/review-comments-*.png`, `videos-*.png`, `github-page-*.png`, `github-pr-*.png`.
- `grep` of the added and modified files for the login name, `C:\Users`, `/home/`, `AppData`: nothing.
  `ffprobe` tags of the MP4 and WebM files: encoder strings only, no path.
- Three of my own logs held the home folder path; it was replaced by `<home>`.

## 6. Captions and alt texts match the frames (SHA 2d02aea9)

| Clip | Seen in the frames, matching its captions and alt text |
| --- | --- |
| discussions-in-markdown | sentence selected, comment typed, thread block appears in the file; reply in both panes; `resolved` on the thread header; link opens the CFM specification at the thread rules |
| comment-edge-grips | thread open; end grip dragged, then start grip; highlight follows; both markers move in the file |
| comment-picture-frame | frame dragged on the export button, comment typed, saved; the frame stays |
| comment-whole-code-block | toolbar button "Insert a comment thread" (the page's **Thread** button) wraps the block; comment typed; Ctrl+Enter / ⌘Enter; block outlined; click opens the thread |

The captions and the added page text claim no badge on the code block.

## 7. No link to clips/comment-thread/ remains (SHA 2d02aea9)

`git grep` at HEAD for `clips/comment-thread` and `comment-thread.(gif|webm|mp4)`: only the two assertion
lines `test/site/siteClips.test.ts:346-347`. The folder is absent.

## 8. Not-filmed subjects reported; out-of-scope files unchanged (SHA 2d02aea9)

- The body's "Known gaps" names both: the Studio canvas ("a panel of the GitHub Copilot App, not a VS Code
  window") and the Copilot question and answer thread ("Copilot writes its reply in that same canvas").
- `git diff --stat origin/main...HEAD -- src docs/cfm docs/copilot-canvas.md docs/demo-video/clip-kit README.md docs/releases-notes requirements`:
  empty.

## 9. Approval before the take, checks and gates (SHA 2d02aea9)

- `events.jsonl`: round 1 handed back blocked for the approval (2026-12-22T21:45:38Z); the round 2 entry
  "final takes of the four approved storyboards" is at 2026-12-23T06:58:24Z; the takes' files start at
  07:03:53Z, 07:05:20Z, 07:06:03Z and 07:06:37Z. The four `clip.md` say `status: approved`. The Chief of
  Staff's message itself is not an entry there; the launch prompt states it was relayed by the Foreman.
- `gh pr checks 785`: checks, embed, security, static, static-windows, viewer-graph, visual-scope pass;
  the heavy and visual jobs skipped; none failing.
- `$CHANTIER handoff CR-664`: before first push at 2d02aea, `requirements_log check`: pass,
  `check-no-merge-commits`: pass, `just check` passed on the change before the round 3 paragraph move.
  No long gate is in chantier.yaml; that hand-back step is the Driver's.
- I did not run `just preflight`, the suite or lint. On Windows preflight is the static and security
  stages, which CI ran at this head (above).

## Observations, none failing

- About 16 s into `discussions-in-markdown`, the left pane shows "Preview pending" for about half a
  second, then the top of the specification, before it lands on the thread rules.
- The captions cross-fade at the loop seam and between beats.
