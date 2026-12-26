"""Probe the restacked sentence: okfreq commands that load the requirements refuse a link leaving tiers/.

Usage: okfreq_link.py <venv Scripts dir> <new scratch dir>
"""

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

BIN = Path(sys.argv[1])
ROOT = Path(sys.argv[2])
MARK = "OUTSIDE-SECRET-MARKER"
REFUSAL = "Concept path is outside the bundle"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", NO_COLOR="1")


def run(*args, cwd):
    proc = subprocess.run(
        [str(BIN / "okfreq.exe"), *args],
        cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV,
    )
    return proc.returncode, proc.stdout, proc.stderr


def junction(link: Path, target: Path) -> None:
    subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True, capture_output=True)


def snapshot(*roots: Path) -> str:
    digest = hashlib.sha256()
    for root in roots:
        for folder, dirs, files in os.walk(root):
            dirs[:] = sorted(d for d in dirs if not (Path(folder) / d).is_junction())
            for name in sorted(files):
                path = Path(folder) / name
                digest.update(str(path.relative_to(ROOT)).encode())
                digest.update(path.read_bytes())
    return digest.hexdigest()


ROOT.mkdir(parents=True)
project, outside = ROOT / "p", ROOT / "outside"
project.mkdir()
outside.mkdir()
(outside / "leak.md").write_text(f"---\nid: {MARK}\ntitle: {MARK}\n---\n{MARK}\n", encoding="utf-8")

code, out, err = run("init", "requirements", cwd=project)
print("okfreq init requirements: exit", code)
configs = list(project.rglob("config.yml"))
print("config files:", [str(c.relative_to(ROOT)) for c in configs])
bundle = configs[0].parent
rel = str(bundle.relative_to(project)).replace("\\", "/")
tiers = bundle / "tiers"
code, out, err = run("validate", rel, cwd=project)
print("control validate (no link): exit", code, "| refusal", REFUSAL in out + err)
code, out, err = run("index", rel, cwd=project)
print("control index (no link): exit", code)

COMMANDS = [
    ["validate", rel],
    ["validate", rel, "--json"],
    ["lint", rel],
    ["index", rel],
    ["search", "x", rel],
    ["trace", rel],
    ["status", rel],
    ["graph", rel],
    ["update-coverage", rel],
    ["generate-report", rel],
    ["new", "strs", "A title", "--description", "The tool SHALL work.", "--project", "p", "--path", rel],
    ["new", "swrs", "A title", "--description", "The tool SHALL work.", "--project", "p", "--path", rel],
    ["archive", "SwRS-p-001", "--path", rel, "--yes"],
    ["retire", "SwRS-p-001", "--path", rel, "--yes"],
    ["supersede", "SwRS-p-001", "SwRS-p-002", "--path", rel, "--yes"],
]

junction(tiers / "out", outside)
before = snapshot(project, outside)
print("== junction tiers/out -> outside")
for cmd in COMMANDS:
    code, out, err = run(*cmd, cwd=project)
    text = out + err
    name = " ".join(cmd[:2] if cmd[0] == "new" else cmd[:1]) + (" --json" if "--json" in cmd else "")
    print(f"okfreq {name}: exit {code} | refusal {REFUSAL in text} | outside read {MARK in text}")
print("message:", run("index", rel, cwd=project)[2].strip().replace(str(ROOT), "<S>"))
print("project and outside bytes unchanged:", before == snapshot(project, outside))

print("== dot-named junction tiers/.out -> outside (limit stated by the base)")
(tiers / "out").rmdir()
junction(tiers / ".out", outside)
for cmd in (["validate", rel], ["index", rel]):
    code, out, err = run(*cmd, cwd=project)
    print(f"okfreq {cmd[0]}: exit {code} | refusal {REFUSAL in out + err} | outside read {MARK in out + err}")
(tiers / ".out").rmdir()
print("outside file still there:", (outside / "leak.md").is_file())
shutil.rmtree(ROOT)
print("scratch removed:", not ROOT.exists())
