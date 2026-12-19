# Answers

Settled by the Chief of Staff (routine gaps, 2026-12-15), recommended options; the owner gave the factory mode (put it in the batch as soon as it is ready):
- Behaviour: Ctrl+Z (and Ctrl+Shift+Z / Ctrl+Y for redo) undoes and redoes the edits typed in the raw field, with the platform's text-undo behaviour, like any other text field of the page.
- Scope: the raw YAML field of the properties table; if other raw text fields of the page share the defect, the spec lists them and fixes them with the same change.
- The spec writer finds the cause (a state re-render that replaces the text and drops the undo stack, or a key handler that swallows the shortcut) and states the test that fails today.
- Priority P2 bug, no figure to measure.

Destination: running batch batch-15.
Grilled enough: yes (owner's factory mode, 2026-12-15).
Spec critic: no, a small bug in one page area.

Answers after the first specification (2026-12-15):
- ctrlz-Q1 (owner): seen on macOS, in the custom editor. The likely cause (macOS sends the key to VS Code's Edit menu) fits.
- ctrlz-Q2 (owner): the owner does the two manual macOS checks on their Mac before the merge request; the Verifier gives the two gestures.
- ctrlz-Q3 (Chief of Staff): the fields do not follow undo keys the writer rebinds in VS Code, as today; no new signal to the host.
- ctrlz-Q4 (Chief of Staff): "raw text fields" covers every typed-text field with the defect, including comment boxes and the find bar.
