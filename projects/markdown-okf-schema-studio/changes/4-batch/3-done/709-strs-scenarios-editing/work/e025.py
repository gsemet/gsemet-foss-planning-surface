import pathlib
p = pathlib.Path(__file__).parent / "coder" / "r1.md"
t = p.read_text(encoding="utf-8")
block = """## Raw copy: done (12 scenarios)

| Scenario | How | Test | Break -> failing assertion |
|---|---|---|---|
| 055 S2 | written | page/runtimeRawCopy "a selection only in interface chrome, outside the content or in an old-side card stays the browser's copy" | src/page/features/rawCopy.ts, three breaks: old-side guard removed -> "an edge in the old side true !== false"; chrome probe dropped -> "only the label of a button"; intersectsNode guard removed -> "the selection does not reach the content" |
| 056 S2 | marked | core/mapping/rawCopy "a rendered text the source does not hold copies the whole element..." | |
| 057 S2 | written | core/mapping/rawCopy "a diagram whose mapping holds only its first line ends at the closing fence of the source" (no shipped renderer maps one line only, so the end line is removed from the HTML) | core/mapping/rawCopy.ts fenceEndLine returns `line` -> actual 'Lead.\\n\\n```{mermaid}' |
| 058 S2 | marked | core/mapping/rawCopy "a range that ends at the start of the next block ends at the end of the text before it" | |
| 059 S2 | marked | page/runtimeRawCopy, the 055 S2 test (old side) | proven by the old-side break above |
| 060 S2 | written | page/runtimeRawCopy "a copy event without clipboard data is left to the browser" | preventDefault without clipboardData -> "true !== false" |
| 064 S1, 065 S1, 067 S2, 068 S1, 068 S2, 069 S3 | marked | core/mapping/rawCopyBalanceBlocks (crossed code block, table, heading, definition, HTML, footnote) and rawCopy (reversed cut); each asserts the scenario's copy text | |

Notes updated: 055, 059, 060 (the page tests named). No raw copy marker repair in the section 3 table.

"""
marker = "## Requirement notes corrected (section 4)"
assert marker in t
t = t.replace(marker, block + marker, 1)
t = t.replace("Result: in progress (blocks written; raw copy next)", "Result: in progress (blocks and raw copy written; palette and pickers next)")
t = t.replace("- [ ] section 2, raw copy\n", "- [ ] section 2, raw copy (scenarios done; `just check` at the end)\n")
p.write_text(t, encoding="utf-8", newline="")
