"""C10: a study's three ends, as the Researcher card writes them, on head with real commands.

Each run: file the question, write the study's files, work in a detached worktree at the path of
the facts' `worktrees:` line, copy the prototype back, then end as the card says. A second project
holds an open batch, so the Researcher runs beside a Chief of Staff that holds the lease.
"""

from __future__ import annotations

import sys

from probe import SCRATCH, call, chantier, clean, new

sys.stdout.reconfigure(encoding="utf-8")


def say(name: str, *words: str, show: bool = True) -> tuple[int, str]:
    code, out = chantier(name, "head", "claude", *words)
    if show:
        print(f"$ chantier {' '.join(words)}\n{clean(out).rstrip()}\n[exit {code}]")
    return code, out


def stages(name: str) -> None:
    changes = SCRATCH / name / ".agents" / "changes"
    for folder in sorted(p for p in changes.rglob("*") if p.is_dir()):
        parts = folder.relative_to(changes).parts
        if len(parts) > 1 and parts[-1][:6].isdigit():
            files = sorted(f.name for f in folder.iterdir())
            print(f"  {'/'.join(parts)}: {files}")


def study(name: str, title: str) -> tuple:
    say(name, "file", title, "--title", title)
    folder = sorted((SCRATCH / name / ".agents" / "changes" / "1-inbox").iterdir())[-1]
    for file, text in (
        ("01-intent.md", f"# {title}\n\nA benchmark answers it.\n"),
        ("02-answers.md", "# Answers\n\nThe result is a report.\n"),
    ):
        (folder / file).write_text(text, encoding="utf-8")
    rel = folder.relative_to(SCRATCH / name).as_posix()
    say(name, "summary", "lint", rel)
    _, out = say(name, "brief", "researcher", rel, show=False)
    named = [line for line in out.splitlines() if line.startswith("Read ")]
    print("brief's last line:", clean(named[-1]) if named else clean(out))
    tree = SCRATCH / f"{name}.worktrees" / f"study-{folder.name}"
    repo = SCRATCH / name
    for args in (
        ["git", "-C", str(repo), "worktree", "add", "--detach", str(tree), "main"],
        ["git", "-C", str(tree), "status", "--short", "--branch"],
    ):
        code, out = call(args, repo)
        print(f"$ {clean(' '.join(args))}\n{clean(out).rstrip()}\n[exit {code}]")
    (tree / "bench.py").write_text("print(1)\n", encoding="utf-8")
    (folder / "prototypes").mkdir(exist_ok=True)
    (folder / "prototypes" / "bench.py").write_bytes((tree / "bench.py").read_bytes())
    (folder / "04-study-report.md").write_text("# Report\n\n- finding\n", encoding="utf-8")
    return folder, rel, tree


def drop(name: str, tree) -> None:
    repo = SCRATCH / name
    args = ["git", "-C", str(repo), "worktree", "remove", str(tree)]
    code, out = call(args, repo)
    print(f"$ {clean(' '.join(args))}\n{clean(out).rstrip()}\n[exit {code}]")
    if code != 0:
        print("  (untracked prototype kept in the worktree; `--force` not in the card)")
    _, out = call(["git", "-C", str(repo), "status", "--porcelain"], repo)
    print(f"main checkout status: {out.strip() or 'clean'}")


def ends(name: str) -> None:
    print(f"\n===== {name}: end NOTHING")
    folder, rel, tree = study(name, "Is the cache worth it")
    say(name, "triage", rel, "--done", "--note", "No change: the owner keeps it as is")
    drop(name, tree)

    print(f"\n===== {name}: end ONE CR")
    folder, rel, tree = study(name, "Why is the load slow")
    drop(name, tree)
    print("folder stays:", folder.is_dir(), rel)
    (folder / "03-change-spec.md").write_text("# Make the load fast\n\nCache it.\n", encoding="utf-8")
    say(name, "triage", rel, "--ready")

    print(f"\n===== {name}: end SEVERAL")
    folder, rel, tree = study(name, "Which store fits")
    for title in ("Cache the reads", "Drop the full scan"):
        say(name, "file", f"{title}: from the study {folder.name}, 04-study-report.md", "--title", title)
    say(name, "triage", rel, "--done", "--note", "Two changes, filed")
    drop(name, tree)
    stages(name)
    inbox = SCRATCH / name / ".agents" / "changes" / "1-inbox"
    for item in sorted(inbox.iterdir()):
        for file in sorted(item.glob("*.md")):
            text = file.read_text(encoding="utf-8").strip().replace("\n", " | ")
            print(f"  {item.name}/{file.name}: {text[:200]}")


new("c10")
ends("c10")
code, out = say("c10", "validate", show=False)
print(f"\nvalidate exit {code}: {clean(out).strip()[:1500]}")

print("\n===== ONE CR joins a batch once it has its specification")
ready = sorted((SCRATCH / "c10" / ".agents" / "changes" / "3-ready").iterdir())[0]
say("c10", "open", ready.relative_to(SCRATCH / "c10").as_posix(), "--default-branch", "main")

print("\n===== beside a live Chief of Staff (the batch above holds the lease)")
say("c10", "seat")
folder, rel, tree = study("c10", "Is the queue needed")
say("c10", "triage", rel, "--done", "--note", "No")
drop("c10", tree)

print("\n===== a study folder taken from the backlog, end NOTHING")
say("c10", "file", "Old question", "--title", "Old question")
item = sorted((SCRATCH / "c10" / ".agents" / "changes" / "1-inbox").glob("*old-question"))[0]
say("c10", "triage", item.relative_to(SCRATCH / "c10").as_posix(), "--priority", "P2")
item = sorted((SCRATCH / "c10" / ".agents" / "changes" / "2-backlog" / "P2").glob("*old-question"))[0]
(item / "04-study-report.md").write_text("# Report\n", encoding="utf-8")
say("c10", "triage", item.relative_to(SCRATCH / "c10").as_posix(), "--done", "--note", "Answered")
stages("c10")
