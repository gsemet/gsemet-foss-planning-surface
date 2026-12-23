import sys, pathlib, re
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
for a, b in [
    ("New or changed tests (they fail on the previous code)", "New or changed tests"),
    ("shows the requirement it would have picked.", "shows the requirement it would have picked, or no example when none qualifies."),
]:
    assert a in t, a
    t = t.replace(a, b, 1)
t, n = re.subn(r"- \[x\] Review: .*", "- [x] Review: approved at `a4698a9` (reviewed head of the code, its last fix committed as `a055544`) and at `a055544` (changelog)", t)
assert n == 1
p.write_text(t, encoding="utf-8", newline="\n")
