# CR-717 C10: Mermaid before and after, the set to look at

24 pictures, each side by side: before on the left (origin/main drawing, ef8600c1, Mermaid 12.4.1),
after on the right (5265e89c, Mermaid 13.0.0). Both sides rendered on this Windows machine from the same
diagrams, at a 900 px pane. Folder: `work/verifier/evidence/`.

ef8600c1 is an earlier origin/main than today's 68d0e104. Between ef8600c1 and 68d0e104 the Mermaid
drawing code did not change (only the theme observer moved to another module).

## The five earlier regressions

| # | Earlier regression | At 5265e89c |
| --- | --- | --- |
| 1 | Sequence: note text spills out of its box | Fixed |
| 2 | Gantt, dark: done-task label unreadable | Fixed |
| 3 | High contrast: labels no longer follow forced colours | Remains, now on purpose (CHANGELOG: the diagram looks as it does without forced colours) |
| 4 | ER, dark: optional circle filled white | Fixed |
| 5 | Mindmap: mismatched underline under each node | Fixed |

## For your eye

- Gantt: text is about 10 % smaller than before, because the chart is now drawn wider than the column and
  scaled to fit. The date axis is about 6 px on screen. It was unreadable before (dates on top of each other).
- Sequence: the title `[every save]` of the loop now takes two lines; the stick figure is larger.
- Mindmap: the layout is now a tree on both sides of the root, no longer spread around it.
- High contrast is Chromium's emulation, not a real Windows high contrast session.

## Pictures

Sequence (note text)

- `sequence-light-final.png`
- `sequence-dark-final.png`
- `sequence-cream-final.png`
- `sequence-high-contrast-final.png` (regression 3)

Gantt: bars and date axis no longer squashed

- `gantt-light-final.png`: 'Review' is now small black text inside the red bar (before, beside the bar).
- `gantt-dark-final.png`: darker done, active and critical bars, labels readable.

Mindmap: new layout, no underline

- `mindmap-light-final.png`
- `mindmap-dark-final.png`
- `mindmap-high-contrast-final.png` (regression 3: white and grey labels where the browser painted them black)

Entity relationship

- `er-light-final.png`: relationship labels boxed.
- `er-dark-final.png`: every attribute row is readable (before: blank light rows), circle hollow.

Flowchart: more compact, edge labels boxed, smaller arrowheads

- `flowchart-light-final.png`
- `flowchart-dark-final.png`
- `flowchart-cream-final.png`

Class: tighter, edge label boxed, inheritance triangle touches its box

- `class-light-final.png`
- `class-dark-final.png`

State: end marker ringed, note on one line, edge labels boxed

- `state-light-final.png`
- `state-dark-final.png`

Treemap, Sankey, pie: no visible change

- `treemap-light-final.png`
- `treemap-dark-final.png`
- `sankey-light-final.png`
- `sankey-dark-final.png`
- `pie-light-final.png`
- `pie-dark-final.png`: slices have very low contrast before and after (not from this change).

## Not part of this set

`ci-*-head.png` (19 pictures, same folder) pair the visual scenarios for the pull request: before from the
CI artifacts of ef8600c1 (Linux fonts), after captured at 5265e89c on Windows. Fonts and page text differ
for that reason. In `ci-state-compact-high-contrast-head.png` the before capture had also dropped forced
colours (a fault of the old full-page capture). The other files of the folder are earlier passes.
