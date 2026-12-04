import io, sys
path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/comments/inFilePlacement.ts"
text = io.open(path, encoding="utf-8", newline="").read()

def sub(old, new):
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)

sub('import { readThreadSource, shownUrls, topLevelBlocks, type TopBlock } from "./inFileSource";\n',
    'import { laterParagraphs } from "./inFileLaterParagraphs";\nimport { readThreadSource, shownUrls, topLevelBlocks, type TopBlock } from "./inFileSource";\n')

sub('''/** The fence, code block or alert whose opening lines''', '''/** What starts a code span, inline math or a role: the other constructs are images and addresses. */
const CODE_OR_MATH = /^[`${]/u;

/** Whether this end of the selection is on an image, an autolink or a bare URL. */
function atImageOrAddress(scan: RawScan, offset: number, side: "start" | "end", page: PageReferences): boolean {
  const region = regionAt(scan, offset);
  return region !== undefined && inlineConstructs(region.text, page).some(([start, end]) => {
    const from = region.map[start]!;
    const to = region.map[end]!;
    const touches = side === "start" ? from <= offset && offset < to : from < offset && offset <= to;
    return touches && !CODE_OR_MATH.test(region.text.slice(start));
  });
}

/** The fence, code block or alert whose opening lines''')

sub('''let plainReader: MarkdownIt | undefined;
''', '''let plainReader: MarkdownIt | undefined;
const plain = (): MarkdownIt => plainReader ??= new MarkdownIt({ html: true });
''')

sub('''/**
 * The page of a plain CommonMark reader with GitHub tables, without the thread markers and blocks.
 * `escaped` also removes the shown markers of that thread ID: those written inside a backtick-fenced
 * directive, which such a reader shows as a code block (a known limit).
 */
function plainPage(source: string, escaped?: string): string {
  plainReader ??= new MarkdownIt({ html: true });
  let html = plainReader.render(source).replace(MARKERS, "");''', '''/**
 * The page of a plain CommonMark reader with GitHub tables, without the thread markers and blocks.
 * `escaped` also removes the shown markers of that thread ID: those written inside a backtick-fenced
 * directive or a later indented paragraph of a footnote or definition list, which such a reader shows
 * as code blocks (a known limit).
 */
function plainPage(source: string, escaped?: string): string {
  let html = plain().render(source).replace(MARKERS, "");''')

sub('''  const scan = scanSource(source);
  const table = buildLineTable(source);
  const blocks''', '''  let scan = scanSource(source);
  const table = buildLineTable(source);
  let later: ReadonlySet<number> = new Set();
  const blocks''')

sub('''    const page = { urls: addressed ? await shownUrls(source) : new Set<string>(), defines: definedReferences(source) };
''', '''    const indented = laterParagraphs(scan, plain().parse(source, {}));
    const page = {
      urls: addressed || indented.lines.size > 0 ? await shownUrls(source) : new Set<string>(),
      defines: definedReferences(source),
    };
    // An image or an address of a later indented paragraph widens as any other end there did (a
    // known limit): only words, code spans, roles and math take their markers inside it.
    const limited = ([[startOffset, "start"], [endOffset, "end"]] as const).some(([offset, side]) => offset !== undefined
      && indented.lines.has(lineOf(scan, side === "end" ? offset - 1 : offset))
      && atImageOrAddress(indented.scan, offset, side, page));
    if (!limited) ({ scan, lines: later } = indented);
''')

sub('''    const fenced = [attempt.start, attempt.end].some((place) => place.kind === "inline" && inBacktickDirective(scan, place.offset));
    plainBefore ??= plainPage(source);
    if (plainPage(after, fenced ? thread.id : undefined) !== plainBefore) continue;''', '''    const shownAsCode = [attempt.start, attempt.end].some((place) => place.kind === "inline"
      && (inBacktickDirective(scan, place.offset) || later.has(lineOf(scan, place.offset))));
    plainBefore ??= plainPage(source);
    if (plainPage(after, shownAsCode ? thread.id : undefined) !== plainBefore) continue;''')

io.open(path, "w", encoding="utf-8", newline="").write(text)
print("ok")
