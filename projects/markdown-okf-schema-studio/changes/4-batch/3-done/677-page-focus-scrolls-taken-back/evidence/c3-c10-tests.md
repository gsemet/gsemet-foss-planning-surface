# CR-677, C3 to C10: the new tests on the base and at head

"Base": the same compiled tests with `src/` put back to commit `2ad92058` (patch reverted for the run,
then restored and compared). "Head": the change. Windows, Chromium 160.0.8195.19 headless. The machine
ran at about 100 % CPU for other work during most of these runs.

Commands, from the worktree, after `npm run compile`:

- page: `node --import ./scripts/register-myst-patches.mjs --test out/test/page/ownScroll.test.js out/test/page/modules/findBar.test.js out/test/page/hostDialogs.test.js`
- Chromium: `STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test out/test/page/ownScrollInChromium.test.js`

## C3: page tests, one per call of section 2 (`test/page/ownScroll.test.ts`)

Each with a height change in the same frame.

| test | base | head |
|---|---|---|
| an arrow key in a radio group | fail | pass |
| opening the field in a list field | fail | pass |
| moving an item with its handle | fail | pass |
| dropping a dragged item | fail | pass |
| ending a drag | fail | pass |
| Backspace on an empty item | fail | pass |
| removing an item | fail | pass |
| Enter for a new item | fail | pass |
| the Add item button | fail | pass |
| an arrow key in a tab set | fail | pass |
| Shift+Tab from the Copy button | fail | pass |
| Reply with an empty field | fail | pass |

## C4: page tests (`test/page/ownScroll.test.ts`)

| test | base | head |
|---|---|---|
| a focus move to an element already in view keeps nothing: the anchor is applied again | pass | pass |
| with a list field open, a second height change leaves the focused item where the scroll put it | fail | pass |

The first passes on the base because the base keeps nothing at all for a focus move: it is the
control that the change keeps nothing either when nothing moved.

## C5: Chromium (`test/page/ownScrollInChromium.test.ts`)

| test | base | head, final code, 10 runs of the two C5 tests alone |
|---|---|---|
| an item added to a list field taller than the window | fail: the focused input at -838 to -806 of 600, page at 1154 | 10 of 10 pass |
| an arrow key in a radio group taller than the window | fail: the focused option at -202 to -188 of 600, page at 550 | 10 of 10 pass |

At head each test asserts that the focused element is in the window and that the position is reported.

History of the runs at head:

- ten runs of the two C5 tests alone: 10 of 10 pass;
- ten runs of the whole file (9 tests): 9 passed 9 of 9; run 6 had 3 tests stopped by the 180 s test
  timeout, with no assertion failure: the list item test, and two tests of the base that this change does
  not touch (folded section, contents column);
- a later `just check`: the list item test failed once in its setup ("the page reports the scroll it
  starts from"): it scrolled away without waiting for the settling pass of the editor it had just opened,
  which can apply the anchor again. The test now waits for the page at rest first. After that change:
  10 of 10 again (the table above), the whole file 9 of 9, and `just check` passed.

Time of the file, all on a loaded machine:

| what | duration |
|---|---|
| before: the file of the base (3 tests), lighter load | 12.6 s |
| the same 3 tests, just before the ten runs of the file | 30.5 s |
| after: the file (9 tests), ten runs before the setup change | 67, 28, 35, 97, 371, 715 (3 timeouts), 163, 246, 166, 173 s |
| final code, back to back: the 3 tests of the base, then the file | 100 s, then 135 s |

The durations follow the load of the machine.

## C8: Chromium, the find bar

| test | base | head |
|---|---|---|
| Escape closes the find bar at its match: the block takes the focus back and the page does not move | fail: the page stays at 1543, not 41 | pass |
| Escape in the find bar right after a height change leaves the match in the window | pass | pass |

The second passes on the base because there the settling pass of the height change applies the stored
anchor again, which undoes the scroll of the focus given back. It guards that the change keeps that.

## C9: Chromium, a confirmation

| test | base | head |
|---|---|---|
| closed with Cancel: the block out of the window takes the focus back, the page does not move | fail: the page stays at 1500, not 41 | pass |
| closed with Escape: the same | fail: the page stays at 1500, not 41 | pass |

## C10: page tests of the two closings

| test | base | head |
|---|---|---|
| `modules/findBar.test.ts`: Escape and the Close button give the focus back without scrolling to what takes it | fail | pass |
| `hostDialogs.test.ts`: an answer and Escape give the focus back without scrolling to what takes it | fail | pass |

## C6: the tests that existed

`ownScroll`, `runtimeScroll`, `modules/findBar`, `runtimeFindFromBlockEditor`, `hostDialogs`: 141 of
141 pass at head. `readerScrollInChromium`: 3 of 3. `ownScrollInChromium`: its 3 tests of the base pass.
The diff of `test/` removes no assertion line.

## The browser probe

`test/page/scrollProbe.ts`: `hide` and `keyInWindow` take the selector of the elements whose height
change the probe may use (`p` by default, as before), because the properties table of the list test
has no paragraph above the reader.
