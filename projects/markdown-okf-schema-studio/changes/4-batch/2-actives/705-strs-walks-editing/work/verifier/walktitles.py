"""Titles of the editing walks of the head's two files, looked up in a CI log; prints their times."""
import re, sys, pathlib
tree, log = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace")
log = re.sub(r"\x1b\[[0-9;]*m", "", log)
done = {m.group(2): (m.group(1), float(m.group(3))) for m in re.finditer(r"(✔|✖|﹣) (.+?) \((\d+(?:\.\d+)?)ms\)", log)}
total = found = 0
for name in ("editing.test.ts", "editing-palette.test.ts"):
    titles = re.findall(r'^test\(\s*(["\'`])(.+?)\1', (tree / "test/walks" / name).read_text(encoding="utf-8"), re.M)
    n = [done.get(t) for _, t in titles]
    ok = [x for x in n if x and x[0] == "✔"]
    print(name, "walk titles", len(titles), "passed in log", len(ok), "sum s", round(sum(x[1] for x in ok) / 1000, 1), "slowest s", round(max((x[1] for x in ok), default=0) / 1000, 1))
    for (_, t), x in zip(titles, n):
        if not x or x[0] != "✔":
            print("  NOT PASSED:", t, x)
