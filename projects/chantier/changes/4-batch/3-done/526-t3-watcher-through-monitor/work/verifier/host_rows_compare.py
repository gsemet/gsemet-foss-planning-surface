"""`chantier host run-watcher` and every host's rows, at the base and at the head.

argv: <head worktree> <base worktree> <cwd outside any git repository> <evidence folder>
"""

import json
import os
import subprocess
import sys
from pathlib import Path

head, base, cwd, out = (Path(a) for a in sys.argv[1:5])
py = head / ".venv" / "Scripts" / "python.exe"
SRC = Path("skills/chantier/scripts/cli/src")


def env_for(tree: Path, host: str) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("CHANTIER", "T3CODE", "COPILOT", "CLAUDE_CODE"))
    }
    env["PYTHONPATH"] = str(tree / SRC)
    env["PYTHONUTF8"] = "1"
    env["CHANTIER_HOST"] = host
    return env


def run(tree: Path, host: str, *args: str) -> tuple[int, str]:
    p = subprocess.run(
        [str(py), "-m", "chantier", *args],
        cwd=cwd,
        env=env_for(tree, host),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return p.returncode, p.stdout + p.stderr


for label, tree in (("head", head), ("base", base)):
    probe = subprocess.run(
        [str(py), "-c", "import chantier.plugin_files as p; print(p.__file__); print(p.skill_dir())"],
        cwd=cwd,
        env=env_for(tree, "claude"),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    sha = subprocess.run(
        ["git", "-C", str(tree), "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    print(f"== {label} {sha}")
    print(probe.stdout.replace(str(tree), f"<{label}>") + probe.stderr)

lines: list[str] = []
def short(tree: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(tree), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True
    ).stdout.strip()


for label, tree in ((f"base {short(base)}", base), (f"head {short(head)}", head)):
    for host in ("t3code", "claude", "copilot"):
        rc, text = run(tree, host, "host", "run-watcher")
        lines.append(f"### {label}: CHANTIER_HOST={host} chantier host run-watcher\n{text}exit {rc}\n")
(out / "host-run-watcher-base-head.txt").write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("\n".join(lines))

print("== every row of every host, base against head (`chantier host`)")
for host in ("t3code", "claude", "copilot"):
    texts = {}
    for label, tree in (("base", base), ("head", head)):
        rc, text = run(tree, host, "host")
        assert rc == 0, (label, host, text)
        blocks = {}
        for b in text.split("\n\n"):
            ls = b.strip("\n").split("\n")
            if ls[0].startswith("host: "):
                ls = ls[1:]
            blocks[ls[0].split(":")[0]] = ls
        texts[label] = blocks
    b, h = texts["base"], texts["head"]
    changed = [k for k in b.keys() & h.keys() if b[k] != h[k]]
    print(
        f"{host}: rows base={len(b)} head={len(h)} same capabilities in same order="
        f"{list(b) == list(h)} printed blocks that differ={sorted(changed)}"
    )

print("== host JSON files, base against head")
for name in ("t3code.json", "claude-code.json", "copilot.json"):
    rel = Path("skills/chantier/references/hosts") / name
    jb = json.loads((base / rel).read_text(encoding="utf-8"))
    jh = json.loads((head / rel).read_text(encoding="utf-8"))
    rows_b = {r["capability"]: r for r in jb["rows"]} if isinstance(jb, dict) else {r["capability"]: r for r in jb}
    rows_h = {r["capability"]: r for r in jh["rows"]} if isinstance(jh, dict) else {r["capability"]: r for r in jh}
    diff = {
        k: sorted(f for f in rows_b[k].keys() | rows_h[k].keys() if rows_b[k].get(f) != rows_h[k].get(f))
        for k in rows_b
        if rows_b[k] != rows_h[k]
    }
    other = {}
    if isinstance(jb, dict):
        other = [k for k in jb.keys() | jh.keys() if k != "rows" and jb.get(k) != jh.get(k)]
    ways = [k for k, r in rows_h.items() if "ways" in r]
    print(f"{name}: changed rows/fields={diff} other top-level keys changed={other} rows with ways={ways}")
    for k in diff:
        mb, mh = rows_b[k]["means"], rows_h[k]["means"]
        if len(mb) == len(mh):
            print(f"  {k}: changed means indexes (1-based)={[i + 1 for i, (x, y) in enumerate(zip(mb, mh)) if x != y]}")
        print(f"  {k}: head means lengths={[len(m) for m in mh]} mark={rows_h[k]['mark']} roles={rows_h[k]['roles']}")
        for w in rows_h[k].get("ways", []):
            print(f"    way {w['tool']!r} mark={w['mark']} lengths={[len(m) for m in w['means']]}")
