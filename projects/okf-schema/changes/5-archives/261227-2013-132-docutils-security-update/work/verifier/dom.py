"""C5: compare every page of the two sites as a document: text, images, links, ids, structure."""

from __future__ import annotations

import json
import posixpath
import re
import subprocess
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path(__file__).resolve().parents[1] / "scratch" / "site"
VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "source", "track", "wbr", "path", "circle", "rect", "polygon", "line",
}  # fmt: skip
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


class Node:
    def __init__(self, tag: str, attrs: dict[str, str], parent: "Node | None") -> None:
        self.tag, self.attrs, self.parent = tag, attrs, parent
        self.children: list[Node | str] = []

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self) -> str:
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)


class Builder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("#root", {}, None)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs}, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, {k: v or "" for k, v in attrs}, self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node is not None and node.tag != tag:
            node = node.parent
        if node is not None and node.parent is not None:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def parse(path: Path) -> Node:
    builder = Builder()
    builder.feed(path.read_text(encoding="utf-8"))
    return builder.root


def nodes(root: Node, tag: str) -> list[Node]:
    return [n for n in root.walk() if n.tag == tag]


def visible_text(root: Node) -> str:
    out: list[str] = []

    def visit(node: Node) -> None:
        if node.tag in {"script", "style"}:
            return
        for child in node.children:
            if isinstance(child, str):
                out.append(child)
            else:
                visit(child)

    visit(root)
    return re.sub(r"\s+", " ", "".join(out)).strip()


def shape(root: Node) -> list[str]:
    """One line per element, by depth, without id and href."""
    lines: list[str] = []

    def visit(node: Node, depth: int) -> None:
        attrs = {k: v for k, v in node.attrs.items() if k not in {"id", "href"}}
        lines.append(f"{depth} {node.tag} {json.dumps(attrs, sort_keys=True)}")
        for child in node.children:
            if isinstance(child, Node):
                visit(child, depth + 1)

    visit(root, 0)
    return lines


def target_heading(tree: Node, fragment: str) -> tuple[int, str] | None:
    """The heading an anchor leads to: its index among the page's headings, and its text."""
    everything = list(tree.walk())
    found = [n for n in everything if n.attrs.get("id") == fragment]
    if len(found) != 1:
        return None
    node = found[0]
    headings = [n for n in everything if n.tag in HEADINGS]
    # A span inside a section stands for that section; a section for its first heading.
    holder = node
    if node.tag == "span" and node.parent and node.parent.tag == "section":
        holder = node.parent
    for n in holder.walk():
        if n.tag in HEADINGS:
            return headings.index(n), n.text()
    return (-1, f"<{node.tag}> {node.text()[:80]}")


def main() -> None:
    python = sys.argv[1]
    base_dir, head_dir = SITE / f"{python}-base", SITE / f"{python}-head"
    pages = sorted(p.relative_to(base_dir).as_posix() for p in base_dir.rglob("*.html"))
    base = {p: parse(base_dir / p) for p in pages}
    head = {p: parse(head_dir / p) for p in pages}

    totals: Counter[str] = Counter()
    text_diffs, shape_diffs, image_diffs, changed_links = [], [], [], []
    lost_ids, moved_old_ids, broken, mismatched = [], [], [], []
    for page in pages:
        a, b = base[page], head[page]
        ta, tb = visible_text(a), visible_text(b)
        if ta != tb:
            i = next((i for i, (x, y) in enumerate(zip(ta, tb)) if x != y), min(len(ta), len(tb)))
            text_diffs.append((page, len(ta), len(tb), ta[max(0, i - 60) : i + 90], tb[max(0, i - 60) : i + 90]))
        sa, sb = shape(a), shape(b)
        if sa != sb:
            shape_diffs.append(page)
        ia = [(n.attrs.get("src"), n.attrs.get("alt")) for n in nodes(a, "img")]
        ib = [(n.attrs.get("src"), n.attrs.get("alt")) for n in nodes(b, "img")]
        totals["images"] += len(ia)
        if ia != ib:
            image_diffs.append(page)
        ids_a = [n.attrs["id"] for n in a.walk() if "id" in n.attrs]
        ids_b = [n.attrs["id"] for n in b.walk() if "id" in n.attrs]
        for i in set(ids_a) - set(ids_b):
            lost_ids.append((page, i))
        totals["ids base"] += len(ids_a)
        totals["ids added"] += len(set(ids_b) - set(ids_a))
        for i in set(ids_a) & set(ids_b):
            x, y = target_heading(a, i), target_heading(b, i)
            if x != y:
                moved_old_ids.append((page, i, x, y))
        la = [n for n in a.walk() if "href" in n.attrs]
        lb = [n for n in b.walk() if "href" in n.attrs]
        if len(la) != len(lb):
            mismatched.append((page, len(la), len(lb)))
            continue
        for x, y in zip(la, lb):
            totals["links"] += 1
            ha, hb = x.attrs["href"], y.attrs["href"]
            if ha == hb:
                continue
            changed_links.append((page, x.tag, ha, hb))
            pa, pb = urlsplit(ha), urlsplit(hb)
            if pa.scheme or pb.scheme or (pa.path, pa.query) != (pb.path, pb.query):
                broken.append((page, ha, hb, "path or query differs"))
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(pa.path))) if pa.path else page
            old = target_heading(base[target], unquote(pa.fragment))
            new = target_heading(head[target], unquote(pb.fragment))
            if old is None or new is None or old != new:
                broken.append((page, ha, hb, old, new))

    print("pages", len(pages), dict(totals))
    print("link count differs:", mismatched)
    print("visible text differs on", len(text_diffs), "pages")
    for item in text_diffs:
        print("  ", item[0], item[1], "->", item[2], "\n     base:", item[3], "\n     head:", item[4])
    print("images differ on:", image_diffs)
    print("element tree (without id/href) differs on", len(shape_diffs), ":", shape_diffs)
    print("changed hrefs:", len(changed_links), "on", len({c[0] for c in changed_links}), "pages;",
          dict(Counter(c[0] for c in changed_links)), "tags:", dict(Counter(c[1] for c in changed_links)))
    print("changed hrefs whose target heading is not the same, or missing:", len(broken), broken[:10])
    print("base ids lost in head:", lost_ids)
    print("base ids that now lead to another heading:", len(moved_old_ids), moved_old_ids[:10])

    # Local links of the head site that resolve to nothing, against the same count on base.
    for label, trees, folder in (("base", base, base_dir), ("head", head, head_dir)):
        dead = []
        for page, tree in trees.items():
            for n in tree.walk():
                url = urlsplit(n.attrs.get("href", n.attrs.get("src", "")))
                if url.scheme or url.netloc or not (url.path or url.fragment):
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(url.path))) if url.path else page
                if not (folder / target).exists():
                    dead.append((page, url.path))
                elif url.fragment and target in trees and not any(
                    m.attrs.get("id") == unquote(url.fragment) for m in trees[target].walk()
                ):
                    dead.append((page, url.path + "#" + url.fragment))
        print(label, "dead local links:", len(dead), sorted(set(d[1] for d in dead))[:8])

    # Search index, which holds anchors too.
    def index(folder: Path) -> dict:
        raw = (folder / "searchindex.js").read_text(encoding="utf-8")
        return json.loads(raw[raw.index("(") + 1 : raw.rindex(")")])

    x, y = index(base_dir), index(head_dir)
    print("searchindex keys that differ:", [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)])
    at_x, at_y = x["alltitles"], y["alltitles"]
    print("  titles only base:", sorted(set(at_x) - set(at_y)), "only head:", sorted(set(at_y) - set(at_x)))
    bad = []
    for title in set(at_x) & set(at_y):
        for (doc_a, anchor_a), (doc_b, anchor_b) in zip(at_x[title], at_y[title]):
            name_a, name_b = x["docnames"][doc_a] + ".html", y["docnames"][doc_b] + ".html"
            if name_a != name_b:
                bad.append((title, name_a, name_b))
            elif anchor_a != anchor_b and target_heading(base[name_a], anchor_a) != target_heading(head[name_b], anchor_b):
                bad.append((title, anchor_a, anchor_b))
    print("  search anchors that lead elsewhere:", len(bad), bad[:6])


if __name__ == "__main__":
    main()
