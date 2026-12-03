# CR-541 take 4: plan for the next Driver (not started)

Lease 3 could not start a Coder: `error: CR-541: round limit 3 reached; hand back blocked, only the user grants more (`order rounds`)`.
Nothing changed since take 3. One more round is enough (`clip.md` and `scenario.mjs` in
`work/clip/drawio-excalidraw-files/`, then setup, take, render, check).

## Times after the shift (seconds)

| Item | Take 3 | Take 4 |
| --- | --- | --- |
| Mark 1 | 0.3 to 1.5 | 0.3 to 1.7 |
| Zoom start (0.6 s) | 1.5 | 1.7 (lands 2.3) |
| Mark 2 | 2.2 to 3.1 | 2.4 to 3.3 |
| File write (silent) | 3.2 | 3.2 (see below) |
| Mark 3 | 4.6 to 6.9 | 4.4 to 5.8 |
| Zoom hold end (`hold to`) | 7.1 | 6.0 (at 1x from 6.6) |
| Length | 8.5 | 7.4 |
| Beat 1 / 2 / 3 | 0-2.0 / 2.0-3.4 / 3.4-8.5 | 0-2.3 / 2.3-3.6 / 3.6-7.4 |

`AT = { mark1: [0.3, 1.7], zoom: 1.7, mark2: [2.4, 3.3], write: 3.2, mark3: [4.4, 5.8], zoomOut: 6.0, end: 7.4 }`

- `ZOOM_TARGET` 1.75. The write comes before mark 2 ends: `run` must write (and poll) at 3.2 and still unmark 2 at 3.3.
  Today `run` unmarks 2 first, then writes.
- Redraw guard: write 3.2 and mark 3 at 4.4 leave 1.2 s. Measured redraws: 0.66, 0.72, 0.72 s (accepted takes),
  1.0 and 1.16 s (refused with the old guard). All fit. A slower one is refused and retaken.
  A fast redraw (about 0.7 s) shows at about 3.9 s, 0.5 s before mark 3 fades in: a fixed time cannot land on
  every redraw. Say what the take measured (`redrawnAt`, `mark3At`) in `clip.md`.
- Moving the write earlier than the take 3 value departs from "the file write moves 0.2 s later" (point 2) in favour
  of point 8 ("write the file early enough"). Say so in `clip.md`.
- Mark 2 at 1.75 (estimate from take 3's `check.json`, window 1169 x 660, mark 2 about 455 x 255 CSS px; not
  measured): the part visible above the caption band is about 668 x 323 CSS px, so mark 2 fits. The text editor
  strip at the left shrinks from about 170 to about 80 CSS px. The scenario's own check proves it in the take.
- Pictures: `03-zoomed` is taken at (1.7 + 6.0) / 2 = 3.85 s, near the redraw: it may show either flow.
- Unchanged: `setup` with no `--vsix` (Marketplace 1.14.1), half-width layout, `check` passes, 24 fps, no commit,
  no branch, no real take. Hand back `blocked approval: storyboard` (plain form).
