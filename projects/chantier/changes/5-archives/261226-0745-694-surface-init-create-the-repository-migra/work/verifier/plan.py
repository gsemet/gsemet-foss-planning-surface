"""The clone's own plan: CRs in every stage and the trash, batch state, files of every kind."""

from h import ROOT, ch, git, write

(ROOT / "demo").rename(ROOT / "code")  # where checkout.yml places the clone
code = ROOT / "code"
ch("init", cwd=code, check=True)
for title in ("Inbox idea", "Backlog one", "Backlog four", "Ready one", "Archived one", "Dropped"):
    ch("file", f"{title} text", "--title", title, cwd=code, check=True)
changes = code / ".agents" / "changes"
folders = sorted(p.name for p in (changes / "1-inbox").iterdir())
print("filed:", folders)
for name, stage in zip(
    folders[1:], ("2-backlog/P1", "2-backlog/P4", "3-ready", "5-archives", "6-trash"), strict=True
):
    (changes / stage).mkdir(parents=True, exist_ok=True)
    (changes / "1-inbox" / name).rename(changes / stage / name)
ready = f"3-ready/{folders[3]}"
write(
    changes,
    {
        f"{ready}/work/notes.md": "notes\r\nwith CRLF\r\n",
        f"{ready}/work/run.log": "a log, ignored by git\n",
        f"{ready}/work/scratch/kept.txt": "scratch\n",
        f"{ready}/work/gates/g.log": "gate\n",
        f"{ready}/seat.json": "a CR's own file of a state name\n",
        "kept-notes.md": "a file chantier does not know\n",
        "my-folder/deep/x.bin": "unknown folder\n",
        "issues.json": "{}\n",
        "restored.json": "{}\n",
        "seat.json": "{}\n",
        "board-seen.jsonl": "{}\n",
        "arrivals-told.json": "{}\n",
        ".closing-batch-00": "x\n",
    },
)
print(git("status", "--porcelain", "--ignored", cwd=code, quiet=True))
