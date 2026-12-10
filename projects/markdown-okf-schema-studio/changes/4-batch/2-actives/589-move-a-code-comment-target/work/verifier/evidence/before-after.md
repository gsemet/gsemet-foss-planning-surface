# CR-589 before and after

- Before: base `b425e9d69e32d2a3780418e012dbc2298e729df2` (detached worktree, removed afterwards).
- After: head `67983e2d3ef6fe41950ef5c60ce66e3148d8febf`.
- Fixture: `test/visual/fixtures/45-review-threads.md`. Local Windows captures.

| Before | After | What the pair shows |
| --- | --- | --- |
| `grips-before-light.png` | `grips-after-light.png` | Popover of a comment on a passage of code, light theme: no grip before, one grip at each end of the highlight after. |
| `grips-before-dark.png` | `grips-after-dark.png` | The same, dark theme. |
| `set-target-before-light.png` | `set-target-after-light.png` | A passage selected in a code block after opening the thread whose target is not found: only "Comment" before, "Set target" beside "Comment" after. The press that selects closed the popover; "Set target" stays offered for that thread. |

All pairs were captured. All six images were opened: no username, no home folder.

## Reproduce

Scenarios: `review-annotations/v42-code-target-grips-light-900`,
`review-annotations/v43-code-target-grips-dark-900`,
`review-annotations/v44-set-target-light-900`.

At the head, in the worktree:

```bash
npm run visual:render
.venv/Scripts/python.exe test/visual/capture.py --scenario review-annotations/v42-code-target-grips-light-900 --scenario review-annotations/v43-code-target-grips-dark-900 --scenario review-annotations/v44-set-target-light-900
```

On the base the scenarios do not exist: copy the head's `test/visual/scenarioDefinitions2.ts`,
`scenarioAssertions.ts` and `scenarioIds.ts` into a detached worktree of the base (page code stays the
base's), then run the same two commands. The capture fails its assertions there (no grip, no
"Set target"), which is the before state: log `../base-capture.log`; after: `../head-capture.log`.

## At 12537e6573144292c36f137ac8e5c90c5b1b66bc (base 2a9a2de7)

The three after frames were taken again at this head and are pixel-identical to the files above
(log `../head12537e6-capture.log`). The before frames are carried: the base move changed no
`src/page/` file and not the fixture.
