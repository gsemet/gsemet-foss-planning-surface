import io
root = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/render/"

def edit(name, pairs):
    path = root + name
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in pairs:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)

edit("commentMarkers.ts", [(
    '''/** Whether a node is the hidden element of a thread marker. */
function isThreadMarker(''', '''/** Whether a node is the hidden element of a thread marker. */
export function isThreadMarker(''')])

edit("mystRawHtml.ts", [(
    '''/** Block elements at the top of a block parent get their source lines; inline runs get a paragraph. */''',
    '''// @implements_req SwRS-MDOKFSTUDIO-REVIEW-226
/**
 * The thread marker `kids[index]` as a part of the inline run before it, else undefined. A marker
 * between two parts of one run stays in it: the page without the marker has one paragraph there.
 */
function markerInRun(kids: MystNode[], index: number): MystNode | undefined {
  const marker = kids[index]!;
  if (!isThreadMarker(marker)) return undefined;
  const next = kids.slice(index + 1).find((kid) => !isThreadMarker(kid));
  return next && isRawPhrasing(next) ? { ...marker, data: { ...marker.data, hName: "span" } } : undefined;
}

/** Block elements at the top of a block parent get their source lines; inline runs get a paragraph. */'''), (
    '''  for (const kid of kids) {
    if (isRawPhrasing(kid)) {
      run.push(kid);
      continue;
    }
    flush();''', '''  for (const [index, kid] of kids.entries()) {
    const part = isRawPhrasing(kid) ? kid : run.length > 0 ? markerInRun(kids, index) : undefined;
    if (part) {
      run.push(part);
      continue;
    }
    flush();''')])
print("ok")
