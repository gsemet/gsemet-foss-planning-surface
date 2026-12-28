D = "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-121.md"
EDITS = [
    (D, "| MyST | /details | Dropdown is listed before the GitHub Collapsible, because the MyST group wins a near tie |",
        "| MyST | /collapse | Dropdown is listed before the GitHub Collapsible, because the MyST group wins a near tie |"),
    (D, "| table cell | the menu is opened | only Bold, Italic, Strikethrough, Inline code, Colour, Link and Emoji are listed |",
        "| table cell, strict mode | the menu is opened | only Bold, Italic, Strikethrough, Inline code, Colour, Link and Emoji are listed |"),
    (D, "the alias strings other than these are asserted by no test, so the table of the boundary scenario is untested beyond them\n",
        "the alias strings other than these are asserted by no test, so the table of the boundary scenario is untested beyond them\n"
        '- Method: test/page/modules/slashMenu.test.ts, unit tests "an alias two commands share: the MyST one first in MyST mode, an exact label first in GFM" (shared aliases), "a command outside its mode or place is not listed" (refusals), "a command found by an alias runs as its palette button, picker or dialog included" (same edit, picker or dialog)\n'),
]
