# CR-698 verification, first full pass
Result: VERIFIED
Head: 484a54bc238c92bea33fae37d808d115c332d185
open: none

All claims below are judged at 484a54b (head above), in Chromium (Playwright) on the demo board, clock
2026-06-18T10:30:00Z. Base for comparisons: 5f04c61 (origin/main), detached worktree
`<worktree>/.cache/base`, removed at the end. `<W>` = the CR's worktree, `<V>` = `scratch/verifier/`
beside this file. Probes are mine; the Coder's `scratch/check.py` was not relied on. Each probe ran as
`uv run --script <V>/<probe>.py <checkout> <part> > <V>/<log>`. Every board a probe started was
stopped by `POST <board>/api/v1/call/board.stop` (header `X-Chantier-Board-Key: <key>`): each log ends
`-> 200; PID <n> exited 0`. The demo copy was made in a `tempfile.mkdtemp` folder, as
`scripts/docs_screenshots.py` does (the scratch path is too long for Windows for that copy), and
removed by the run.

Sizes: `t` = touch, `m` = mouse.

C1 PASS at 484a54b. `paged.py <W> c1` (`<V>/c1-head.log`): Graph and DAG at 375x812t, 1050x700t, 900x700m, 1100x700m (and 320x700t fr, 375t fr).
  Every one: `paged: true`, `position: sticky`, z 3, no scroller between the line and `.main`, line width = view width. At the page's middle `lineTop == headBottom` (50 or 58), e.g. `375t graph middle: scroll 431, lineTop 50, headBottom 50`. `no-jump: worst |lineTop - max(natural - scroll, headBottom)| 0.0`.
  −, + and full page are inside the window and hit by `elementFromPoint`; presses work (graph 375t 349px<->280px, DAG 144<->96, 1050t/900m/1100m graph 720px<->540px, line offset 0). After a DAG "+" the line sometimes sits 5 to 10px under the bar because the scroll is then short of the sticking point: it is at its natural place, in sight.
  Full page: `fp.py <W>` (`<V>/fp-head.log`), from a scrolled view: `before: sticky, lineTop 50 = headBottom 50`; `in full page: static, lineTop 8`; `left: sticky` again (Graph stuck; DAG comes back at scroll 0, as on the base, `fp-base.log`). The `"out": false` in c1-head.log's "full page press" lines is a probe selector fault (`.app[data-fullpage]`), which fp.py replaces.
  "Before": base line top at -62.6 (375t), -177.8 (1050t), -219 (900m), -178 (1100m) on opening (`many-base.log`).
C2 PASS at 484a54b. `paged.py <W> c2` (`c2-head.log`): Kanban, Timeline, Gantt at 375t, 1050t, 900m, 1100m, 1400x860m, 1400x420m: at top, middle and end all three buttons `inside,hit` (Gantt − disabled, its narrowest).
  By real finger swipes, `c2touch` (`c2touch-head.log`): 375t scroll 335/335, 1050t 318/318, buttons `inside,hit`.
C3 PASS at 484a54b. `paged.py <W> c3 leave` (`c3-leave-head.log`): the closed batch's Graph and DAG at 375x812t do not scroll (`max: 0`; line at 304.19, buttons hit, presses work, full page in/out true).
  Sticking itself was therefore exercised two other ways: `c3pad` (the scratch demo's closed batch padded with CR-41..CR-54, `c3pad-head.log`): closed Graph `max 844`, `lineTop 50 = headBottom 50` at the middle, no-jump 0.0, 67 positions with nothing showing through, presses offset 0 (the closed DAG still does not scroll);
  and `c3space` (a 2000px spacer appended to `.main`, `c3space-head.log`): closed Graph stuck over scroll 254..487 and DAG 254..424, line offset 0, buttons hit, nothing through (27 and 20 positions), presses and full page work.
  The line leaves with its view (`== leave`: `view wholly past: lineTop -73.63 = viewBottom - 24`). Resizing 900 -> 1100 -> 375 -> 900 keeps `lineTop == headBottom`; a bar grown from 50 to 106px by the probe moves the line to 106.
C4 PASS at 484a54b. Stuck line, nothing through: screenshot strips identical at every scroll position (e.g. `375t graph show-through positions 71, differing []`), and the control with the line's ground removed differs at 70 of 71, so the check does see through a clear line. No shade over it: `.gshade` is `opacity 0` (`data-shade off`) in all 10 size/view pairs tried (`shade-head.log`).
  Above the line (`over.py <W>`, `over-head.log`): CR panel at 375t, 900m, 1100m, 1050t, Graph and DAG, every one of 205 points over the line hits the panel or its backdrop; project menu and planning-sync panel are on top at 103 to 105 of 105 points (the others are the popups' rounded corners, seen on the screenshots). Tooltips are native `title`s, not testable apart. z-index: line 3, head 5, menus 9/10, plan sync 20, dialog 50.
  At the top of the page the line is where it was: `vbar x,y,w,h` identical on base and head for all 20 size/view pairs (`top-head.log`, `top-base.log`); window screenshots differ only in the antialiasing of the buttons' glyphs.
C5 PASS at 484a54b. `many.py <W> c5` (`many-head.log`): In progress band's middle against the middle of the area from the stuck line's bottom to the bottom bar, after opening and after each Recentre that followed a real scroll: 375t en and fr -0.13px, 1050t 0.19, 900m -0.5, 1100m 0.0 (bound 2px).
C6 PASS at 484a54b. `many.py <checkout> c6` on base and head, 16 identical lines: full page at 375t and 900x700, line `static` at [8,8], box below it, the box scrolls (375t graph 0->167, 900m graph 0->300, 900m DAG 0->60; 375t DAG has nothing to scroll), line and box unmoved.
C7 PASS at 484a54b. `many.py <W> c7` and `c7more` (`c7-head.log`, `c7more-head.log`): Batches, two projects, 375t (box 349), 1050t (736), 700m (674), 520x800m (494). − and + shown, Narrow columns hidden.
  None kept: one column fills the box, + disabled, − on. − steps down to 124px (− then disabled), + back up to filling. Chosen narrower than the box: that width, next column in sight, + and − on. Chosen as wide or wider (540 on 349/494): fills, + disabled. No choice, wide -> narrow -> wide: [400] -> [fill] -> [400].
  The box snaps (`snap x mandatory`, scroll ends on a column start); the middle column stays on − and +; two-finger pinch 349->260->349; Ctrl+wheel 674->540->400->540->674 (two notches a step); narrow full page: one column fills.
C8 PASS at 484a54b. Every press in c7 was followed by a reload: `reload same` (width, buttons, `z=`, kept). Address `z=260` at 375t gives 260, `z=400` at 700m gives 400, `z=400` at 375t fills with + disabled.
C9 PASS at 484a54b. `many.py <checkout> c9` on base and head, 10 identical lines: Batches at 1400x860m, 900m, 1400x420m (steps 124..540, Narrow columns) and project Graph steps at 375t, 900m, 1400m, 1050t. The test diff only adds tests and extends the probe's stubs; the ladder tests pass in CI.
C10 PASS at 484a54b. `test_a_narrow_batches_page_steps_its_widths_up_to_one_column_filling_the_box` (`test_board_web_menu.py`, ladders for boxes 340, 500, 676, the filling step) with `web_batches_probe.mjs`, and `_phone_paged_graph_keeps_its_buttons` (`test_board_phone.py`, reads the shipped `batch-graph.css`: sticky, `top: var(--head-height`, no rule hides `data-zoom`). Green in the head's CI.
  Gap the PR body states, confirmed: no test reads `--gfill: 1` from the shipped sheet (the probe stubs `getComputedStyle`). C10 does not ask for it; my C7 runs exercise the shipped sheet.
C11 PASS at 484a54b. `uv run --script <W>/scripts/web_narrow_audit.py --widths 375,600,760,900,1100 --lang en` (`audit-head.log`, `audit-head.md`): `160 page and width pairs measured, 0 with a defect`, exit 0. The same with `--checkout <base>` (`audit-base.log`): also 160 pairs, 0 defects, exit 0. So no new fault.
C12 PASS at 484a54b. `git diff 5f04c61..HEAD`: `docs/chantier-web.md` (Batches and Graph paragraphs), `web/DESIGN.md` (paged line stays, DAG, Batches "Phone"), `docs/chantier-web/batches-phone.png` retaken. `git grep -niE "(width|zoom|−|\+).{0,60}(hidden|not shown|hide)"` on both texts: one hit, DESIGN.md:1103 "Only **Narrow columns** is hidden."
C13 PASS at 484a54b. `shots.py <checkout> <out> before|after`: the pairs are listed in `verifier/before-after.md`, images in `verifier/evidence/`. Attaching them to the PR is not judged by this pass.
  The look, each of the 11 images and `docs/chantier-web/batches-phone.png` opened as an image: fictional demo data only, no login name, no home folder, no path that holds either.
C14 PASS at 484a54b. `gh pr checks 759 --repo gsemet/chantier`: just check ubuntu pass (17m45s), windows 1/2 (29m31s), windows 2/2 (33m17s); eval-dry-run ubuntu (2m28s), windows (12m6s); scenario ubuntu (10m40s). `gh pr view`: head 484a54b, base 5f04c61, draft, open.
  Local long gate `work/gates/20261227-115908.log`, first line `gate CR-698 branch chantier/batch-37/cr-698-batch-view-buttons-stay-in-sight-and-the head 484a54bc238c92bea33fae37d808d115c332d185`, `$ just scenario`, last `result: pass at 484a54bc...` (budget WARN lines). `handoff CR-698`: `[x] long gate passed`. `hooks/` and `types/` untouched, so no `just mod`. macOS not waited for.

## New tests on the previous code
The claim holds. This CR adds tests, so these two (only) were run here against the base: the head's three test files copied into the base worktree, then
`uv run --no-sync --project <W> pytest -p no:cacheprovider --rootdir <base> -c <base>/pyproject.toml <base tests>/test_board_phone.py <base tests>/test_board_web_menu.py -k "paged_graph_keeps_its_buttons or narrow_batches_page" -q`
(`<V>/tests-on-base.log`): `1 failed, 32 deselected, 1 error`. The CSS test fails on its assertion (`assert False`); the narrow Batches test errors in its probe fixture, `TypeError: layout.steps is not a function` (the export does not exist there), so it fails for a missing function, not on a behaviour assertion.

## Notes (no claim fails on them)
- `test_board_web_menu.py`: the new test was inserted before the last line of the test above it, so `assert probe["legend"] == [...]` now runs inside the new test and the older test lost it.
- On a box under 540px, − then + back to the filling step keeps "540" and writes `z=540` (on wider boxes the kept value is "" with no `z=`), so a later wide window of that browser shows 540, not 400. DESIGN.md's "`z=` says any other width" is slightly inexact there. The Coder states the choice ("as in the project view").
