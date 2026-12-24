"""C1 and C6: `brief researcher` and `brief study-reviewer` on a throwaway project, base and head."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from probe import SCRATCH, chantier, clean, new

WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-676/skills/chantier")


def show(label: str, side: str, host: str, *words: str) -> str:
    code, out = chantier("b", side, host, *words)
    print(f"\n=== {label}: [{side}/{host}] {' '.join(words)} -> exit {code}")
    print(clean(out).rstrip())
    return out


def brief_file(out: str) -> str:
    found = re.findall(r"([A-Za-z]:/\S+\.md)", out.split("=== start")[0])
    return Path(found[-1]).read_text(encoding="utf-8") if found else ""


def report(label: str, out: str, card: str, folder: str | None) -> None:
    text = brief_file(out)
    shipped = (WT / "references" / card).read_text(encoding="utf-8").strip()
    floor = (WT / "references" / "floor.md").read_text(encoding="utf-8").strip()
    print(f"--- {label}: brief file {len(text.encode())} bytes")
    print("card whole:", shipped in text, "| floor whole:", floor in text)
    facts = text.split("=== facts", 1)[-1].split("=== host rows", 1)[0].strip()
    print(clean(facts))
    print("issue facts:", [w for w in ("issue:", "issue griller", "Issue #") if w in facts])
    if folder:
        print("folder fact present:", any(folder in ln for ln in facts.splitlines() if ln.startswith("CR folder:")))
    rows = text.split("=== host rows", 1)
    print(clean(("=== host rows" + rows[1]).strip()) if len(rows) > 1 else "no host rows")


repo = new("b")
folders = {}
for title in ("Inbox one", "Backlog two", "Batch three"):
    out = show("file", "head", "claude", "file", title)
    folders[title] = SCRATCH / "b" / out.split("filed ", 1)[1].split(";")[0].strip()
show("triage to backlog", "head", "claude", "triage", str(folders["Backlog two"]), "--priority", "P2")
backlog = next((SCRATCH / "b" / ".agents/changes/2-backlog/P2").iterdir())
inbox = folders["Inbox one"]
for f in (inbox, backlog):
    (f / "04-study-report.md").write_text("# report\n", encoding="utf-8")
    print("spec present in", f.name, (f / "03-change-spec.md").exists())

show("before: base has no researcher", "base", "claude", "brief", "researcher")
for host in ("claude", "copilot", "t3code"):
    out = show(f"C1 none {host}", "head", host, "brief", "researcher")
    report(f"C1 none {host}", out, "researcher.md", None)
    for kind, f in (("inbox", inbox), ("backlog", backlog)):
        out = show(f"C1 {kind} {host}", "head", host, "brief", "researcher", f.name)
        report(f"C1 {kind} {host}", out, "researcher.md", f.as_posix())
show("C1 relative path", "head", "claude", "brief", "researcher", inbox.relative_to(SCRATCH / "b").as_posix())
show("C1 unknown folder", "head", "claude", "brief", "researcher", "nope")

show("before: base study-reviewer on a study folder", "base", "claude", "brief", "study-reviewer", inbox.name)
for host in ("claude", "copilot", "t3code"):
    for kind, f in (("inbox", inbox), ("backlog", backlog)):
        out = show(f"C6 {kind} {host}", "head", host, "brief", "study-reviewer", f.name)
        print("first line ok:", out.startswith("chantier study-reviewer for the Researcher, in the project "))
        if kind == "inbox":
            report(f"C6 {kind} {host}", out, "study-reviewer.md", None)
show("C6 offered listed", "head", "t3code", "brief", "study-reviewer", inbox.name, "--offered", "codex/gpt-6.2-astra")
show("C6 offered claude", "head", "t3code", "brief", "study-reviewer", inbox.name, "--offered", "claudeAgent/claude-opus-5-6")
show("C6 offered unlisted", "head", "t3code", "brief", "study-reviewer", inbox.name, "--offered", "codex/gpt-9")
show("C6 models", "head", "t3code", "models")
sys.stdout.flush()
