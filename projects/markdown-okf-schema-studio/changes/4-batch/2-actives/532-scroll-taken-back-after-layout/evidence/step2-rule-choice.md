# CR-532 step 2: choice of the rule for the reader's scroll in the frame of a height change

Chosen: rule (a), keep the browser's position and make it the anchor. Measured in Chromium 156 on the real
preview page (150 paragraphs, start 200, a paragraph above the window hidden in a frame callback, h = 36 px
lost, the key pressed while the main thread is held 400 ms so the pass finds a pending scroll). Scripts and
raw output: `step2-rule-measure.cjs` and `step2-rule-measure.txt` (3 runs per cell, all runs of a cell agree);
`step2-smooth.cjs`, `step2-smooth-duration.cjs` and their `.txt` (how long a smooth key scroll lasts);
`step2-rule-switch-temporary.diff` (the temporary lines that switched the rule, not in the change).

- (base) = the pass takes the scroll back (the code of 0e7bcf5f).
- (a) = the pass keeps the browser's position, makes it the anchor and reports it.
- (b) = the pass re-applies the stored anchor plus the reader's movement (a scroll the page makes itself, and a
  report it has to make by hand).
- Control (no height change): PageDown from 200 rests at 725 (the input scrolls D = 525 px).
- "Content shift" = how far the content under the reader moved from where the reader's own scroll would have put
  it, in px (0 = nothing moved under the reader's eyes).

## Results

| Launch and scenario | base | (a) | (b) |
| --- | --- | --- | --- |
| Instant scroll, pass finds the pending scroll (the bug) | rests 164, shift 524.6 px, reports `[200]`: the scroll is lost | rests 725, shift 36.4 px (= h), reports `[200,725]` | rests 689, shift 0.4 px, reports `[200]`: nothing reported (needs a hand-made report) |
| Smooth scroll (`--enable-smooth-scrolling`), the pass runs while the animation is in progress | rests 590-594, shift 95-99 px, reported (the animation was moved by the pass) | rests 725, shift 36.4 px, the animation is not cut, reports `[.., 725]` | rests 689, shift 0.4 px, the animation is not cut, reports `[.., 689]` |
| Smooth scroll, the pass runs before the first scroll event (no scroll pending) | rests 689, shift 0.4 px | same as base (the fix does not apply: no scroll is pending) | same as base |
| Instant scroll, the pass runs after the scroll (no pending scroll) | rests 689, shift 0.4 px | same | same |

Smooth scroll duration in this Chromium (`step2-smooth-duration.txt`): ArrowDown 142 ms, PageDown 154 ms, End
159 ms, Space 157 ms, from first move to the end. That is where `READER_INPUT_MARK_MS = 400` comes from (the
longest animation, with room for the frame of the change and a late pass).

## Reason

On what was measured, (b) is the better rule: its content shift is 0.4 px against 36 px for (a), and it did
not cut a smooth key scroll (in Chromium a scroll made by the page shifts a running key animation instead of
cancelling it). Its costs are that the page makes a scroll of its own, reports it by hand, and rests where the
browser and the host do not believe it is. (a) keeps the browser's position, shifts the content once by the
height `h` that was lost above the window (36 px here), and needs one line of the existing pass.

What decides is a case that could not be measured: a smooth wheel, touch or scroll-bar scroll cannot be
produced in headless Chromium (a CDP wheel is never animated, the scroll bar is hidden), so (b) cannot be
shown not to cut it. The specification's tie-break (keep (a), which makes no scroll of its own) is applied
on that unmeasured case. This is a judgment, not a measured tie, and the maintainer may reverse it: the
hand-over paragraph below says how.

## What was not measured

- A smooth wheel, touch or scroll-bar-drag scroll cut by the pass. A CDP wheel is never animated, even with
  `--enable-smooth-scrolling` (it moves in one step: 300 then 400), and the scroll bar is hidden in the
  headless launch. Only the key scrolls were animated (about 150 ms). So "(a) and (b) do not cut a smooth
  scroll" is measured for keys only. In (a) the pass re-applies only the anchor it has just taken from the
  browser's own position (the animation was not cut in the 3 runs); in (b) the pass calls a scroll, and in
  Chromium a programmatic scroll shifts a running key animation instead of cancelling it (measured: rest 689 in
  both smooth cells). Whether a wheel animation behaves like a key animation is unmeasured.
- A real VS Code window (the webview); like the reader's case, it has not been seen there.

## Hand-over

(b) looks viable for key scrolls (shift 0.4 px, animation kept). If the CoS wants it for the round 3 it is a
change of the `stabilizeLayout` branch and of the expected values in the Chromium test (rest 689, the report
made by hand); the wheel animation stays unmeasured either way.
