"""Which @start kinds the bundled engine draws.

Usage, from the worktree root:
  python -I -B <this file> sources out/cr525/kinds.json
  node <explore.mjs> out/cr525/kinds.json out/cr525/kinds
  python -I -B <this file> summary out/cr525/kinds <out txt>
"""
import json
import pathlib
import re
import sys

BODIES = {
    "activity": ":a;", "bpm": ":a;\n:b;", "board": "Todo", "blockdiag": "a -> b", "bytefield": "a", "c4": "a",
    "chart": 'h-axis [Jan, Feb]\nbar "s" [1, 2]', "chen": "entity E {\n x\n}", "chronology": '"A" happens on 2024-01-01',
    "component": "[a]", "crash": "", "creole": "**bold** text", "def": "A: x", "ditaa": "+--------+\n|  A     |\n+--------+",
    "dot": "digraph G {\n a -> b\n}", "ebnf": 'a = "x" ;', "files": "/a/b.txt", "flow": '1,east "a"', "gantt": "[A] lasts 2 days",
    "git": "* a\n** b", "gitgraph": "* a", "hcl": 'a = "x"', "jcckit": "data/curves = c1", "json": '{"a": 1}', "latex": r"\sum_{i=0}^{n} i",
    "math": "f(x)=x^2", "mindmap": "* root\n** child", "network": "a", "nwdiag": "network n {\n a;\n}", "packetdiag": "0-7: a\n8-15: b",
    "pie": '"a" : 1', "project": "[A] lasts 2 days", "rackdiag": "1: a", "regex": "a(b|c)*", "run": "", "salt": "{\n [OK]\n}",
    "seqdiag": "a -> b", "sprites": "", "sudoku": "", "timing": 'clock "C" as C with period 50', "toml": "a = 1", "tree": "+ a",
    "uml": "Alice -> Bob", "wbs": "* root\n** child", "webp": "a", "wire": "* a [100x100]", "xearth": "", "yaml": "a: 1", "zed": "a",
}
# The 29 words of the engine's start word detection (pool strings 231 to 259), each also tried in the
# engine's `@startexplain<word>` form.
ENGINE_WORDS = ("bpm board chart creole chronology chen crash dot def ebnf flow files gantt git hcl json latex "
                "math mindmap nwdiag project packetdiag regex salt sprites uml wire wbs yaml").split()
for word in ENGINE_WORDS:
    BODIES["explain" + word] = BODIES[word]

if sys.argv[1] == "sources":
    cases = [{"id": f"k_{kind}", "source": f"@start{kind}\n{body}\n@end{kind}"} for kind, body in sorted(BODIES.items())]
    target = pathlib.Path(sys.argv[2])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(cases, indent=1) + "\n", encoding="utf-8", newline="\n")
else:
    lines = ["kind\tanswer of the engine to one source of the kind (light mode)"]
    for kind in sorted(BODIES):
        svg = (pathlib.Path(sys.argv[2]) / f"k_{kind}.light.svg").read_text(encoding="utf-8")
        text = "".join(re.findall(r"<text\b[^>]*>([^<]*)</text>", svg))
        if svg.startswith("ERROR "):
            answer = "onError: " + svg[6:].strip()[:80]
        elif "Diagram not supported by this release" in text:
            answer = "unsupported picture"
        elif "[From " in text:
            answer = "banner picture"
        elif "does not sound like" in text or "Syntax error!" in text:
            answer = "data or grammar error picture"
        else:
            answer = "drawn"
        lines.append(f"{kind}\t{answer}")
    pathlib.Path(sys.argv[3]).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
