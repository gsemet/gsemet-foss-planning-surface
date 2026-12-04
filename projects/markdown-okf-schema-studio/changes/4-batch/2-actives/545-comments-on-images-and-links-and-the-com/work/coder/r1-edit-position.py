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
    "function markerParts(node: CommentMarkerNode)", "export function markerParts(node: CommentMarkerNode)")])
edit("mystRawHtml.ts", [
    ('import { isThreadMarker } from "./commentMarkers";', 'import { isThreadMarker, markerParts } from "./commentMarkers";'),
    (''' * Gives a paragraph the parser added around the raw HTML of a list item (it has no position) the
 * lines of that HTML, so the page names them and not the line where the item starts.
 */''', ''' * Gives a paragraph the parser added around the `<img>` tags of a list item (it has no position) the
 * lines of those tags, so the page names them and not the line where the item starts. Other raw HTML
 * keeps the item's line: an end past it must be seen in the page.
 */'''),
    ('''  if (node.type === "paragraph" && node.position === undefined && children.every((child) => child.type === "html")) {''',
     '''  if (node.type === "paragraph" && node.position === undefined && imagesOnly(children)) {'''),
    ('''// @implements_req SwRS-MDOKFSTUDIO-REVIEW-226
/**
 * Gives a paragraph''', '''/** Whether the nodes are raw HTML of `<img>` tags and comments only, one tag at least. */
function imagesOnly(nodes: MystNode[]): boolean {
  const parts = nodes.map((node) => node.type === "html" ? markerParts(node) : undefined);
  return parts.every((part) => part !== undefined) && parts.some((part) => part!.some((one) => "image" in one));
}

// @implements_req SwRS-MDOKFSTUDIO-REVIEW-226
/**
 * Gives a paragraph'''),
])
print("ok")
