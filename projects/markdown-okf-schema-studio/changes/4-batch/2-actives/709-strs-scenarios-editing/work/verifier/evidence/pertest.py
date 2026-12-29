"""Per test title: assert calls of the base test that the head test(s) of the same title no longer hold."""
import re
from collections import Counter, defaultdict
from asserts import ROOT, CALL, end_of_call

TITLE = re.compile(r"""^[ \t]*(?:await\s+)?(?:\w+\.)?(?:test|it)\(\s*(["'`])((?:\\.|(?!\1).)*)\1""", re.M)


def per_test(tree):
    found = defaultdict(Counter)
    for path in (ROOT / tree / "test").rglob("*"):
        if path.suffix not in (".ts", ".js", ".mjs") or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        titles = [(m.start(), m.group(2)) for m in TITLE.finditer(text)]
        for match in CALL.finditer(text):
            owner = [t for s, t in titles if s <= match.start()]
            body = text[match.start():end_of_call(text, match.end() - 1)]
            found[owner[-1] if owner else path.stem.split(".")[0] + ":helpers"][re.sub(r",(?=[)\]}])", "", re.sub(r"\s+", "", body))] += 1
    return found


base, head = per_test("base"), per_test("head")
for title, calls in base.items():
    lost = calls - head.get(title, Counter())
    if lost:
        print(f"== {title[:110]} (head test {'present' if title in head else 'absent'})")
        for key, count in lost.items():
            print(f"   x{count} {key[:150]}")
