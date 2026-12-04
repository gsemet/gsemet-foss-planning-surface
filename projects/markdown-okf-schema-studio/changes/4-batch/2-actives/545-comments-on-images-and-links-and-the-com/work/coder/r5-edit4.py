# The further reading is judged by what it highlights, not by the source around the edges.
import io

path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/comments/inFilePlacement.ts"
text = io.open(path, "r", encoding="utf-8", newline="").read()
crlf = "\r\n" in text
text = text.replace("\r\n", "\n")
start = text.index("  const refused = { placed: { refused: CANNOT_PLACE_COMMENT, exact }, widened: [] };")
end = text.index("  const places = further ? later : new Set<number>();")
text = text[:start] + """  const refused = { placed: { refused: CANNOT_PLACE_COMMENT, exact }, wide: true };
  if (!startBlock || !endBlock || endBlock.line < startBlock.line) return refused;
""" + text[end:]
pairs = [
    ("""    const blockEnds = (["start", "end"] as const).filter((side) => attempt[side].kind === "block");
    if (further && blockEnds.length > 0) continue;
""", """    const wide = attempt.start.kind === "block" || attempt.end.kind === "block";
    if (further && wide) continue;
"""),
    ("""    const dropped = shown.some((side) => attempt[side].kind === "inline" && !html.includes(`data-okf-comment-${side}="${thread.id}"`));""",
     """    const dropped = (further ? (["start", "end"] as const) : shown)
      .some((side) => attempt[side].kind === "inline" && !html.includes(`data-okf-comment-${side}="${thread.id}"`));"""),
    ("""    if (!dropped && comparable(html) === before) return { placed: { edits, exact }, widened: blockEnds };""",
     """    if (!dropped && comparable(html) === before) return { placed: { edits, exact }, wide, shows: highlighted(html, thread.id) };"""),
    (""" * The further readings and places, for later paragraphs and a few constructs, are tried only where
 * the first ones refuse, or take a block that holds more than the selection: what they place inline,
 * or exactly, never changes.
""", """ * The further readings and places, for later paragraphs and a few constructs, are tried only where
 * the first ones refuse or take a block, and count only where they highlight other text.
"""),
]
for old, new in pairs:
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)
if crlf:
    text = text.replace("\n", "\r\n")
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("lines", text.count("\n"))
