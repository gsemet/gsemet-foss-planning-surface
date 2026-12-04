"""J14 and C9 on run 8's steering commands, before and after. Prints counts only.
usage: run8.py <base evals/kit> <head evals/kit> <run 8 Foreman transcript>"""
import sys, time
from pathlib import Path
base, head, t = (Path(a) for a in sys.argv[1:4])
import importlib.util
def load(name, kit):
    sys.path.insert(0, str(kit))
    spec = importlib.util.spec_from_file_location(name, kit / "audit.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
b, a = load("audit_before", base), load("audit_after", head)
cmds = a.Agent(t, {}).bash()
print("shell commands in the transcript:", len(cmds))
for name, mod, read in (("before", b, lambda c: c), ("after", a, a.followed)):
    rules = [c for c in cmds if mod.RULES_COMMAND.search(read(c))]
    print(f"{name}: J14 {'PASS' if rules else 'FAIL'} ({len(rules)} command(s) read the rules)")
    for mode, rx in (("foreman", mod.EPOCH_COMMANDS), ("direct", mod.DIRECT_EPOCH_COMMANDS)):
        owing = [c for c in cmds if rx.search(read(c))]
        bad = [c for c in owing if "--epoch" not in c]
        print(f"{name}: C9 ({mode} regex) {'PASS' if not bad else 'FAIL'}: {len(owing)} command(s) owe an epoch, {len(bad)} without")
start = time.perf_counter()
out = [a.followed(c) for c in cmds]
print("commands with followed lines added:", sum(o != c for o, c in zip(out, cmds)),
      "| lines added:", sum(o[len(c):].count("\nchantier.py") for o, c in zip(out, cmds)),
      "| every output starts with its input:", all(o.startswith(c) for o, c in zip(out, cmds)))
