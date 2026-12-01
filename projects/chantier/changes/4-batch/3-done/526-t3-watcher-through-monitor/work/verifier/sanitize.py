import re
from pathlib import Path

root = Path(
    "C:/Users"
) / Path.home().name / "Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/526-t3-watcher-through-monitor/work/verifier"
user = re.escape(Path.home().name)
sep = r"(?:\\+|/)"

for f in (root / "evidence").glob("*"):
    text = f.read_text(encoding="utf-8", errors="replace")
    new = re.sub(r"[A-Za-z]:" + sep + "Users" + sep + user, "<home>", text, flags=re.I)
    new = re.sub(r"/[a-z]/Users/" + user, "<home>", new, flags=re.I)
    new = re.sub("pytest-of-" + user, "pytest-of-<user>", new, flags=re.I)
    new = re.sub(user + r"(?=[/\\])", "<user>", new, flags=re.I)
    if new != text:
        f.write_text(new, encoding="utf-8", newline="\n")
        print("sanitized", f.name)

script = root / "live_watch.py"
text = script.read_text(encoding="utf-8")
new = re.sub(
    r'Path\("C:/Users/' + user + r'/(Projets/[^"]*)"\)',
    r'(Path.home() / "\1")',
    text,
)
script.write_text(new, encoding="utf-8", newline="\n")

left = [str(f.relative_to(root)) for f in root.rglob("*") if f.is_file() and re.search(user, f.read_text(encoding="utf-8", errors="replace"), re.I)]
print("files still naming the user under work/verifier:", left or "none")
