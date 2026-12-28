## Summary

The Studio can be embedded in a web application. The four paths of that use case had an accepting test but no test marked as testing them, and neither set of walks (a test that goes through every step of a path) proved every step. Completing them found a defect: in an embedded Studio, the undo, redo, select all and delete line keys did nothing inside a block or table-cell text box.

## Deliverables

The editing keys now work in an embedded Studio. In VS Code, the page hands the key to VS Code, which sends the command back; a web application has no VS Code, so the page applies the command of the default key itself.

```mermaid
sequenceDiagram
    participant W as Writer
    participant P as Studio page
    participant V as VS Code
    W->>P: Ctrl+Z in a text box
    P->>P: cancel the native action
    alt inside VS Code (unchanged)
        P->>V: the key reaches the key bindings
        V->>P: previewEditCommand
    else inside a web application (new: before, nothing happened)
        P->>P: run the command
    end
```

Each of the four paths is now walked twice by real clicks and key presses, on a test page and on the sample application built against the packed package:

| Path | What the walk proves |
| --- | --- |
| Open, edit, report, undo | The text is shown with nothing reported; two edits are two reports; Ctrl+Z and Ctrl+Y report the undone and redone text. |
| The application sets a text during an edit | The typing stays and a notice offers Reload; after Reload the new text is shown, nothing is reported and undo changes nothing. |
| The mode changes at run time | A typed text not yet written is reported before the call resolves; limited mode allows ticks and comments; read-only mode refuses edits. |
| Dispose, then a new Studio | The typed text is in the last report; no frame or worker is left; a new Studio shows the saved text. |

## Changes

- `src/page/features/textControls.ts`: an embedded page runs the editing command of the default key itself.
- `test/page/hostHandBack.test.ts`: unit tests of that behaviour, and of VS Code keeping the command to itself.
- `test/host-web/studioInChromium.test.ts`, `test/embed/editing.test.ts`, `test/embed/sampleHarness.ts`: the walks completed; scripted `fill`, `blur()` and selections replaced by real keys and double clicks; the test-page walks are marked as testing the four paths.
- Test markers that named another scenario are moved or removed (notices and pickers, engines, message classes, settings, and two markers of the embed use case itself).
- Requirements (two editing requirements and the guidelines) and the testing documentation say the same.

## Impacts

In a web application that embeds the Studio, undo, redo, select all and delete line now work in text boxes. VS Code behaves as before. No visual change.

## Blast radius

Grade: **1**. The code change is one branch taken only by an embedded page; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (the new unit test of the embedded page fails on the previous code; each walk fails when its path is broken on purpose)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` at a784667 passed every step but the unit tests (9000 pass, 1 fail, a picture-frame geometry test that this change does not touch and that passes when run alone, on a heavily loaded machine)
- [x] Review at a784667
- [ ] CI green

<details>
<summary>Evidence of the walks</summary>

Each walk was run against a temporary, uncommitted break of the product:

| Path | Break | Both walks fail at |
| --- | --- | --- |
| Edit and undo | the undo key is ignored | the report expected after undo |
| Text set during an edit | the set text never counts as touching the edit | the Reload notice |
| Mode change | the typed text is not written first | the report expected before the mode call resolves |
| Dispose | the typed text is not written first | the last report expected before dispose resolves |

20 runs in a row of the eight walks on one Windows machine: every run passed, with no retry of the "typed and not yet written" step.

</details>

## Known gaps

- In read-only mode the unavailable Comment button is disabled and says why, but looks like an enabled one. Not changed here.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
