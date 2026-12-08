"""Check the changed docs files: XML parse, viewBox, <desc> against the texts file, no BOM.

Also reports each drawn <text> that no block of its texts file holds, new against the base.
Usage: python check.py <worktree>
"""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"


def git(root: pathlib.Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True)
    return done.stdout.decode("utf-8")


def flat(text: str) -> str:
    return " ".join(text.split())


def drawn_lines(svg: str) -> set[str]:
    root = ET.fromstring(svg.encode("utf-8"))
    drawn = (flat("".join(node.itertext())) for node in root.iter(f"{SVG}text"))
    return {line for line in drawn if line}


def missing(svg: str, texts: str) -> set[str]:
    held = flat(texts)
    return {line for line in drawn_lines(svg) if line not in held}


def main() -> int:
    root = pathlib.Path(sys.argv[1]).resolve()
    names = git(root, "diff", "--name-only", "HEAD").split()
    stems = sorted({re.sub(r"(-texts\.md|\.svg)$", "", n.removeprefix("docs/")) for n in names})
    failed = 0
    for stem in stems:
        svg_path = root / "docs" / f"{stem}.svg"
        texts_path = root / "docs" / f"{stem}-texts.md"
        problems: list[str] = []
        for path in (svg_path, texts_path):
            if path.is_file() and path.read_bytes().startswith(b"\xef\xbb\xbf"):
                problems.append(f"BOM in {path.name}")
        svg = svg_path.read_text(encoding="utf-8")
        tree = ET.fromstring(svg.encode("utf-8"))
        box = tree.get("viewBox", "").split()
        if box[2:] != [tree.get("width"), tree.get("height")]:
            problems.append(f"viewBox {box} differs from the size")
        print(f"{stem}: XML ok, {box[2]}x{box[3]}")
        if texts_path.is_file():
            texts = texts_path.read_text(encoding="utf-8")
            desc = flat(tree.findtext(f"{SVG}desc", default=""))
            if desc not in flat(texts):
                problems.append("<desc> is not in the texts file")
            old_svg = git(root, "show", f"HEAD:docs/{stem}.svg")
            old_texts = git(root, "show", f"HEAD:docs/{stem}-texts.md")
            for line in sorted(missing(svg, texts) - missing(old_svg, old_texts)):
                print(f"  drawn, not in the texts file: {line}")
            # A whole line of a block that the base drew and the drawing no longer does.
            gone = drawn_lines(old_svg) - drawn_lines(svg)
            for line in sorted(gone & {flat(held) for held in texts.splitlines()}):
                print(f"  no longer drawn, still a line of the texts file: {line}")
        for problem in problems:
            print(f"  FAIL: {problem}")
        failed += len(problems)
    print(f"{len(stems)} diagrams, {failed} failures")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
