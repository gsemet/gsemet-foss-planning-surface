D = "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-"


def doc(number: str) -> str:
    return D + number + ".md"


EDITS = [
    # 116: the headings follow the registry order (Blocks first).
    (doc("116"), "- THEN the empty query shows headings Text, Blocks, Insert, Annotations, GFM and MyST in registry order,",
        "- THEN the empty query shows headings Blocks, Text, Insert, Annotations, GFM and MyST in registry order,"),
    (doc("116"), "| empty | commands under the headings Text, Blocks, Insert, Annotations, GFM and MyST in registry order,",
        "| empty | commands under the headings Blocks, Text, Insert, Annotations, GFM and MyST in registry order,"),
    # 116 notes
    (doc("116"), '"P11: no command shows a No command row; Enter and Tab are left to the editor" (No command).\n',
        '"P11: no command shows a No command row; Enter and Tab are left to the editor" (No command), "each heading, alert and admonition variant writes what its popover option writes" (variants against the popovers).\n'
        "- Method: test/page/runtimeEditorFlush.test.ts, unit test \"in MyST mode the block editor lists the MyST admonition before the alert of the same name\".\n"),
    # 117 notes
    (doc("117"), "- Method: the wiring of the preferred group in the editors (src/page/features/blockSourceEditor.ts and tableCellEditor.ts) is not asserted by a page test: the slash harness of the unit tests does not pass it.\n",
        "- Method: test/page/runtimeEditorFlush.test.ts, unit test \"in MyST mode the block editor lists the MyST admonition before the alert of the same name\" (the preferred group in the block editor); the wiring in the table cell editor (src/page/features/tableCellEditor.ts) is not asserted by a page test.\n"),
    (doc("117"), '"P11 r2: the best match being only fuzzy leaves Enter and Tab to the text unless the user moved" (loose best match).',
        '"P11 r2: the best match being only fuzzy leaves Enter and Tab to the text unless the user moved" (loose best match), "typing narrows the list and Backspace widens it again, the first entry lit each time" (typing narrows).'),
    # 118: the slash chord belongs to the Comment shortcut; no Alert shortcut exists.
    (doc("118"), "| the Alert shortcut's slash chord | the writer presses it | the menu never opens |",
        "| the Comment shortcut's slash chord (Cmd or Ctrl with /) | the writer presses it | the menu never opens |"),
    (doc("118"), 'the caret-move row of "Leaving the query closes the menu and keeps the text", "Chords, compositions and other keys are not taken by the menu"); the blur and destroy rows are deduced from the code (the blur listener in src/page/features/blockSourceEditor.ts) and no page test checks them (untested)\n',
        '"Leaving the query closes the menu and keeps the text" (caret and selection), "Chords, compositions and other keys are not taken by the menu")\n'
        "- Method: test/page/runtimeEditorFlush.test.ts (lost focus, a finished editor, Ctrl+B with the menu open, the Comment shortcut)\n"),
]
