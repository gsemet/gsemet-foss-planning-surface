"""Helpers to read the minified engine bundle without printing it whole.

Usage (from the worktree root, `python -I <this file> <command> ...`):
  find TEXT              byte offsets of TEXT in the bundle
  pool TEXT              string pool indexes whose string contains TEXT
  uses INDEX             byte offsets of E(INDEX), with the enclosing definition's name
  def NAME [MAXLEN]      the definition of the minified function NAME, with its byte offset
  refs NAME              definitions that mention NAME
  at OFFSET [BEFORE AFTER]  a slice of the bundle
"""
import bisect
import json
import re
import subprocess
import sys

BUNDLE = "node_modules/@plantuml/core/plantuml.js"
DATA = open(BUNDLE, "rb").read()
TEXT = DATA.decode("latin-1")  # one character per byte: offsets are byte offsets


def pool():
    """The strings E(n) answers, read by evaluating the array literal with node."""
    global _pool
    if _pool is None:
        start = TEXT.index('D2R(["') + len("D2R(")
        end = TEXT.index('"]);', start) + 2
        literal = DATA[start:end]
        script = "let c='';process.stdin.setEncoding('utf8');process.stdin.on('data',d=>c+=d);"                  "process.stdin.on('end',()=>process.stdout.write(JSON.stringify(require('vm').runInNewContext(c))))"
        out = subprocess.run(["node", "-e", script], input=literal, capture_output=True, check=True).stdout
        _pool = json.loads(out.decode("utf-8"))
    return _pool


_pool = None

# A definition starts at a line start or after `},` / `;` as `name=` followed by an arrow or function,
# or as `function name(`.
DEF = re.compile(
    r"(?:(?<=[,;\n{}])|(?<=^))(?:let |var )?([A-Za-z_$][\w$]*)=(?:\([\w$,]*\)=>|[\w$]+=>|function\()"
    r"|(?<![\w$])function ([A-Za-z_$][\w$]*)\("
)
_defs = None


def defs():
    global _defs
    if _defs is None:
        _defs = [(m.start(), m.group(1) or m.group(2)) for m in DEF.finditer(TEXT)]
    return _defs


def enclosing(offset):
    index = bisect.bisect_right([d[0] for d in defs()], offset) - 1
    return defs()[index] if index >= 0 else (None, None)


def body(offset):
    """The definition that starts at offset, cut at the brace that closes its body."""
    arrow = TEXT.find("{", offset)
    depth = 0
    i = arrow
    quote = None
    while i < len(TEXT):
        c = TEXT[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return TEXT[offset : i + 1]
        i += 1
    return TEXT[offset:]


def main(argv):
    command = argv[1]
    if command == "find":
        needle = argv[2].encode("utf-8").decode("latin-1")
        for m in re.finditer(re.escape(needle), TEXT):
            print(m.start(), "in", enclosing(m.start()))
    elif command == "pool":
        for index, value in enumerate(pool()):
            if argv[2] in value:
                print(index, json.dumps(value))
    elif command == "str":
        values = pool()
        for index in argv[2:]:
            print(index, json.dumps(values[int(index)]))
    elif command == "uses":
        for m in re.finditer(r"(?<![\w$.])E\(%d\)" % int(argv[2]), TEXT):
            print(m.start(), "in", enclosing(m.start()))
    elif command == "def":
        limit = int(argv[3]) if len(argv) > 3 else 4000
        values = pool()
        found = False
        for offset, name in defs():
            if name == argv[2]:
                found = True
                source = body(offset)
                print("== offset", offset, "length", len(source))
                shown = source[:limit].encode("latin-1").decode("utf-8", "replace")
                print(shown)
                ids = sorted({int(x) for x in re.findall(r"(?<![\w$.])E\((\d+)\)", source[:limit])})
                for i in ids:
                    print("   E(%d) = %s" % (i, json.dumps(values[i])[:200]))
        if not found:
            print("no definition", argv[2])
    elif command == "refs":
        name = re.escape(argv[2])
        seen = {}
        for m in re.finditer(r"(?<![\w$.])%s(?![\w$])" % name, TEXT):
            d = enclosing(m.start())
            seen.setdefault(d, []).append(m.start())
        for d, offsets in list(seen.items())[:60]:
            print(d, len(offsets), offsets[:5])
        print(len(seen), "definitions mention", argv[2])
    elif command == "at":
        offset = int(argv[2])
        before = int(argv[3]) if len(argv) > 3 else 200
        after = int(argv[4]) if len(argv) > 4 else 400
        print(DATA[offset - before : offset + after].decode("utf-8", "replace"))


if __name__ == "__main__":
    main(sys.argv)
