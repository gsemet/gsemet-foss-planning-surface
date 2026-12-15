# Answers

Settled by the Chief of Staff (routine gaps, 2026-12-15), recommended options; the owner gave the factory mode (put it in the batch as soon as it is ready):
- Behaviour: Ctrl+Z (and Ctrl+Shift+Z / Ctrl+Y for redo) undoes and redoes the edits typed in the raw field, with the platform's text-undo behaviour, like any other text field of the page.
- Scope: the raw YAML field of the properties table; if other raw text fields of the page share the defect, the spec lists them and fixes them with the same change.
- The spec writer finds the cause (a state re-render that replaces the text and drops the undo stack, or a key handler that swallows the shortcut) and states the test that fails today.
- Priority P2 bug, no figure to measure.

Destination: running batch batch-15.
Grilled enough: yes (owner's factory mode, 2026-12-15).
Spec critic: no, a small bug in one page area.
