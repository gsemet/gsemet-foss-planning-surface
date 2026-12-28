# CR-705: two red jobs of run 52172303782 (head e35a284d)
- visual-3: TEST fault. EDIT-010 drags while the toolbar load hint moves the page (up to 13.6 px); Linux Blink then ends the selection at the start of the "first" line.
- stress (2): TEST trigger of a documented product limitation (WORK-020 Known issue, already on main): Ctrl+Home in the frame of a height change is scrolled back.
- Fix in two test files (below); no product change needed in this CR.
- integration ran scenarioPalette green in the same run, but can flake on it too; no other walk or acceptance found exposed.
- Not proved (visual-3): the CI timing itself (no trace of the walk in the artifacts); same string obtained with Linux editing emulated and late frames.
- Not proved (stress): replayed on the walk bench (same page bundle), not in real VS Code on Linux (CI kept no scroll state).
- Not proved (fixes): run on Windows with emulation only, not on Linux; the next heavy run confirms them.

## Reproduction
From the worktree, after a build; `D` = this folder. Both are intermittent: repeat. Outputs and rates: `evidence/debugger-repro-52172303782.txt`.

- Walk: `RAF_DELAY=30 node -r D/unix-editing.js --import ./scripts/register-myst-patches.mjs --test --test-isolation=none --test-name-pattern="copied selection" out/test/walks/editing.test.js` (control: add `UNIX_EDITING=0`). `CPU_RATE=5` or `6` instead of `RAF_DELAY` also fails it.
- Drag behaviour alone: `node D/probe-behavior.js`.
- Stress: `NO_PAUSE=1 UNIX_EDITING=0 node -r D/unix-editing.js --import ./scripts/register-myst-patches.mjs D/probe-palette.test.js` (reverted when `home+1s` shows `scrollY=394 text.top=-112.4`; `DRAWN=1` keeps it).

## 1. visual-3: EDIT-010 "the raw copy"
Cause:
- `select` (`test/walks/editing.test.ts`) measures the two points and drags within about 1 s of the load.
- The toolbar load hint (PREVIEW-075, `src/page/modules/toolbarCollapse.ts`) starts two frames after the load, unrolls the toolbar for 700 ms and shifts the content by up to 13.6 px. A press cancels it.
- The release point then lands above the "first" text line, in the top padding of the cell. Linux Blink puts the caret at the start of that line (`"first":0`), so the raw copy stops at `| one`; Windows keeps x (`"first":5`), hence green there.
- A mouse log of a failing run showed: press with no hint yet, release with the hint open, focus `"first":0`.
- Under CPU throttling the same race also gives an empty selection (`actual: ''`), so a slow machine of any OS is exposed.

Place to fix: `select`, before measuring: `await drawn(walk.page); await hintOver(walk.page);`, importing `drawn` next to `hintOver` from `../page/chromiumPage`. Keep `drawn` first: the hint starts two frames late, so `hintOver` alone can pass before it starts.

Product or test: test. The content moving under a press during the hint is the specified hint behaviour, already on main.

## 2. stress (2): "the top of the editor in view"
Cause:
- The "tall editor" step (`scenarioPalette`, `test/integration/realInput/textEditing.ts`) types 45 lines at delay 0, then presses Ctrl+Home at once.
- The caret reveal scrolls up (scrollY 394 to 106). The layout pass of the last height change is still pending (`stabilizeLayout`, `src/page/features/scrollCore.ts`): keys in a textarea are not reader input there, so it restores the edit anchor (`applyAnchor`, back to 394).
- The text box stays at top -112, so the wait never passes. It passes when the first poll reads before the scroll back, hence intermittent.
- With Ctrl+Home marked as reader input (synthetic wheel on its keydown), the scroll was kept 8 of 8: this confirms the mechanism.

Place to fix: same step, between the typing loop and Ctrl+Home, wait two animation frames in the preview frame (`(await findCurrentFrame(page))?.evaluate(...)`, the pattern of `test/integration/realInput/wideTableTab.ts` line 83).

Product or test: the behaviour is the product's, but it is the Known issue of SwRS-MDOKFSTUDIO-WORK-020, untouched by this CR (no `src/page` diff), and needs a key within one frame of a height change. Fix the test. Hardening `scrollCore.ts` would change WORK-020: not a small fix for this CR.

## Who else is exposed
- Run 52172303782, `integration (2)`: `passed: real-input/palette (3633 ms)`, same `scenarioPalette`. It runs in the default real-input run and in stress `palette`: the one fix covers both.
- `palette-slash.acceptance.ts` does not call it, and no other walk or acceptance found types at delay 0 then presses Ctrl+Home.
- `select` is used only by EDIT-010 (S1 and S2): the one fix covers both. The other mouse walks looked at come after `clickEdit`, which already awaits `hintOver`, or only use the wheel.
