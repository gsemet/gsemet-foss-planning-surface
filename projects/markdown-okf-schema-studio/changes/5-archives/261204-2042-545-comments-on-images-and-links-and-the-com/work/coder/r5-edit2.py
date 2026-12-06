# The further reading also leaves alone a first result whose block markers were already exact.
import io
path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/comments/inFilePlacement.ts"
text = io.open(path, "r", encoding="utf-8", newline="").read()
crlf = "\r\n" in text
text = text.replace("\r\n", "\n")
pairs = [
(""" * The further readings and places, for later paragraphs and a few constructs, are tried only where
 * the first ones leave a marker on a line of its own: what they place inline never changes.
 */""", """ * The further readings and places, for later paragraphs and a few constructs, are tried only where
 * the first ones refuse, or take a block that holds more than the selection: what they place inline,
 * or exactly, never changes.
 */"""),
("""  const first = await planReading(source, selection, thread, false);
  if (first.inline || selection.kind === "block") return first.placed;
  // The further reading counts only where it takes both markers inline.
  const further = await planReading(source, selection, thread, true);
  return further.inline ? further.placed : first.placed;
}

/**
 * The placement of one reading, and whether it takes both markers inline. The `further` one reads
 * more of the later paragraphs and tries inline places only.
 */
async function planReading(
  source: string,
  selection: CommentSelection | SourceRange,
  thread: NewThread,
  further: boolean,
): Promise<{ placed: PlacedThread; inline: boolean }> {
  let scan""", """  const first = await planReading(source, selection, thread);
  if (selection.kind === "block" || (first.widened.length === 0 && !("refused" in first.placed))) return first.placed;
  const further = await planReading(source, selection, thread, first.widened);
  return "refused" in further.placed ? first.placed : further.placed;
}

type Side = "start" | "end";

/** What can follow the selected text in a block without being text: closing syntax. */
const CLOSING_SYNTAX = /^[\s*_`~:]*$/u;

/**
 * The placement of one reading, and the ends where it took a block marker. With `widened`, those of
 * the first reading, it is the further one: it reads more of the later paragraphs, tries inline
 * places only, and refuses where the first blocks held nothing but the selection.
 */
async function planReading(
  source: string,
  selection: CommentSelection | SourceRange,
  thread: NewThread,
  widened?: readonly Side[],
): Promise<{ placed: PlacedThread; widened: readonly Side[] }> {
  const further = widened !== undefined;
  let scan"""),
("""  const shown: Array<"start" | "end"> = [];""", """  const shown: Side[] = [];"""),
("""  const refused = { placed: { refused: CANNOT_PLACE_COMMENT, exact }, inline: false };
  if (!startBlock || !endBlock || endBlock.line < startBlock.line) return refused;
  const places = further ? later : new Set<number>();""", """  const refused = { placed: { refused: CANNOT_PLACE_COMMENT, exact }, widened: [] };
  if (!startBlock || !endBlock || endBlock.line < startBlock.line) return refused;
  // Whether the block of the first reading held no text before the start, or after the end.
  const bare = (side: Side): boolean => side === "start"
    ? source.slice(lines.start(startBlock.line), startOffset).split(/\r\n|\r|\n/u).every((text) => LINE_LEAD.test(text))
    : CLOSING_SYNTAX.test(source.slice(endOffset, lines.end(endBlock.endLine)));
  if (widened && (startOffset === undefined || endOffset === undefined || (widened.length > 0 && widened.every(bare)))) return refused;
  const places = further ? later : new Set<number>();"""),
("""    const inline = attempt.start.kind === "inline" && attempt.end.kind === "inline";
    if (further && !inline) continue;
""", """    const blockEnds = (["start", "end"] as const).filter((side) => attempt[side].kind === "block");
    if (further && blockEnds.length > 0) continue;
"""),
("""    if (!dropped && comparable(html) === before) return { placed: { edits, exact }, inline };""",
 """    if (!dropped && comparable(html) === before) return { placed: { edits, exact }, widened: blockEnds };"""),
]
for old, new in pairs:
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)
if crlf:
    text = text.replace("\n", "\r\n")
io.open(path, "w", encoding="utf-8", newline="").write(text)
