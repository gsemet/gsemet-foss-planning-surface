"""Old anchors: which of them lead to another heading in head, changelog shift apart."""

from __future__ import annotations

import sys
from collections import Counter

from_dom = __import__("importlib.util").util
spec = from_dom.spec_from_file_location("dom", __file__.replace("anchors.py", "dom.py"))
dom = from_dom.module_from_spec(spec)
spec.loader.exec_module(dom)

python = sys.argv[1]
base_dir, head_dir = dom.SITE / f"{python}-base", dom.SITE / f"{python}-head"
pages: Counter[str] = Counter()
other = []
checked = 0
for path in sorted(base_dir.rglob("*.html")):
    page = path.relative_to(base_dir).as_posix()
    a, b = dom.parse(path), dom.parse(head_dir / page)
    ids = {n.attrs["id"] for n in a.walk() if "id" in n.attrs}
    for i in ids:
        checked += 1
        x, y = dom.target_heading(a, i), dom.target_heading(b, i)
        if x == y:
            continue
        # Same heading text one position later on the changelog is the added "Unreleased" heading.
        if page == "changelog.html" and x and y and x[1] == y[1] and y[0] == x[0] + 1:
            pages["changelog shift"] += 1
            continue
        other.append((page, i, x, y))
print("old ids checked:", checked)
print("explained by the added heading:", dict(pages))
print("other old ids leading elsewhere:", len(other), other)
