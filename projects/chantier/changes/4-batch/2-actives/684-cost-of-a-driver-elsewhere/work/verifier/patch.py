from pathlib import Path

p = Path(__file__).with_name("flow.py")
s = p.read_text("utf-8")
old = '        say("batch status now:", sw.batch().get("status"),\n            "| CR statuses:"'
assert old in s
new = '''        for k in range(1, 16):
            done = sw.chantier("order", "done", f"O-{k}", "--epoch", 1, expect=None, lease=False,
                               named=False)
            if not done[0]:
                say(f"[main] $ chantier order done O-{k} --epoch 1 -> exit 0")
''' + old
s = s.replace(old, new, 1)
s = s.replace('archives = sorted((sw.state / "5-archives").rglob("batch-*.json"))',
              'archives = sorted((sw.state / "5-archives").rglob("batch-*.json"))\n'
              '        say("batch record still in 4-batch:", (sw.folder() / "batch.json").exists() '
              'if sw.folder().exists() else False,\n'
              '            "| closed records:", [a.relative_to(sw.state).as_posix() for a in archives])')
p.write_text(s, "utf-8")
