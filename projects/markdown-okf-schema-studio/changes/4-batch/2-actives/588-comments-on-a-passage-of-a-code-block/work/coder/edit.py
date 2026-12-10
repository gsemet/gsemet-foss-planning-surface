import io

def edit(path, old, new):
    text = io.open(path, encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in text else "\n"
    old, new = old.replace("\n", eol), new.replace("\n", eol)
    assert text.count(old) == 1, (path, old, text.count(old))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))

edit("src/core/comments/codeTarget.ts", '''export interface CodePosition {''', '''/** The elements of the page whose code is not a code block of the document, by class and by attribute. */
export const NOT_DOCUMENT_CODE_CLASSES = [
  "myst-diagram-figure", "myst-mermaid-figure", "myst-plantuml-figure", "myst-vega-figure",
  "myst-diagram-file-error", "math", "math-display", "okf-comment", "okf-chip",
] as const;
export const NOT_DOCUMENT_CODE_ATTRIBUTES = [
  "data-okf-properties", "data-okf-comment-popover", "data-sphinx-preview-included", "data-footnotes",
  "data-sphinx-preview-block-editor", "data-sphinx-preview-editing", "data-okf-sbs-card",
] as const;

export interface CodePosition {''')

edit("src/page/modules/codeSelection.ts", '''import { codeTargetAt, type CodeTarget } from "../../core/comments/codeTarget";
''', '''import {
  codeTargetAt, NOT_DOCUMENT_CODE_ATTRIBUTES, NOT_DOCUMENT_CODE_CLASSES, type CodeTarget,
} from "../../core/comments/codeTarget";
''')
edit("src/page/modules/codeSelection.ts", '''const NOT_DOCUMENT_CODE = ".myst-diagram-figure, .myst-mermaid-figure, .myst-plantuml-figure, .myst-vega-figure, "
  + ".myst-diagram-file-error, .math, .math-display, .okf-comment, .okf-chip, [data-okf-properties], "
  + "[data-okf-comment-popover], [data-sphinx-preview-included], [data-footnotes], "
  + "[data-sphinx-preview-block-editor], [data-sphinx-preview-editing], [data-okf-sbs-card]";
''', '''const NOT_DOCUMENT_CODE = [
  ...NOT_DOCUMENT_CODE_CLASSES.map((name) => `.${name}`), ...NOT_DOCUMENT_CODE_ATTRIBUTES.map((name) => `[${name}]`),
].join(", ");
''')

edit("src/core/comments/shownCode.ts", ''' * counts the same blocks of the parsed tree, so a block rank means the same code block on both sides.
 */

''', ''' * counts the same blocks of the parsed tree, so a block rank means the same code block on both sides.
 */

import { type DefaultTreeAdapterMap, parseFragment } from "parse5";

''')
edit("src/core/comments/shownCode.ts", '''import { lfText } from "./codeTarget";
''', '''import { lfText, NOT_DOCUMENT_CODE_ATTRIBUTES, NOT_DOCUMENT_CODE_CLASSES } from "./codeTarget";
''')
text = io.open("src/core/comments/shownCode.ts", encoding="utf-8", newline="").read()
eol = "\r\n" if "\r\n" in text else "\n"
addition = '''
// @implements_req SwRS-MDOKFSTUDIO-REVIEW-054
/**
 * How many code blocks the page counts before the start marker of `threadId`, in the element of its
 * content that holds the marker; `html` is the render of the text with the markers. A comment is
 * selected before its markers exist, so the page counts its rank in that whole element, which holds
 * code the markers do not go around when it is made of several source blocks (raw HTML holding
 * Markdown, a `+++` section).
 */
export function codesBeforeMarker(html: string, threadId: string): number {
  let count = 0;
  const reachesMarker = (node: DefaultTreeAdapterMap["node"], inPre: boolean, counted: boolean): boolean => {
    if (!("attrs" in node)) return false;
    const attributes = new Map(node.attrs.map((attribute) => [attribute.name, attribute.value]));
    if (attributes.get("data-okf-comment-start") === threadId) return true;
    const classes = (attributes.get("class") ?? "").split(/\\s+/u);
    const ofDocument = counted && !NOT_DOCUMENT_CODE_CLASSES.some((name) => classes.includes(name))
      && !NOT_DOCUMENT_CODE_ATTRIBUTES.some((name) => attributes.has(name));
    if (ofDocument && inPre && node.tagName === "code") count += 1;
    return node.childNodes.some((child) => reachesMarker(child, node.tagName === "pre", ofDocument));
  };
  for (const element of parseFragment(html).childNodes) {
    count = 0;
    if (reachesMarker(element, false, true)) return count;
  }
  return 0;
}
'''
io.open("src/core/comments/shownCode.ts", "w", encoding="utf-8", newline="").write(text + addition.replace("\n", eol))

path = "src/session/features/documentComments.ts"
text = io.open(path, encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = text.index("// @implements_req SwRS-MDOKFSTUDIO-REVIEW-054\n/**\n * The rank")
b = text.index("/** The document of a preview a thread action may change")
new = '''// @implements_req SwRS-MDOKFSTUDIO-REVIEW-054
/**
 * The rank, among the code blocks between the markers of a thread just planned, of the block the
 * page's target names, when its passage stands there at its positions; else none. The page counts
 * the rank in one of its elements: the code that element holds ahead of the start marker comes off.
 * No other block is looked at, so a passage never moves to another block with the same text.
 */
export async function placedTargetBlock(source: string, edits: readonly TextEdit[], threadId: string): Promise<number | undefined> {
  const written = applyTextEdits(source, edits);
  const { threads } = await readThreadSource(written);
  const thread = threads.find((candidate) => candidate.id === threadId);
  if (!thread?.target) return undefined;
  const block = thread.target.block - codesBeforeMarker((await renderMyst(written)).html, threadId);
  const code = thread.codes?.[block - 1];
  return code !== undefined && findCodeTarget(code, thread.target)?.exact ? block : undefined;
}

'''
text = text[:a] + new + text[b:]
text = text.replace('''import { readThreadSource } from "../../core/comments/inFileSource";
''', '''import { readThreadSource } from "../../core/comments/inFileSource";
import { codesBeforeMarker } from "../../core/comments/shownCode";
''').replace('''import { STALE_REQUEST } from "../../core/protocol/staleRequest";
''', '''import { STALE_REQUEST } from "../../core/protocol/staleRequest";
import { renderMyst } from "../../core/render/mystRenderer";
''')
orig = io.open(path, encoding="utf-8", newline="").read()
if "\r\n" in orig:
    text = text.replace("\n", "\r\n")
io.open(path, "w", encoding="utf-8", newline="").write(text)

# Item 2: the outside blocks must hold the targeted text.
edit("test/core/comments/codeTarget.test.ts", '''test("only the code blocks between the markers of the thread count", async () => {
  const source = `\\`\\`\\`\\nk1\\n\\`\\`\\`\\n\\n${around("```\\nk2\\n```", threadBlock(target("k2")))}\\n\\`\\`\\`\\nk1\\n\\`\\`\\`\\n`;
  assert.deepEqual((await only(source)).found, { from: 0, to: 2, exact: true });
});''', '''test("only the code blocks between the markers of the thread count", async () => {
  // The blocks before and after the markers both hold `k1`; the one between them holds `k2`.
  const outside = "```\\nk1\\n```\\n";
  const between = (aim: CodeTarget): string => `${outside}\\n${around("```\\nk2\\n```", threadBlock(aim))}\\n${outside}`;
  assert.deepEqual((await only(between(target("k2")))).found, { from: 0, to: 2, exact: true });
  assert.equal((await only(between(target("k1")))).found, undefined, "the same text outside the markers");
});''')

# Item 1: the tests.
edit("test/session/codeTargetComments.test.ts", '''// @tests_req SwRS-MDOKFSTUDIO-REVIEW-054#S12
test("a rank counted over the code of several blocks in one element of the page is brought to its block", async () => {
  const source = "<div>\\n\\n```py\\nother\\n```\\n\\n```py\\nfirst = 1\\nanswer = 42\\n```\\n\\n</div>\\n";
  const s = setup();
  const document = s.openDocument(source);
  const preview = s.preview();
  // The page counts the two fences of the `<div>`; the markers go around the second one only.
  await s.send("previewCommentCreate",
    createOnCode(document, { selection: { kind: "block", line: 7, endLine: 10 }, target: { ...AIM, block: 2 } }), preview);

  assert.deepEqual(results(s), [[true, undefined]]);
  const [thread] = await threadsIn(document);
  assert.deepEqual([thread!.target!.block, thread!.found], [1, { from: 10, to: 16, exact: true }]);
  s.controller.clear(preview);
});''', '''const fence = (code: string): string => `\\`\\`\\`py\\n${code}\\n\\`\\`\\``;
const note = (...codes: string[]): string => `:::{note}\\n${codes.map(fence).join("\\n\\n")}\\n:::`;
/** The 1-based lines of the last fence of `source` that holds `code`. */
const fenceLines = (source: string, code: string) => {
  const line = source.slice(0, source.lastIndexOf(fence(code))).split("\\n").length;
  return { kind: "block", line, endLine: line + fence(code).split("\\n").length - 1 };
};

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-054#S12
test("a rank counted over the code of several blocks in one element of the page is brought to its block", async () => {
  const cases: Array<[source: string, aimed: string, sent: number, written: number]> = [
    // Raw HTML holding Markdown: the markers go around the second fence only.
    [`<div>\\n\\n${fence("other")}\\n\\n${fence(CODE)}\\n\\n</div>\\n`, CODE, 2, 1],
    // The same text in a later block between the markers is not taken for the one aimed at.
    [`<div>\\n\\n${fence("other")}\\n\\n${note(CODE, `${CODE}\\n# copy`)}\\n\\n</div>\\n`, CODE, 2, 1],
    // A collapsible section, and a `+++` section.
    [`<details>\\n<summary>s</summary>\\n\\n${fence("other")}\\n\\n${fence(CODE)}\\n\\n</details>\\n`, CODE, 2, 1],
    [`Text.\\n\\n+++\\n\\n${fence("other")}\\n\\n${fence(CODE)}\\n`, CODE, 2, 1],
  ];
  for (const [source, aimed, sent, written] of cases) {
    const s = setup();
    const document = s.openDocument(source);
    const preview = s.preview();
    await s.send("previewCommentCreate",
      createOnCode(document, { selection: fenceLines(source, aimed), target: { ...AIM, block: sent } }), preview);

    assert.deepEqual(results(s), [[true, undefined]], source);
    const [thread] = await threadsIn(document);
    assert.deepEqual([thread!.target!.block, thread!.found], [written, { from: 10, to: 16, exact: true }], source);
    s.controller.clear(preview);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-054#S12
test("a passage that left its code block is never written onto another block with the same text", async () => {
  const cases: Array<[source: string, selected: string, sent: number]> = [
    // The block named no longer holds it; the one before it does.
    [`${note(CODE, "other")}\\n`, "other", 2],
    // The block named is gone.
    [`${note(CODE)}\\n`, CODE, 2],
    // In an element of several source blocks, past what that element holds ahead of the markers.
    [`<div>\\n\\n${fence(CODE)}\\n\\n${fence("other")}\\n\\n</div>\\n`, "other", 2],
    [`<div>\\n\\n${fence("other")}\\n\\n${note(CODE)}\\n\\n</div>\\n`, CODE, 3],
  ];
  for (const [source, selected, sent] of cases) {
    const s = setup();
    const document = s.openDocument(source);
    const preview = s.preview();
    await s.send("previewCommentCreate",
      createOnCode(document, { selection: fenceLines(source, selected), target: { ...AIM, block: sent } }), preview);

    assert.deepEqual(results(s), [[false, CHANGED]], source);
    assert.equal(document.getText(), source);
    s.controller.clear(preview);
  }
});''')

swrs = "requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-054.md"
edit(swrs, '''- GIVEN a page that shows the code of several source blocks in one element, such as an HTML `<div>` that holds Markdown, and a create message whose target names the second code block of that element
- WHEN the markers go around the second source block only
- THEN the thread is written with the rank of that code block among those between its markers, and its passage is found at its positions
''', '''- GIVEN a page that shows the code of several source blocks in one element (raw HTML holding Markdown, a `+++` section) and a create message whose target counts its rank in that element
- WHEN the host places the markers
- THEN the rank written is the sent rank less the number of code blocks that element holds before the start marker
- AND the create is refused with "The document changed meanwhile. Try again." when the code block of that rank between the markers is missing or does not hold the passage at its positions, even when another code block holds the same text at the same positions
''')
