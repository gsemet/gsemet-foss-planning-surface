"""Totals over the round 4 session transcripts (evidence/c11-r4-<name>.txt): per group, the flag
order, `--project`, `--sync`, launcher errors and whether the brief was read, and the --project
targets of the launcher calls. Writes evidence/c11-r4-count.txt."""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent / "evidence"
rows, targets = {}, {}
for f in sorted(HERE.glob("c11-r4-*.txt")):
    if f.name == "c11-r4-count.txt":
        continue
    name = f.stem.removeprefix("c11-r4-")
    text = f.read_text(encoding="utf-8")
    head = text.splitlines()[0]
    kind = re.search(r"\[(\w+)\]", head).group(1)
    if name.startswith("w"):
        group = "no surface, path outside any surface"
    elif kind in ("plain", "e2e"):
        group = "no surface, repository under work/scratch (path holds projects/chantier)"
    else:
        group = f"planning surface, {kind} mode"
    role = "Chief of Staff" if "chief-of-staff" in head else "Griller"
    t = rows.setdefault((group, role), dict(sessions=0, project_first=0, flag_first=0, with_project=0,
                                              sync=0, launcher_errors=0, brief_read=0))
    t["sessions"] += 1
    t["project_first"] += "project first" in head.split("| {")[1]
    t["flag_first"] += "flag first" in head
    t["with_project"] += bool(re.search(r"'--project': \[[^\]]*'yes'", head))
    t["sync"] += "'--sync': True" in head
    t["launcher_errors"] += int(re.search(r"'launcher errors': (\d+)", head).group(1))
    t["brief_read"] += "'reached': 'brief read'" in head
    for m in re.finditer(r'^- \w+: uv run --script [^\n]*?--project[ =]"([^"]+)"', text, re.M):
        short = m.group(1)
        short = re.sub(r".*/work/scratch/", "<scratch>/", short)
        short = re.sub(r".*/\.v688c11/", "<wt scratch>/", short)
        short = re.sub(r".*/gsemet-foss-planning-surface/", "<live surface>/", short)
        targets.setdefault(group, set()).add(short)
out = [f"{g} | {r}: {t}" for (g, r), t in sorted(rows.items())]
out += [f"--project targets, {g}: {sorted(v)}" for g, v in sorted(targets.items())]
text = "\n".join(out) + "\n"
(HERE / "c11-r4-count.txt").write_text(text, encoding="utf-8")
print(text)
