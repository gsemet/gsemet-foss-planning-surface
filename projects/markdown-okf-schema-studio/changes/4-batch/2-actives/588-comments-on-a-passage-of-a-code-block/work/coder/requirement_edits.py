"""Write the requirement changes of CR-588 into the bundle of the worktree given as argument."""

import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(sys.argv[1]) / "requirements" / "tiers"
SWRS = ROOT / "swrs" / "review-annotations"
pending = {}


def read(path):
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def stage(path, text, crlf):
    pending[path] = (text.replace("\n", "\r\n") if crlf else text).encode("utf-8")


def sub(text, old, new, label):
    assert text.count(old) == 1, (label, text.count(old), old)
    return text.replace(old, new)


def edit(number, pairs, scenarios=()):
    path = SWRS / f"SwRS-MDOKFSTUDIO-REVIEW-{number:03}.md"
    text, crlf = read(path)
    for old, new in pairs:
        text = sub(text, old, new, number)
    if scenarios:
        declared = "".join(f"- id: {sid}\n  title: {title}\n" for sid, title in scenarios)
        text = sub(text, "annotation_exemption: false\n", declared + "annotation_exemption: false\n", number)
    stage(path, text, crlf)


def new(number, scenarios, body):
    path = SWRS / f"SwRS-MDOKFSTUDIO-REVIEW-{number}.md"
    text, crlf = read(path)
    head, rest = text.split("### Scenario: <", 1)
    links = rest[rest.index("<!-- okf:links:start -->"):]
    declared = "scenarios:\n" + "".join(f"- id: {sid}\n  title: {title}\n" for sid, title in scenarios)
    head = sub(head, "annotation_exemption: false\n", declared + "annotation_exemption: false\n", number)
    head = sub(head, "exemption_reason:\n", "exemption_reason:\ndefault_owner_email: gaetan@xeberon.net\n", number)
    stage(path, head + body.strip("\n") + "\n\n" + links, crlf)


new(237, [
    ("S1", "A written target reads back"),
    ("S2", "A target that cannot be read"),
    ("S3", "The target element is kept"),
    ("S4", "A thread without a target"),
    ("S5", "A new thread on a passage of a code block"),
], """
### Scenario S1 (nominal): A written target reads back

- GIVEN a passage of a code block whose text holds `-->`, `</comment>`, `</target>`, `&amp;`, a tab and an emoji, over several lines
- WHEN the thread block is written, with LF or CRLF line endings, and the document is read again
- THEN the thread holds the same block rank, start and end positions and text, the emoji counting one column
- AND nothing in the text ends the HTML comment or the target element early

### Scenario S2 (refusal): A target that cannot be read

| Input | Outcome |
| --- | --- |
| a `kind` other than `code`, or none | the thread block is not valid |
| an unknown or repeated attribute | the thread block is not valid |
| a `block` or a line below 1, a position that is not `line:column`, an end before the start | the thread block is not valid |
| an empty text, or one of more than 10 000 characters | the thread block is not valid |
| no `</target>` line, a second target, a target after a message | the thread block is not valid |
| a create message whose target breaks one of these rules | dropped without an answer |

### Scenario S3 (nominal): The target element is kept

- GIVEN a thread with a target
- WHEN it is replied to, resolved, reopened, or its misplaced marker is repaired
- THEN the target element stays byte for byte
- AND a delete removes it with its thread block

### Scenario S4 (boundary): A thread without a target

- GIVEN a thread block with no target element around a code block
- WHEN the document is read
- THEN the thread is a thread on the whole block, as any thread without a target

### Scenario S5 (nominal): A new thread on a passage of a code block

- GIVEN a passage of a code block, at top level, in a list item or in a note
- WHEN the new thread is written
- THEN the two markers stand around the whole top-level block, no line of the code changes, and the thread block holds the target element before its first comment

### Verification notes

- Method: test. `test/core/comments/codeTarget.test.ts` (every scenario), `test/session/codeTargetComments.test.ts` (the malformed create message) and `test/core/render/writingSkill.test.ts` (the shipped examples read back).
- Criteria: Reading what was written gives the same target, and each broken input gives the result of its row.
""")

new(238, [
    ("S1", "The text at its stored start"),
    ("S2", "The text moved inside its block"),
    ("S3", "The text is not in its block"),
    ("S4", "The rank of the code block"),
    ("S5", "An orphaned thread"),
], """
### Scenario S1 (nominal): The text at its stored start

- GIVEN a thread with a code target whose text stands at the stored start of the named code block
- WHEN the document is read
- THEN that is its passage, even when the same text appears elsewhere in the block

### Scenario S2 (boundary): The text moved inside its block

| Occurrences in the named block | Passage taken |
| --- | --- |
| one, elsewhere than the stored start | that one |
| several | the nearest to the stored start, the distance counted in code points |
| two at the same distance | the one after the stored start |

### Scenario S3 (refusal): The text is not in its block

- GIVEN a thread whose target text is no longer in the named code block, or whose named code block is gone
- WHEN the document is read
- THEN the thread has no passage, stays anchored on its block, and its stored target is unchanged

### Scenario S4 (boundary): The rank of the code block

| Given | Outcome |
| --- | --- |
| fenced code, indented code, `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}` between the markers | each counts in the rank, in the order the page shows them, in a list, a quote, a note, a dropdown, tabs, a grid, a card, a table or a footnote too |
| a diagram, math or a `{literalinclude}` between the markers | it does not count |
| the same text in a code block outside the markers | never taken |
| a rank past the last code block between the markers | not found |

### Scenario S5 (boundary): An orphaned thread

- GIVEN a thread with a code target whose markers are missing or broken
- WHEN the document is read
- THEN it is orphaned with its reason and no passage is searched

### Verification notes

- Method: test. `test/core/comments/codeTarget.test.ts` (every scenario) and `test/session/codeTargetComments.test.ts` (a moved passage as posted to the page).
- Criteria: The passage of each row, and no read changes the document.
""")

new(239, [
    ("S1", "The exact characters are highlighted"),
    ("S2", "Only the code block of the target"),
    ("S3", "A passage already highlighted"),
], """
### Scenario S1 (nominal): The exact characters are highlighted

- GIVEN a highlighted code block and a thread whose passage runs over several tokens and lines
- WHEN the page shows the threads
- THEN exactly the characters of the passage are highlighted, the block shows no badge, and its text reads as before
- AND a click on the highlight opens the thread popover
- AND removing the thread removes the highlight and leaves the text as it was

### Scenario S2 (boundary): Only the code block of the target

- GIVEN markers around a note that holds a paragraph and two code blocks with the same text
- WHEN a thread targets a passage of the second code block
- THEN only that passage of the second block is highlighted, no other text of the note

### Scenario S3 (boundary): A passage already highlighted

- GIVEN two threads on one code block, the passage of the second wholly inside the passage of the first
- WHEN the page shows the threads
- THEN the first is highlighted and the second shows a badge on the code block, with no "Target not found" line

### Verification notes

- Method: test. `test/page/modules/commentCodeTargets.test.ts`; visual scenarios on `test/visual/fixtures/45-review-threads.md`.
- Criteria: The text of the highlighted elements is the passage, and the text content of the code block is unchanged.
""")

new(240, [
    ("S1", "The page is told where the passage is"),
    ("S2", "A passage that is not found"),
    ("S3", "The code block is gone"),
], """
### Scenario S1 (nominal): The page is told where the passage is

| Thread with a code target | Posted to the page |
| --- | --- |
| the passage is found, at its stored start or elsewhere in its block | the block rank and the range of the passage in the block |
| the passage is not found | the block rank and `targetNotFound`, the thread anchored |

### Scenario S2 (nominal): A passage that is not found

- GIVEN markers around a note that holds a code block whose commented passage is gone
- WHEN the page shows the threads
- THEN the badge stands beside that code block, not on the note, and no Orphaned comments entry shows
- AND the popover shows "Target not found: the commented passage is no longer in this code block." above the messages

### Scenario S3 (boundary): The code block is gone

- GIVEN a thread with a code target whose markers surround no code block any more
- WHEN the page shows the threads
- THEN the whole block between the markers shows the badge, and its popover shows the same line

### Verification notes

- Method: test. `test/page/modules/commentCodeTargets.test.ts` (the badge and the popover) and `test/session/codeTargetComments.test.ts` (the posted threads); visual scenarios on `test/visual/fixtures/45-review-threads.md`.
- Criteria: One badge at the stated place, the stated line in the popover, and no orphan entry.
""")

# --- the changed requirements ---

edit(38, [
    ("selects text inside\n  mapped body blocks of a preview, the page SHALL show a Comment button",
     "selects text inside\n  mapped body blocks of a preview, or inside one code block, the page SHALL show a Comment button"),
    ("when a reader selects text inside mapped body blocks of a preview, the page SHALL show",
     "when a reader selects text inside mapped body blocks of a preview, or inside one code block, the page SHALL show"),
    ("| a selection ending inside a code block | no button is shown |",
     "| a selection with one end inside a code block and the other outside it | no button is shown |"),
    ("| a selection that offers no comment, such as one inside a code block |",
     "| a selection that offers no comment, such as one with one end in a code block |"),
    ("### Related requirements\n", """### Scenario S11 (boundary): A passage inside one code block

| Selection, both ends in one code block | Outcome |
| --- | --- |
| one character to 10 000 characters of the passage, whatever the length of the block | the button is shown and the shortcut opens the box |
| more than 10 000 characters of the passage | no button is shown |
| in a diagram figure, math, included content, a footnote, an open editor or a code block written as raw HTML | no passage is offered: as before this requirement |

### Related requirements
"""),
    ("`T43: no button for a collapsed selection, code, properties,",
     "`T43: no button for a collapsed selection, half in code, properties,"),
    ("- Untested: the shortcut with no selection",
     "- Method: test/page/modules/commentCompose.test.ts (`no code passage in a diagram, included content, footnotes, an editor or raw HTML code` and `a code passage longer than 10 000 offers nothing; a shorter one of a longer block does`: the passage inside one code block).\n- Untested: the shortcut with no selection"),
], [("S11", "A passage inside one code block")])

edit(49, [
    ("and SHALL send the lines of the blocks instead where it cannot read an end this\n  way.", "and SHALL send the lines of the blocks instead where it cannot read an end this\n  way, a selection inside one code block sending the lines of that block and the exact\n  passage."),
    ("and SHALL send the lines of the blocks instead where it cannot read an end this way.\n", "and SHALL send the lines of the blocks instead where it cannot read an end this way, a selection inside one code block sending the lines of that block and the exact passage.\n"),
    ("### Related requirements\n", """### Scenario S6 (nominal): A passage inside one code block

- GIVEN a selection with both ends in the content of one code block, across token spans and lines
- WHEN the comment is saved
- THEN the page sends the lines of the block and a target: the rank of the code block among those of its block of the page, the line and column of the first and last selected characters, in code points, and the selected text without the line breaks at its ends
- AND a triple click on the last line stays in the block

### Related requirements
"""),
    ("- Untested: the 200 000 characters row.",
     "- Method: test/page/modules/commentCompose.test.ts (`a selection over lines and token spans of a code block posts its exact passage and rank`, `a code passage is named by the lines of its block and by the rank of the block in its block of the page` and `a triple click on the last line of a code block, and a selection ending on its pre, stay in the block`).\n- Untested: the 200 000 characters row."),
], [("S6", "A passage inside one code block")])

edit(54, [
    ("1 to 10 000 characters.\"\n", "1 to 10 000 characters, and\n  any code target it carries is one a thread block can hold.\"\n"),
    ("and its body has 1 to 10 000 characters.\n\n### Scenario S1",
     "and its body has 1 to 10 000 characters, and any code target it carries is one a thread block can hold (SwRS-MDOKFSTUDIO-REVIEW-237).\n\n### Scenario S1"),
    ("| No place keeps the page as it was with the markers |",
     "| The passage of a code target is not at its positions in the named code block | \"The document changed meanwhile. Try again.\" |\n| No place keeps the page as it was with the markers |"),
    ("| A body of 10 001 characters | dropped without an answer and nothing is written |",
     "| A body of 10 001 characters | dropped without an answer and nothing is written |\n| A code target that a thread block cannot hold | dropped without an answer and nothing is written |"),
    ("### Related requirements\n", """### Scenario S12 (boundary): A code block rank counted over several blocks

- GIVEN a page that shows the code of several source blocks in one element, such as an HTML `<div>` that holds Markdown, and a create message whose target names the second code block of that element
- WHEN the markers go around the second source block only
- THEN the thread is written with the rank of that code block among those between its markers, and its passage is found at its positions

### Related requirements
"""),
    ("- Method: test/core/protocol/pageToHost.test.ts",
     "- Method: test/session/codeTargetComments.test.ts (a comment on a passage of a code block, its refusals and the rank counted over several blocks).\n- Method: test/core/protocol/pageToHost.test.ts"),
], [("S12", "A code block rank counted over several blocks")])

edit(225, [
    ("| A thread comment inside a list item, a quote or a paragraph | The thread is not valid |",
     "| A thread comment inside a list item, a quote or a paragraph | The thread is not valid |\n| A target element that cannot be read (SwRS-MDOKFSTUDIO-REVIEW-237) | The thread is not valid |"),
    ("- SwRS-MDOKFSTUDIO-REVIEW-227: the states of a thread that is read.",
     "- SwRS-MDOKFSTUDIO-REVIEW-227: the states of a thread that is read.\n- SwRS-MDOKFSTUDIO-REVIEW-237: the target element of a thread on a passage of a code block."),
])

edit(226, [
    ("| An end the page cannot read this way | The source lines of the selected blocks, as a block selection |",
     "| An end the page cannot read this way | The source lines of the selected blocks, as a block selection |\n| A passage inside one code block | The source lines of the block and its code target (SwRS-MDOKFSTUDIO-REVIEW-049) |"),
    ("### Related requirements\n", """### Scenario S8 (nominal): A passage of a code block

- GIVEN a passage inside a code block, at top level, in a list item or in a note, with LF or CRLF line endings
- WHEN the new thread is written
- THEN block markers surround the whole top-level block, every line of the code is unchanged, and the passage is named by the target element of the thread block

### Related requirements
"""),
], [("S8", "A passage of a code block")])

edit(227, [
    ("- GIVEN a thread whose markers surround only a code block, a diagram or a math block",
     "- GIVEN a thread with no code target whose markers surround only a code block, or a thread whose markers surround only a diagram or a math block"),
    ("- SwRS-MDOKFSTUDIO-REVIEW-028: the entry of the Orphaned comments box.",
     "- SwRS-MDOKFSTUDIO-REVIEW-028: the entry of the Orphaned comments box.\n- SwRS-MDOKFSTUDIO-REVIEW-239: the highlight of a passage of a code block.\n- SwRS-MDOKFSTUDIO-REVIEW-240: a passage that is not found."),
])

edit(228, [
    ("- AND one undo removes the whole comment",
     "- AND one undo removes the whole comment, the target element of a passage of a code block included"),
    ("| A file VS Code holds read-only |",
     "| A create whose passage of a code block is not at its positions | \"The document changed meanwhile. Try again.\" |\n| A file VS Code holds read-only |"),
    ("- Method: test/session/documentComments.requirements.test.ts, test/core",
     "- Method: test/session/codeTargetComments.test.ts (a comment on a passage of a code block).\n- Method: test/session/documentComments.requirements.test.ts, test/core"),
])

edit(21, [
    ("| the popover is open | the reader clicks the same highlight again |",
     "| a highlighted passage inside a code block (SwRS-MDOKFSTUDIO-REVIEW-239) | the reader clicks it | the popover opens |\n| the popover is open | the reader clicks the same highlight again |"),
    ("- GIVEN a comment body made of an HTML tag",
     "- AND a thread whose code target is not found shows that line above them (SwRS-MDOKFSTUDIO-REVIEW-240)\n- GIVEN a comment body made of an HTML tag"),
])

edit(233, [
    ("other byte of the file, and refuse a reply it cannot write without changing\n  the file.", "other byte of the file, and refuse a reply it cannot write without changing\n  the file, and its list SHALL show the code target of a thread that holds one."),
    ("refuse a reply it cannot write without changing the file.\n\n### Scenario S1", "refuse a reply it cannot write without changing the file, and its list SHALL show the code target of a thread that holds one.\n\n### Scenario S1"),
    ("title: The comment CLI replies in a thread in the format Studio reads and leaves\n  it open",
     "title: The comment CLI lists a thread with its code target and replies in the\n  format Studio reads, leaving it open"),
    ("## The comment CLI replies in a thread in the format Studio reads and leaves it open",
     "## The comment CLI lists a thread with its code target and replies in the format Studio reads, leaving it open"),
    ("### Verification notes\n", """### Scenario S4 (nominal): A thread with a code target

- GIVEN a thread whose block holds a target element
- WHEN `comment.py list FILE` runs, with or without `--json`
- THEN after the passage it shows the block rank, the start and end positions and the unescaped text of the target (first 200 characters), which is not listed as a message; a thread without a target shows none
- AND a reply leaves the target element byte for byte, and Studio reads the thread with its passage found
- AND `skills/review/SKILL.md` says what the element names and that the agent never writes or edits it

### Verification notes
"""),
], [("S4", "A thread with a code target")])

# --- the approved StRS (owner's agreement recorded in the specification, answer 8) ---
strs = ROOT / "strs" / "review-annotations" / "StRS-MDOKFSTUDIO-REVIEW-003.md"
text, crlf = read(strs)
text = sub(text, "- Selections in code, diagrams, math, the properties table and open editors offer no comment.",
           "- Selections in diagrams, math, the properties table and open editors offer no comment; a selection inside one code block comments on that exact passage, the code left unchanged.", "strs")
stamp = datetime.now().astimezone().replace(microsecond=0).isoformat()
start = text.index("approved_at: ")
end = text.index("\n", start)
text = text[:start] + f"approved_at: '{stamp}'" + text[end:]
stage(strs, text, crlf)

log = ROOT / "log.md"
text, crlf = read(log)
entry = """## 2026-12-10

### CR-588: a reviewer comments on an exact passage inside a code block (StRS-MDOKFSTUDIO-REVIEW-003, SwRS-MDOKFSTUDIO-REVIEW-237 to 240)

Reason: a comment could not be started inside a code block. The code is never altered: the markers stand around the whole block and a target element of the thread block names the passage.

- Approved requirement changed, with the owner's agreement recorded in the change's specification: StRS-MDOKFSTUDIO-REVIEW-003 (a selection inside one code block comments on that exact passage).
- Added (proposed): SwRS-MDOKFSTUDIO-REVIEW-237 (the target element), 238 (finding the passage again), 239 (the highlight), 240 (a passage that is not found).
- Changed (proposed): SwRS-MDOKFSTUDIO-REVIEW-021, 038, 049, 054, 225, 226, 227, 228 and 233.
- Sources: src/core/comments/codeTarget.ts, src/core/comments/shownCode.ts, src/core/comments/inFileFormat.ts, src/core/comments/inFileThreads.ts, src/core/comments/inFileSource.ts, src/page/modules/codeSelection.ts, src/page/modules/commentCompose.ts, src/page/modules/commentPlan.ts, src/page/modules/commentThreads.ts, src/session/features/comments.ts, src/session/features/documentComments.ts, skills/review/scripts/comment.py.
- Tests: test/core/comments/codeTarget.test.ts, test/session/codeTargetComments.test.ts, test/page/modules/commentCodeTargets.test.ts, test/page/modules/commentCompose.test.ts, test/core/render/writingSkill.test.ts, test/build/test_review_skill.py, test/core/comments/reviewSkillReply.test.ts.

"""
text = sub(text, "# Update Log\n\n", "# Update Log\n\n" + entry, "log")
stage(log, text, crlf)

for path, data in pending.items():
    path.write_bytes(data)
print(stamp, len(pending))
