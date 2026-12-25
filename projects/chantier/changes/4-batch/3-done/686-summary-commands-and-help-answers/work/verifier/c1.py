"""C1 on a throwaway project: `brief spec-writer` at the head, then the two `summary` commands the
printed card gives, run as written with their placeholders replaced."""

import json
import re
import shlex
from pathlib import Path

from run import HERE, check, run

P = HERE / "p"


def call(*argv, full=True):
    code, out, err = run(*argv, cwd=P)
    print(f"$ chantier {shlex.join(argv)}\nexit {code}")
    print(out.rstrip() if full else "")
    print(f"stderr: {err.rstrip() or '(empty)'}\n")
    return code, out, err


call("init")
call("file", "Card proof: the two summary commands of the spec-writer card.", "--title", "Card proof")
folder = next((P / ".agents/changes/1-inbox").iterdir())
rel = folder.relative_to(P).as_posix()
code, out, _ = call("brief", "spec-writer", rel)
brief = next(P.glob(".git/chantier/briefs/**/*spec-writer*.md"))
text = brief.read_text(encoding="utf-8")
print(f"brief file: {brief.relative_to(HERE).as_posix()} ({len(brief.read_bytes())} bytes)")
line = next(x for x in text.splitlines() if x.startswith("You own `03-change-spec.md`"))
printed = re.findall(r"`\$CHANTIER (summary [^`]+)`", line)
print(f"commands the printed card gives: {printed}")
check(
    "C1 the brief holds both commands whole",
    printed == ["summary lint <the CR's folder>",
                "summary set <the CR's folder> --title \"\u2026\" --summary \"\u2026\""],
)
(folder / "03-change-spec.md").write_text("# Card proof\n\n## Goal\n\nProve the card.\n", "utf-8")


def filled(command):
    command = command.replace("<the CR's folder>", rel)
    command = command.replace('--title "\u2026"', '--title "Card proof title"')
    command = command.replace('--summary "\u2026"', '--summary "The card gives both commands."')
    return shlex.split(command)


lint = call(*filled(printed[0]))
done = call(*filled(printed[1]))
stored = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
print("summary.json:", json.dumps(stored, ensure_ascii=False)[:400])
again = call(*filled(printed[0]))
check(
    "C1 `summary set` as the card writes it succeeds and stores title and summary",
    lint[0] == 2 and "no summary" in lint[1] and again[0] == 0 and done[0] == 0 and stored.get("title") == "Card proof title"
    and stored.get("summary") == "The card gives both commands.",
)
