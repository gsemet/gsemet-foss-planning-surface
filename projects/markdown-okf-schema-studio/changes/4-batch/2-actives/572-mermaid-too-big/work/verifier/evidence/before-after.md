# Before and after, CR-572 (PR 654)

Before: origin/main dc6771aacd3362ce037c17494ea702c7386f9a03, detached worktree. After: f185d05539464b601674c959c86056f83751fffa.
Same fixture (test/visual/fixtures/106-mermaid-compact.md), same scenarios v39 (light) and v40 (dark), 900 px pane, full page, then cropped to each diagram (state diagram = first, flow = second).
Reproduce after: `npm run visual:render` then `python test/visual/capture.py --scenario diagrams/v39-mermaid-compact-light-900 --scenario diagrams/v40-mermaid-compact-dark-900`, screenshots in out/reports/e2e/screenshots/visual/diagrams/.
Reproduce before: same commands in a detached worktree of origin/main with the fixture and a scenario without assertions (the assertions need the CR's code) copied in.

| pair | before | after |
| --- | --- | --- |
| state diagram, light | state-before-light.png | state-after-light.png |
| state diagram, dark | state-before-dark.png | state-after-dark.png |
| flow diagram, light | flow-before-light.png | flow-after-light.png |
| flow diagram, dark | flow-before-dark.png | flow-after-dark.png |

Height: state 901 -> 696 px (-23 %), flow 1809 -> 1365 px (-25 %). No username or home folder in any image (all opened).
