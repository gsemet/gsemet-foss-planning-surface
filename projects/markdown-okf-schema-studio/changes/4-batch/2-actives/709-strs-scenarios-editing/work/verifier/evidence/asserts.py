"""Assert statements of test/ on base that are not on head, as a multiset of whitespace-free calls."""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
CALL = re.compile(r"\b(?:assert\w*|expect\w*)(?:\.\w+)*\s*\(")


def end_of_call(text, start):
    depth, i, quote = 0, start, None
    while i < len(text):
        char = text[i]
        if quote:
            if char == "\\":
                i += 2
                continue
            if char == quote:
                quote = None
        elif char in "\"'`":
            quote = char
        elif char == "/" and text[i:i + 2] == "//":
            i = text.find("\n", i)
            continue
        elif char == "/" and re.search(r"[(,=:]\s*$", text[max(0, i - 6):i]):
            close = re.compile(r"(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\[\n])+/").match(text, i + 1)
            if close:
                i = close.end()
                continue
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return len(text)


def calls(tree):
    found, where = Counter(), {}
    for path in (ROOT / tree / "test").rglob("*"):
        if path.suffix not in (".ts", ".js", ".mjs", ".py") or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        name = path.relative_to(ROOT / tree).as_posix()
        for match in CALL.finditer(text):
            if re.search(r"function\s+$", text[max(0, match.start() - 12):match.start()]):
                continue
            body = text[match.start():end_of_call(text, match.end() - 1)]
            key = re.sub(r",(?=[)\]}])", "", re.sub(r"\s+", "", body))
            found[key] += 1
            where.setdefault(key, []).append(f"{name}:{text.count(chr(10), 0, match.start()) + 1}")
    return found, where


base, base_at = calls("base")
head, head_at = calls("head")
gone = base - head
print("base calls", sum(base.values()), "head calls", sum(head.values()), "gone", sum(gone.values()))
for key, count in sorted(gone.items(), key=lambda kv: base_at[kv[0]][0]):
    print(f"- x{count} {base_at[key][0]} (head has {head[key]}): {key[:220]}")
