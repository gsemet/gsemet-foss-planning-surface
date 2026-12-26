from pathlib import Path

p = Path(__file__).with_name("flow.py")
s = p.read_text("utf-8")
old = '        for k in range(1, 16):\n'
assert old in s
s = s.replace(old, '''        for cr in (H, GONE, JUNK, LOCK, CODEX, BIG):
            m("cancel", cr, "--epoch", 1, show=r"cancel|refused|error")
''' + old, 1)
p.write_text(s, "utf-8")
