## Summary

In a grill the user mostly read about the change. The Griller now shows a rendering in the chat when a question is visual, in the product's current look; it writes a short recap before each round, and the last question comes after a summary and the final mock. It asks through the host's question tool, several questions per call, and ends its own session with a message saying whether the session can be closed.

## Deliverables

- New help topic `grill-visuals`: show unasked, a mock is a prototype kept in `prototypes/NN-<idea>/`, the current look by default (one exception: the user asks for a new look), a page too wide scrolls or gives its path, the recap before each round, the summary then the final mock before the final question. The Griller must read it; the Chief of Staff's card only names it.
- New host row `show-visual`: T3 Code (`html_preview` then `html_render`, one page with an A/B/C switch), Claude Code and Copilot (no means recorded: offer a file with its path, or text).
- Board's headless Griller: reads the topic by its path and offers a file or text.
- Spec writer cites the retained mock as the visual reference; the pages describing the CR folder say a mock is a prototype.
- Griller card: questions always through the question tool, never a "1.A, 2.B" list; a closing message in two forms naming each CR's state. T3 Code's `ask-questions` row names `AskUserQuestion`.
- Proof files for `show-visual`, the `ask-questions` addition, the raised byte figures and one test on the shipped cards.

## Blast radius

Grade: 1. Cards, host data, docs and tests only; no CLI code. A plain `git revert` restores the previous behaviour.

## Known gaps

- The recap staying visible while a question is open was not tested separately.
- "Reads as the real page" was judged on the trial card only, not on a mock of a whole page.
- Several questions in one `AskUserQuestion` call on T3 Code: the trial asked one.
- The closing message and the unasked use of the question tool: no Griller session has run with the new card; the tests prove the text, not the behaviour.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests (`test_grill_visuals.py`, the host rows and byte figures)
- [x] Local gates at `0290b09`: `just check-changed origin/main` (531 passed); long gate `scenario` passed at `0290b09`
- [x] Review: approved at `0290b09`
- [x] Verified at `0290b09`
- [x] CI green at `0290b09`

</details>
