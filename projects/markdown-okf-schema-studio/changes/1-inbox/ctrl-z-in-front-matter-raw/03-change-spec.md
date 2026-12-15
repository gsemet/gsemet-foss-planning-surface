# Undo and redo work in the raw YAML field of the properties table

## Goal

A writer edits a front matter field that the properties table shows as raw YAML (for example
`metadata` with a nested block) and presses Ctrl+Z (Cmd+Z on macOS). The last typing in that field is
undone. Ctrl+Shift+Z or Ctrl+Y (Cmd+Shift+Z on macOS) restores it. The field stays open and focused,
and the document is not undone. Today the key does nothing in the field.

This is a P2 bug. There is no figure to measure. It ships in the running batch, batch-15.

## Cause

Proven by reading the code (`main` at abe058dd):

- The raw YAML box is a `textarea` opened by `openFrontmatterValueEditor` in
  `src/page/features/frontmatterValueEditor.ts`. Its key listener calls `keepUndoInControl`
  (`src/page/features/textControls.ts`).
- `keepUndoInControl` only calls `stopPropagation`. It neither cancels the key nor undoes anything:
  it relies on the browser to undo by itself.
- Block and table-cell boxes work differently. They cancel the key and let it reach VS Code, whose
  binding sends `previewEditCommand` back, and the page runs `document.execCommand("undo")`
  (`runEditCommand`, SwRS BLOCK-003). Front matter fields never take this path: the binding needs the
  context `markdownOkfSchemaStudio.previewEditing`, which only `previewEditOpen` turns on, and
  no front matter editor posts that message.
- No code was found that replaces the field's text while the writer types, so a re-render that drops
  the undo stack is unlikely.

The owner saw the bug on macOS, in the Studio custom editor. That fits the likely cause, which nobody
has reproduced yet: on macOS the browser does not undo on Cmd+Z by itself. The uncancelled key goes
to the application's Edit menu, so to VS Code's own undo. In the custom editor, VS Code 1.150.0 sends
that undo to the document before it considers the webview, so the field's typing stays. On Windows and
Linux the browser's own undo should work today.

**First step of the coder, before any change:** press the keys in the raw YAML field of a real window
and record the platform, the view and the result. Keys that work on Windows or Linux agree with the
cause above and are no reason to stop. If the field's undo stack turns out to be empty, or the cause
is otherwise different, stop and report it: the change below would not be the right one.

## What changes

### Page: the shared key handler

`keepUndoInControl` in `src/page/features/textControls.ts` applies the undo itself:

- Undo and redo are recognised by `editCommandOfKey` (`src/page/modules/editCommandKey.ts`): Cmd+Z
  and Cmd+Shift+Z on macOS; Ctrl+Z, Ctrl+Shift+Z and Ctrl+Y elsewhere.
- For those keys it calls `preventDefault` and `stopPropagation`, then runs
  `document.execCommand("undo")` or `("redo")` once on the focused field. One press is one step.
- Other Z and Y chords that it stops today (for example Cmd+Y on macOS) are still stopped, with no
  command. A key pressed during an IME composition runs no command.
- With nothing left to undo, the key changes nothing and still does not reach the document.

Block and table-cell boxes also call `keepUndoInControl`, but after `hostEditKey`, which already takes
their undo and redo keys. Keep that order: their undo does not change.

The host, the protocol, the key bindings of `package.json` and the edit lock do not change, and no
signal to the host is added. The field must not post `previewEditOpen`: that also takes the lock that
delays renders. So the fields answer to the default undo and redo keys above, and do not follow keys
that the writer rebinds in VS Code, as today.

### Page: the fields that get the fix

The fix covers every typed-text field of the page that has the defect. The two tables list them all.

Through `keepUndoInControl`, with no other edit:

| Field | File in `src/page/features/` |
| --- | --- |
| Raw YAML box, and the text, number and date inputs of a value | `frontmatterValueEditor.ts` |
| List item input | `frontmatterListEditor.ts` |
| Key editor input | `frontmatterEditor.ts` |
| Custom key input | `frontmatterMenu.ts` |

Other text fields of the page with the same defect, by reading. They are fixed in the same change, by
calling the same handler:

| Field | File in `src/page/` | Today |
| --- | --- | --- |
| "New field name" input | `features/frontmatterMenu.ts` | The key leaves the field and reaches VS Code |
| Label rename input | `modules/labelRename.ts` | The same |
| Search input of the file picker dialog | `features/hostDialogs.ts` | The same |
| New comment box | `modules/commentCompose.ts` | The key is stopped and left to the browser |
| Reply box of a comment | `modules/commentThreads.ts` | The same |
| Reply box of an inline thread | `modules/inlineThread.ts` | The same |
| Find and replace inputs | `modules/findBar.ts` | The same |

Modules that do not receive `textControls` get the function from a small shared module; the logic is
not copied. Each field keeps its other keys (Enter, Escape, Tab, arrows) as they are.

### Requirements

- `SwRS-MDOKFSTUDIO-FMEDIT-019`, scenario S10 and its Criteria: the key undoes or redoes the field's
  typing once, the field keeps the focus, and the document is not undone. Name the raw YAML box and
  the "New field name" input among the fields.
- `SwRS-MDOKFSTUDIO-BLOCK-069`, scenario S6: in a front matter field the page applies the undo; the
  text box no longer undoes "natively".
- `SwRS-MDOKFSTUDIO-TOOLBAR-009` (find bar) and the requirements that own the comment boxes, the label
  rename and the picker: add the behaviour where the text describes their keys.
- `SwRS-MDOKFSTUDIO-BLOCK-003` S2 ("undo, redo and select-all stay in the field") and
  `StRS-MDOKFSTUDIO-FMEDIT-001` ("undo keys typed in a field editor act on the field text only")
  stay true and are not edited.
- Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

### Documentation

- `docs/user/editing.md`: next to the paragraph on the undo keys of block and cell boxes, say that the
  undo and redo keys also work in the fields of the properties table and act on the field only.
- `CHANGELOG.md`, under `## Unreleased`: one `fix:` line.

## Decisions from the grill

1. Ctrl+Z, and Ctrl+Shift+Z or Ctrl+Y for redo, act on the typing in the raw field, as in any other
   text field of the page.
2. The scope is the raw YAML field of the properties table and every other typed-text field of the page
   with the defect, comment boxes and find bar included. They are listed above and fixed in the same
   change.
3. The cause and the test that fails today are stated in this specification.
4. P2 bug, no figure to measure.
5. The bug was seen on macOS, in the Studio custom editor (ctrlz-Q1).
6. The owner does the two manual macOS checks on their Mac before the merge request. The Verifier gives
   them the two gestures (ctrlz-Q2).
7. The fields do not follow undo keys that the writer rebinds in VS Code, as today. No new signal goes
   to the host (ctrlz-Q3).

## Out of scope

- The undo of block and table-cell boxes, and of the panels and palette inputs opened from them: they
  keep the VS Code path.
- Following rebound undo and redo keys in the fields of this change.
- Select all and delete line in front matter fields.
- Undoing a saved field: one document undo still reverts one save.
- When a field saves, closes or discards its text.

## Evidence

### The test that fails today

In `test/page/fmtableReqFrontmatter.requirements.test.ts`, tagged
`@tests_req SwRS-MDOKFSTUDIO-FMEDIT-019#S10`: open a raw YAML field, send Ctrl+Z and record the calls.
Expected: `preventDefault` called, `stopPropagation` called, and `execCommand("undo")` called exactly
once. Today only `stopPropagation` is called, so the test fails on every platform. Run it before the
fix and keep the red output.

### Other page tests

- Redo keys on macOS and elsewhere, Cmd+Y on macOS (stopped, no command), and a key during an IME
  composition (no command).
- One case for each field of the two tables above.
- The existing test "undo and redo keys in a field editor stop at the control, in the value and the
  key editor" keeps its assertions: the key still never leaves the field.
- The tests of block and cell boxes (`test/page/runtimeBlockEditor.test.ts`) pass unchanged.

### Real keys in a real VS Code window

A new real-input scenario, modelled on `test/integration/editKeys.test.ts`: open a raw YAML field,
type two chunks, undo twice, redo once. Wait for the effect of each press
(`test/shared/undoSteps.ts`). Check the field's text, that the field keeps the focus, and that the
document's text does not change. Run it in the custom editor and in the side preview.

CI runs this on Linux only, where it may pass before the fix. It guards against a regression; it does
not prove the macOS fix. The owner's two checks prove it.

### The owner's two macOS checks

CI has no macOS machine. The owner does both checks on their Mac, on a VSIX built from the pushed
head, before the merge request. The Verifier hands over that VSIX and these two gestures:

1. **Studio custom editor.** Open a Markdown file whose front matter has a nested `metadata` block.
   Open the raw `metadata` field, type a few characters, press Cmd+Z, then Cmd+Shift+Z. Expected: the
   typing goes, then comes back; the field stays open and focused; the rest of the document does not
   change.
2. **Side preview.** The same gesture in the preview beside the text editor. Expected: the same, and
   the text editor does not change.

The Verifier records the owner's answer for each check. Until the owner answers, the check is
reported as waiting for the owner. If one fails, the change goes back to the coder.

### Host matrix

Same steps in each cell: type, undo, redo in a raw YAML field.

| Host | Platform | Evidence |
| --- | --- | --- |
| Studio custom editor | macOS | Owner's check 1, with the fix; the case the owner saw fail |
| Side preview | macOS | Owner's check 2, with the fix |
| Studio custom editor | Windows | Real-input scenario run locally |
| Side preview | Windows | Real-input scenario run locally |
| Studio custom editor | Linux | Real-input scenario in CI (heavy jobs) |
| Side preview | Linux | Real-input scenario in CI (heavy jobs) |
| Web host (embedded Studio) | Chromium | Browser test: the field is undone and the document's own undo (`store.undo`) is not called |

A cell that nobody could run is reported as not run. It is never reported as passed.

### Gate

`just preflight` passes. The heavy CI jobs run on the branch with
`gh workflow run ci.yml --ref <branch> -f heavy=true`.

## Open questions

None.
