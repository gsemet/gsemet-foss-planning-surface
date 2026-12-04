# Round 5 source edit: each reading added since e315377 becomes a fallback.
import io
WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/"

def edit(name, pairs):
    path = WT + name
    with io.open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    crlf = "\r\n" in text
    text = text.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, old, text.count(old))
        text = text.replace(old, new)
    if crlf:
        text = text.replace("\n", "\r\n")
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

edit("mapping/rawCopyAlignment.ts", [
("""type NoteReading = "start" | "nested" | "text";
const NOTE_READINGS: readonly NoteReading[] = ["start", "nested", "text"];
""", """type NoteReading = "start" | "nested" | "text";
const NOTE_READINGS: readonly NoteReading[] = ["start", "nested", "text"];
const FIRST_NOTE_READING: readonly NoteReading[] = ["nested"];
"""),
("""function blockContent(line: string, next: string | undefined, notes: NoteReading): { from: number; to: number } | undefined {""",
 """function blockContent(line: string, next: string | undefined, notes: NoteReading, further: boolean): { from: number; to: number } | undefined {"""),
("""    // Indented further, it is a quote of a later paragraph unless the page shows the character.
    const quote = (next === ">" ? QUOTE_MARKER : DEEP_QUOTE_MARKER).exec(rest);""",
 """    // Further: indented more, it is a quote of a later paragraph unless the page shows the character.
    const quote = (further && next !== ">" ? DEEP_QUOTE_MARKER : QUOTE_MARKER).exec(rest);"""),
("""/**
 * The span of source of every rendered character of `rendered` (see {@link renderedCharacters}),
 * read from the lines `firstLine..lastLine` (1-based, inclusive) of `source`; `undefined` when the
 * lines do not render exactly that text.
 */""", """/**
 * The span of source of every rendered character of `rendered` (see {@link renderedCharacters}),
 * read from the lines `firstLine..lastLine` (1-based, inclusive) of `source`; `undefined` when the
 * lines do not render exactly that text. The further rules (see {@link alignReading}) are tried only
 * where the first ones give no result, so that what aligns without them never changes; `further` as
 * false leaves them out.
 */"""),
("""  rendered: readonly string[],
): SourceSpan[] | undefined {
  // A line's last backslash mostly breaks the line and shows nothing. Only where the text does not
  // align so is one that ends its text read as shown: what aligns without that never changes.
  const reading = { shown: false, passed: false };
  const spans = alignReading(source, table, firstLine, lastLine, rendered, reading);
  if (spans || !reading.passed) return spans;
  return alignReading(source, table, firstLine, lastLine, rendered, { shown: true, passed: false });
}

/**
 * One reading of {@link alignRendered}: `shown` takes the last backslash of a line that ends its
 * text as a rendered character; `passed` is set where a reading without it skipped one.
 */""", """  rendered: readonly string[],
  further = true,
): SourceSpan[] | undefined {
  for (const rules of further ? [false, true] : [false]) {
    // A line's last backslash mostly breaks the line and shows nothing. Only where the text does not
    // align so is one that ends its text read as shown: what aligns without that never changes.
    const reading = { shown: false, passed: false };
    const spans = alignReading(source, table, firstLine, lastLine, rendered, reading, rules)
      ?? (reading.passed ? alignReading(source, table, firstLine, lastLine, rendered, { shown: true, passed: false }, rules) : undefined);
    if (spans) return spans;
  }
  return undefined;
}

/**
 * One reading of {@link alignRendered}: `shown` takes the last backslash of a line that ends its
 * text as a rendered character; `passed` is set where a reading without it skipped one. The
 * `further` rules read footnote-like text on a continued line, quotes of a later paragraph,
 * delimiter-like rows shown as text, and every block that ends the text of a line.
 */"""),
("""  backslash: { readonly shown: boolean; passed: boolean },
): SourceSpan[] | undefined {""", """  backslash: { readonly shown: boolean; passed: boolean },
  further: boolean,
): SourceSpan[] | undefined {"""),
("""  // A row that opens with `- ` is a list item, never a delimiter row.
  const delimiter = (number: number): boolean => DELIMITER_ROW.test(rowAt(number)) && rowAt(number).includes("|") && !/^[ \\t]*-[ \\t]/u.test(rowAt(number));""",
 """  // Further, a row that opens with `- ` is a list item, never a delimiter row.
  const delimiter = (number: number): boolean => DELIMITER_ROW.test(rowAt(number)) && rowAt(number).includes("|")
    && !(further && /^[ \\t]*-[ \\t]/u.test(rowAt(number)));"""),
("""    const next = rowAt(number + 1);
    return [TEXT_BREAK, HTML_BREAK, MYST_BREAK, THEMATIC_BREAK, HEADING].some((block) => block.test(next))
      || quoteDepth(number + 1) > quoteDepth(number)
      // The next row of this table, or the header row of one.
      || (next.includes("|") && (pipes || (number + 2 <= table.starts.length && delimiter(number + 2))));
  };""", """    const next = rowAt(number + 1);
    return TEXT_BREAK.test(next) || quoteDepth(number + 1) > quoteDepth(number) || (pipes && next.includes("|"))
      // Further: any other block that ends a paragraph, and the header row of a table.
      || (further && ([HTML_BREAK, MYST_BREAK, THEMATIC_BREAK, HEADING].some((block) => block.test(next))
        || (next.includes("|") && number + 2 <= table.starts.length && delimiter(number + 2))));
  };"""),
("""    return (line.includes("[^") ? NOTE_READINGS : NOTE_READINGS.slice(0, 1)).some((notes) => {
      spans.length = taken;
      const content = blockContent(line, rendered[taken], notes);""", """    return (further && line.includes("[^") ? NOTE_READINGS : FIRST_NOTE_READING).some((notes) => {
      spans.length = taken;
      const content = blockContent(line, rendered[taken], notes, further);"""),
("""columns(rowAt(number - 1)) === columns(rowAt(number)))) && !shownRow(number)) continue;""",
 """columns(rowAt(number - 1)) === columns(rowAt(number)))) && !(further && shownRow(number))) continue;"""),
])

edit("comments/inFileLaterParagraphs.ts", [
("""/** `plain` is the token stream of the plain reader over the source of `scan`. */
export function laterParagraphs(scan: RawScan, plain: readonly PlainToken[]): LaterParagraphs {""",
 """/**
 * `plain` is the token stream of the plain reader over the source of `scan`; `tables` takes the table
 * rows of a footnote too.
 */
export function laterParagraphs(scan: RawScan, plain: readonly PlainToken[], tables: boolean): LaterParagraphs {"""),
("""      // A heading there is one too, and so is a table row.
      const footnote = (line.kind === "para" || line.kind === "atx" || line.kind === "table") && line.chain.some(({ node }) => node.kind === "footnote" && node.firstLine < index);""",
 """      // A heading there is one too, and so is a table row.
      const footnote = (line.kind === "para" || line.kind === "atx" || (tables && line.kind === "table"))
        && line.chain.some(({ node }) => node.kind === "footnote" && node.firstLine < index);"""),
])

edit("comments/inFilePlacement.ts", [
(""" * Where no such place keeps both pages, the range widens to the whole top-level block that holds
 * that boundary; code, math, diagrams, figures and raw tables always do. Every placement is checked
 * by reading and rendering the result before it is returned.
 */""", """ * Where no such place keeps both pages, the range widens to the whole top-level block that holds
 * that boundary; code, math, diagrams, figures and raw tables always do. Every placement is checked
 * by reading and rendering the result before it is returned.
 * The further readings and places, for later paragraphs and a few constructs, are tried only where
 * the first ones leave a marker on a line of its own: what they place inline never changes.
 */"""),
("""/** The source offset of the first character of the selection (`start`) or just after its last one. */
function edgeOffset(source: string, scan: RawScan, table: LineTable, edge: SelectionEdge, side: "start" | "end"): number | undefined {
  // The paragraph of a tight list item names its first line only, however many lines it runs over.
  const lastLines = [Math.max(edge.line, edge.endLine), paragraphEnd(scan, edge.line)];
  for (const text of [edge.text, edge.text.replace(BACK_LINKS, "")]) {
    const rendered = renderedCharacters(text);
    if (rendered.length === 0) return undefined;
    for (const lastLine of lastLines) {
      const spans = alignRendered(source, table, edge.line, lastLine, rendered);""", """/** The line that opens or closes display math. */
const DISPLAY_MATH = /^(?:[ \\t]*>)*[ \\t]*\\$\\$/u;
/** A list item whose first block is a heading. */
const HEADING_ITEM = /^[ \\t>]*(?:\\[\\^[^\\]\\s]+\\]:[ \\t]*)?(?:(?:[-*+]|\\d{1,9}[.)])[ \\t]+)+(?:\\[[ xX]\\][ \\t]+)?#{1,6}[ \\t]/u;

/**
 * The [first, last] lines (1-based) that may write the text of an edge, in the order they are tried.
 * `later`, the 0-based lines of the later paragraphs, adds those of the further readings.
 */
function textLines(scan: RawScan, edge: SelectionEdge, later: ReadonlySet<number> | undefined): Array<[number, number]> {
  const { line } = edge;
  // The paragraph of a tight list item names its first line only, however many lines it runs over.
  const found: Array<[number, number]> = [[line, Math.max(line, edge.endLine)], [line, paragraphEnd(scan, line)]];
  if (!later) return found;
  const text = (index: number): string => scan.source.slice(scan.lines[index]?.start, scan.lines[index]?.end);
  // A later paragraph that display math follows with no blank line: the page gives it the lines of both.
  if (later.has(line - 1)) {
    const math = scan.lines.slice(line, edge.endLine).findIndex((_, index) => DISPLAY_MATH.test(text(line + index)));
    if (math >= 0) found.push([line, line + math]);
  }
  // The text under a heading that opens a list item: the page gives it the line of the heading.
  if (HEADING_ITEM.test(text(line - 1))) found.push([line + 1, paragraphEnd(scan, line + 1)]);
  return found;
}

/** The source offset of the first character of the selection (`start`) or just after its last one. */
function edgeOffset(
  source: string,
  scan: RawScan,
  table: LineTable,
  edge: SelectionEdge,
  side: "start" | "end",
  later: ReadonlySet<number> | undefined,
): number | undefined {
  const lines = textLines(scan, edge, later);
  for (const text of [edge.text, edge.text.replace(BACK_LINKS, "")]) {
    const rendered = renderedCharacters(text);
    if (rendered.length === 0) return undefined;
    for (const [firstLine, lastLine] of lines) {
      const spans = alignRendered(source, table, firstLine, lastLine, rendered, later !== undefined);"""),
(""" * or, for a start at the beginning of a line's content, the end of the previous text line. An `<img>`
 * alone on its line also takes a start on that line, and an end on the line after it.
 */""", """ * or, for a start at the beginning of a line's content, the end of the previous text line. An `<img>`
 * alone on its line also takes a start on that line, and an end on the line after it. `later` gives
 * the further places of the later paragraphs, none when empty.
 */"""),
("""// @implements_req SwRS-MDOKFSTUDIO-REVIEW-226
/**
 * The edits that write the new thread on the selected passage of `source`. The planner refuses
 * when no placement keeps the rendered page, or when the lines of the selection hold no block.
 */
export async function planNewThread(
  source: string,
  selection: CommentSelection | SourceRange,
  thread: NewThread,
): Promise<PlacedThread> {
  let scan = scanSource(source);""", """// @implements_req SwRS-MDOKFSTUDIO-REVIEW-226
/**
 * The edits that write the new thread on the selected passage of `source`. The planner refuses
 * when no placement keeps the rendered page, or when the lines of the selection hold no block.
 */
export async function planNewThread(
  source: string,
  selection: CommentSelection | SourceRange,
  thread: NewThread,
): Promise<PlacedThread> {
  const first = await planReading(source, selection, thread, false);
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
  let scan = scanSource(source);"""),
("""    const indented = laterParagraphs(scan, plain().parse(source, {}));
    // The view of the later paragraphs gives their ends too, in a definition as in a footnote.
    startOffset = selection.kind === "offsets" ? selection.start : edgeOffset(source, indented.scan, table, selection.start, "start");
    endOffset = selection.kind === "offsets" ? selection.end : edgeOffset(source, indented.scan, table, selection.end, "end");
""", """    const indented = laterParagraphs(scan, plain().parse(source, {}), further);
    // Further, the view of the later paragraphs gives their ends too, in a definition as in a footnote.
    const [read, lines] = further ? [indented.scan, indented.lines] : [scan, undefined];
    startOffset = selection.kind === "offsets" ? selection.start : edgeOffset(source, read, table, selection.start, "start", lines);
    endOffset = selection.kind === "offsets" ? selection.end : edgeOffset(source, read, table, selection.end, "end", lines);
"""),
("""  if (!startBlock || !endBlock || endBlock.line < startBlock.line) return { refused: CANNOT_PLACE_COMMENT, exact };""",
 """  const refused = { placed: { refused: CANNOT_PLACE_COMMENT, exact }, inline: false };
  if (!startBlock || !endBlock || endBlock.line < startBlock.line) return refused;
  const places = further ? later : new Set<number>();"""),
("""    inline: offset === undefined || wholeBlock(block.type) ? [] : inlinePlaces(source, scan, later, offset, side),""",
 """    inline: offset === undefined || wholeBlock(block.type) ? [] : inlinePlaces(source, scan, places, offset, side),"""),
("""  for (const attempt of attempts(boundary(startBlock, startOffset, "start"), boundary(endBlock, endOffset, "end"))) {
    const edits""", """  for (const attempt of attempts(boundary(startBlock, startOffset, "start"), boundary(endBlock, endOffset, "end"))) {
    const inline = attempt.start.kind === "inline" && attempt.end.kind === "inline";
    if (further && !inline) continue;
    const edits"""),
("""    const read = await readThreadSource(after);
    const made = read.threads.find((found) => found.id === thread.id);
    if (!made || made.reason || read.threads.length !== threads.length + 1) continue;""", """    const read = await readThreadSource(after);
    const made = read.threads.find((found) => found.id === thread.id);
    if (!made || made.reason || read.threads.length !== threads.length + 1) continue;"""),
("""    if (!dropped && comparable(html) === before) return { edits, exact };
  }
  return { refused: CANNOT_PLACE_COMMENT, exact };
}""", """    if (!dropped && comparable(html) === before) return { placed: { edits, exact }, inline };
  }
  return refused;
}"""),
])
