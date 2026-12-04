import sys

path = sys.argv[1]
raw = open(path, "rb").read().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")


def swap(old, new):
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)


swap('''const THEMATIC_BREAK = ''', '''/** A line that cannot go on with the text above it: blank, a list item, a fence, a comment, an underline. */
const TEXT_BREAK = /^[ \t]*(?:$|(?:[-*+]|\d{1,9}[.)])(?:[ \t]|$)|`{3}|~{3}|:(?:::|[ \t])|<!--|(?:=+|-+)[ \t]*$)/u;
const THEMATIC_BREAK = ''')

swap(''' * lines do not render exactly that text.
 */
export function alignRendered(
  source: string,
  table: LineTable,
  firstLine: number,
  lastLine: number,
  rendered: readonly string[],
): SourceSpan[] | undefined {
  if (''', ''' * lines do not render exactly that text.
 */
export function alignRendered(
  source: string,
  table: LineTable,
  firstLine: number,
  lastLine: number,
  rendered: readonly string[],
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
 */
function alignReading(
  source: string,
  table: LineTable,
  firstLine: number,
  lastLine: number,
  rendered: readonly string[],
  backslash: { readonly shown: boolean; passed: boolean },
): SourceSpan[] | undefined {
  if (''')

swap('''          // A line's last backslash is shown where it breaks no line (the end of a `list-table`
          // row); one that does break it shows nothing, so a next line that opens with its own
          // backslash keeps the rendered one for itself.
          if (want === "\\\\" && !(current < lastLine && lineAt(current + 1).trimStart().startsWith("\\\\"))) take(offset + index, 1);
          index += 1;
''', '''          // Shown, not a line break, where its line ends its text (the end of a `list-table` row).
          if (want === "\\\\" && (pipes || endsText(current))) {
            if (backslash.shown) take(offset + index, 1);
            else backslash.passed = true;
          }
          index += 1;
''')

swap('''  const delimiter = (number: number): boolean => DELIMITER_ROW.test(rowAt(number)) && rowAt(number).includes("|");
''', '''  const delimiter = (number: number): boolean => DELIMITER_ROW.test(rowAt(number)) && rowAt(number).includes("|");
  // Whether no text of the next line goes on from this one: a heading, or what follows breaks it.
  const endsText = (number: number): boolean =>
    number === table.starts.length || HEADING.test(rowAt(number)) || TEXT_BREAK.test(rowAt(number + 1));
''')

if crlf:
    text = text.replace("\n", "\r\n")
open(path, "wb").write(text.encode("utf-8"))
