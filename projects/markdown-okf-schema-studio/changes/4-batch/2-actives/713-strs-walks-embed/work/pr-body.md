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
- Test markers that named another scenario of a software requirement are moved or removed (image addresses, notices and pickers, the content policy, message classes), and one is added (a refused unknown theme).
- Requirements (two editing requirements and the guidelines) and the testing documentation say the same.

## Impacts

In a web application that embeds the Studio, the Copilot canvas included, undo, redo, select all and delete line now work in text boxes. VS Code behaves as before.

No visual change: the change is in what keys do; nothing is drawn differently. In Chromium, the five keys changed nothing in a block or a cell text box before the change, and act after it.

## Blast radius

Grade: **1**. The code change is one branch taken only by an embedded page; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (the new unit test of the embedded page fails on the previous code; each walk fails when its path is broken on purpose)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` at 82a163c (carried from a784667) passed every step but the unit tests (9000 pass, 1 fail, a picture-frame geometry test that this change does not touch and that passes when run alone, on a heavily loaded machine; the unit tests pass in CI at 82a163c)
- [x] Review at 82a163c (carried from a784667)
- [x] CI green at 82a163c ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52270761260)); the jobs that start a real VS Code did not run for this pull request

<details>
<summary>Evidence of the walks</summary>

At a784667 (carried: same files as the head), each walk was run against a temporary, uncommitted break of the product:

| Path | Break | Both walks fail at |
| --- | --- | --- |
| Edit and undo | the undo key is ignored | the report expected after undo |
| Text set during an edit | the set text never counts as touching the edit | the Reload notice |
| Mode change | the typed text is not written first | the report expected before the mode call resolves |
| Dispose | the typed text is not written first | the last report expected before dispose resolves |

20 runs in a row of the eight walks on one Windows machine: every run passed, with no retry of the "typed and not yet written" step.

</details>

<details>
<summary>Each step of each path, and what proves it in both walks</summary>

Every line below is asserted on the test page and on the packed package.

| Path | Step | Assertion |
| --- | --- | --- |
| Edit and undo | the application creates the Studio | the text is shown and nothing is reported |
| | the reader edits a block, then edits again | the whole text is reported each time |
| | the reader leaves the block, presses Ctrl+Z, then Ctrl+Y | the undone text, then the redone one, is reported |
| Text set during an edit | the application sets a text that changes the open block | the typing stays and a notice offers Reload |
| | the reader clicks Reload | the new text is shown, the editor is closed, nothing is reported |
| | the reader presses Ctrl+Z | nothing changes and the new text is still shown |
| Mode change | a typed text is not yet written and the application sets limited mode | the text is reported before the call resolves; the editor and the Edit button go |
| | the reader ticks a task and comments a word | each is reported, and the comment names the user |
| | the application sets read-only | no Edit button; the E key, a click on a paragraph and on a checkbox change nothing; Comment is unavailable |
| Dispose, then a new Studio | a typed text is not yet written and the application disposes the Studio | the text is in the last report, before the call resolves |
| | after dispose | no frame and no render worker are left, and `setText` on the old instance brings nothing back |
| | the application creates a new Studio | it shows the saved text, and an edit is reported |

</details>

<details>
<summary>Assertions added or replaced, and test markers corrected</summary>

- Every earlier assertion is still made, as it was or in a stricter form.
- Scripted `fill`, `blur()` and selections became typing, Ctrl+Enter and double clicks.
- Added: the typed text is not yet written when the application calls; the lists of reports are exact; Reload reports nothing; in limited mode a comment is added; in read-only mode the Edit button is absent and a click on the checkbox changes nothing; after dispose no worker is left and the new Studio shows the saved text.
- The mode-change and dispose walks no longer use the sample's Dispose button or its log for the order of reports: the order is read around the call.
- Markers moved: the new image address test marks notices and pickers; the validator tests mark the scenario on schema validation under the content policy; a rendering test marks "the address of an image comes from the application" instead of "an address on a new origin widens the policy", with a new assertion. Marker added: a settings test marks the refusal of an unknown theme.
- Markers removed: one reply test no longer marks the scenario on message classes, and one image test no longer marks "an address on a new origin widens the policy". Other tests keep both.

</details>

<details>
<summary>CI jobs that run the walks</summary>

| Job | Before this change | With it | Limit |
| --- | --- | --- | --- |
| [`visual`](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52253607648/job/161590740620) (test page) | 8 min 22 s | 8 min 31 s | 12 min |
| [`embed`](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52253607648/job/161590400336) (packed package) | 2 min 50 s | 2 min 45 s | 15 min |

None of the walks was skipped. Times and logs carried from a784667 (same files as the head).

</details>

## Known gaps

- In read-only mode the unavailable Comment button is disabled and says why, but looks like an enabled one. Not changed here.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
