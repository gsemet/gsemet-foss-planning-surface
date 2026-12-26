"""C1: every process `init` starts, by an audit hook in its own interpreter; then C3: the flags of
the printed `gh repo create` against the installed gh's help."""

import subprocess
import sys

from h import ROOT, clean, env

s = ROOT / "s"
hook = ROOT / "spawns.py"
hook.write_text(
    """import runpy, sys
started = []
sys.addaudithook(lambda event, args: event == "subprocess.Popen" and started.append(args[1]))
sys.argv = ["chantier", *sys.argv[1:]]
try:
    runpy.run_module("chantier", run_name="__main__")
except SystemExit as e:
    print("init exit", e.code or 0)
lines = [a if isinstance(a, str) else " ".join(map(str, a)) for a in started]
print("processes started:", len(lines))
print("programs:", sorted({x.split()[0].replace("\\\\", "/").rsplit("/", 1)[-1] for x in lines}))
print("any with gh, glab or a git clone:",
      [x for x in lines if x.split()[0].lower().rsplit("\\\\", 1)[-1].startswith(("gh", "glab")) or " clone " in x])
""",
    encoding="utf-8",
)
r = subprocess.run(
    [sys.executable, str(hook), "--project", str(s / "projects" / "n1"), "init"],
    cwd=s,
    env=env(),
    capture_output=True,
    text=True,
    encoding="utf-8",
    timeout=300,
)
print(clean(f"{r.stdout}{r.stderr}"))
print("the clone path exists afterwards:", (ROOT / "n1").exists())

print("### C3")
for args in (["gh", "--version"], ["gh", "repo", "create", "--help"]):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", timeout=60)
    text = clean(r.stdout + r.stderr)
    print("$", " ".join(args))
    print(text)
    if args[-1] == "--help":
        for flag in ("--private", "--add-readme"):
            print(f"{flag} is a listed flag:", any(flag in line.split() for line in text.splitlines()))
print("glab installed:", __import__("shutil").which("glab") is not None)
