"""Verifier: run the build check copied from the shipped evals/README.md, placeholders filled only.

usage: run_check.py <readme> <outdir> <label> <shell: bash|ps> <from> <arg> <cwd> <cache>
Writes the filled command to <outdir>/<label>.<ext>, runs it, prints a masked log.
"""
import os
import re
import subprocess
import sys
import textwrap
from pathlib import Path

readme, outdir, label, shell, src, arg, cwd, cache = sys.argv[1:9]


def mask(text: str) -> str:
    home = str(Path.home())
    user = Path.home().name
    for form in (home, home.replace("\\", "/"), home.replace("\\", "\\\\"), "/c/Users/" + user):
        text = re.sub(re.escape(form), "<home>", text, flags=re.I)
    return re.sub(re.escape(user), "<user>", text, flags=re.I)


body = Path(readme).read_text(encoding="utf-8")
blocks = [b for b in re.findall(r"```bash\n(.*?)```", body, flags=re.S) if "python -P -c" in b]
assert len(blocks) == 1, len(blocks)
command = textwrap.dedent(blocks[0]).strip()
assert "\n" not in command
assert command.count("<this checkout>") == 2, command.count("<this checkout>")
first, second = command.split("<this checkout>", 1)[0], command.split("<this checkout>", 1)[1]
middle, last = second.rsplit("<this checkout>", 1)
filled = first + src + middle + arg + last

env = dict(os.environ, UV_CACHE_DIR=cache)
Path(outdir).mkdir(parents=True, exist_ok=True)
if shell == "bash":
    script = Path(outdir) / f"{label}.sh"
    script.write_text(filled + "\n", encoding="utf-8", newline="\n")
    argv = [r"C:\Program Files\Git\bin\bash.exe", str(script)]
else:
    script = Path(outdir) / f"{label}.ps1"
    script.write_text(filled + "\nexit $LASTEXITCODE\n", encoding="utf-8-sig")
    argv = ["powershell.exe", "-NoProfile", "-File", str(script)]
run = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
out = (run.stdout or "") + (("[stderr] " + run.stderr) if run.stderr.strip() else "")
print(f"== {label} [{shell}] from={mask(src)} arg={mask(arg)}\n   cwd={mask(cwd)}\n{mask(out).rstrip()}\n   exit={run.returncode}")
