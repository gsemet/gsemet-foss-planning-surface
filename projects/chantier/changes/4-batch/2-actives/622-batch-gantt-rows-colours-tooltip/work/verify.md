# CR-622 verification

Head: 25b2f0a352572be78f3236ce1ecc4300b8cf1419

Base: `7fd0c725057a56b5cc6e4219b6a809a6e79ca503` (`origin/main`). Every claim below is judged at the head. `<work>` is the CR's `work/`, `<tests>` is `skills/chantier/scripts/cli/tests`, `<web>` is `skills/chantier/scripts/cli/src/chantier/clients/web`. Images and captions: `verifier/evidence/before-after.md`.

## The stop: no browser interaction check

I wrote a Playwright probe over a scratch copy of the demo (tooltip, clicks, phone, French, no-lane fixture). It stopped while building its first scratch project, before any board started. Exact error (the CR folder's prefix replaced by `<scratch>`; the raw log is `verifier/probe.log`):

```text
remote: fatal: cannot write keep file '<scratch>/base-surface/origin.git/./objects/tmp_objdir-incoming-AcJA9u/pack/pack-b991a51c91227173a7905f21eb82b236ac619dd0.keep': Filename too long
error: remote unpack failed: index-pack abnormal exit
 ! [remote rejected] main -> main (unpacker error)
```

`help verifier-scratch` makes this a stop with no workaround, so I did not rebuild it under other names, without the bare origin, or elsewhere. For the Driver to decide: the failing part is the bare origin that `make_surface` adds (the probe does not need it), under a subfolder name I chose (`base-surface`). A fresh Verifier needs leave to use shorter names under `scratch/`, or no origin. I removed the leftover folder.

The project's own `just docs-screenshots-pr` (its own temporary folder, run as the guideline and the prompt say) ran, and is the only browser proof below.

## Claims proved

### 1. Rows are two lines and shorter (laptop only)

`25b2f0a`. Command: `just docs-screenshots-pr <work>/verifier/evidence/before <base> batch-gantt`, the same with `after <worktree>`, then a Pillow column scan at x=300 of both images.
Output: before, a card's border at y 357 to 417, next card at 427, 496, 566: about 60 px of card, pitch 69. After, hairlines `(236,236,239)` at y 398, 448, 498, 548, 598, 648, 698, 748: pitch 50 (a 49 px row and its 1 px hairline). The after image shows line 1 CR, state badge, PR number (none on CR-145 to CR-148, which have no PR) and line 2 the title cut with an ellipsis; no `1-pending`/`2-actives` chip.

### 2. A bar has its Timeline lane's colour

`25b2f0a`. Command: `just docs-screenshots-pr <work>/verifier/evidence/after <worktree> batch-gantt,batch-timeline`, then Pillow reads of both images.
Output (Gantt fill, Timeline block fill): CR-142 `(241,229,245)` = `(241,229,245)`; CR-143 `(247,233,223)` = same; CR-144 `(230,236,249)` = same; CR-145 `(222,236,241)` = same; CR-146 `(235,239,216)` = same. CR-141: Gantt outline `(47,91,181)` = its Timeline lane square `(47,91,181)`. CR-149: Gantt fill equals CR-142's (the second pair, purple, as its Timeline lane head shows). No bar takes a state colour; the end mark is green and the crosses grey.

### 3. The new test fails on the base's files

`25b2f0a`. Command: copy `<tests>/test_board_gantt_web.py` into the base worktree, `python -m pytest <it> -q` there; then the same file at the head.
Output: base `11 failed in 0.55s`; head `11 passed in 0.12s`.

### 4. No SVG `<title>` on bar parts (read from the shipped file, not a browser)

`25b2f0a`. Command: `grep -c "<title>" <web>/js/views/batch-gantt.js` at the head and on `git show origin/main:`.
Output: head `0`, base `2`.

### 5. Gates and CI

`25b2f0a`. `<work>/gates/20261211-125017.log` first line: `gate CR-622 branch chantier/batch-35/cr-622-... head 25b2f0a352572be78f3236ce1ecc4300b8cf1419`; `handoff CR-622`: `result: pass at 25b2f0a...` (`just scenario`).
`gh pr checks 648`: the five `just check` jobs, both `just eval-dry-run` jobs and `just scenario (ubuntu-latest)` all `pass` (macOS 1/2 included).

### 6. Facts of the PR description

`25b2f0a`.
- No server, protocol, record or CLI change: `git diff --stat origin/main...HEAD` lists 14 files, all under `docs/web-board.md`, `<web>` and `<tests>`.
- Review approved at `25b2f0a`, carried from `81604c1`: `log CR-622` has `r1 approved at dc60d68..., committed as 81604c1...`; `git range-diff dc60d681..81604c1b 7fd0c725..25b2f0a3` prints `1:  81604c1b = 1:  25b2f0a3`.
- Own module for the file limit: `biome.json` `noExcessiveLinesPerFile` `maxLines: 300`; `wc -l` gives 269 and 107.
- Stale legend comment: `<web>/js/views/batch-head.js` lines 38-39, "the Gantt's segments use the same colours".
- `docs/web-board/batch-gantt-pc.png` not in the diff.

## Failed

### A. The PR number is in the browser's default blue

`25b2f0a`. Command: Pillow, the most frequent saturated pixel in the `#12` and `#14` boxes of `after/batch-gantt-pc.png`.
Output: `#12 ((0,0,238), 30)`, `#14 ((0,0,238), 26)`: `#0000EE`, underlined, no token of `css/tokens.css`. `<web>/css/views/batch-gantt.css`, `.batch .gt-pr`, sets no `color`, and `base.css`'s `a` rule sets only `text-underline-offset`. The specification says "Existing tokens only, no new colour" and "as the PR column's card has" (dark text there); DESIGN.md "Tokens" says every colour is a token, and `--link` is the accent. A fix is a `color` on `.batch .gt-pr` (`var(--link)` or `inherit`).

### B. Not proved: tooltip and clicks

Hover and tap tooltip (its words, its place inside the box and window, tap elsewhere, live redraw), the end mark's and the cross's tooltip, a row's click and Enter, the PR number's click and Enter. Reason: the stop above. Nobody has seen these in a browser (the Coder's note says so too).

### C. Not proved: phone, French, no lane

375x812, the French words on the 220 px column, and the `--ink3` bar of a started CR with no lane. Reason: the stop above.

### D. The PR description

Does not meet the description check as posted at `25b2f0a`: it carries no before and after screenshot in Deliverables and no `No screenshot:` line, for a visible change; and its tooltip deliverable ("Hovering or tapping a part of a bar opens the board's own tooltip...") has no browser proof. To attach after the fix of A: the pair `before/batch-gantt-pc.png` (`7fd0c72`) and the retaken after, and one with the tooltip shown.

Wording: Known gaps: "**UNVERIFIED:** not yet checked in a browser." -> "**UNVERIFIED:** the tooltip, the row and PR clicks, the phone size, the French words and a bar with no lane were not checked in a browser."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (11 fail on the files of `7fd0c72`, 11 pass at `25b2f0a`)"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [ ] Evidence: before at `7fd0c72`, after at `25b2f0a` (laptop only)"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `25b2f0a`"

NOT VERIFIED
