"""The round's evidence text from the raw `r4-*.log` files: paths, keys and the machine's name
replaced, long view payloads cut."""

from __future__ import annotations

import re
import socket
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "evidence" / "environments-described-r4.txt"


def clean(text: str) -> str:
    scratch = HERE.parent / "scratch"
    for where, word in ((scratch, "<scratch>"), (Path.home(), "<home>")):
        for form in (str(where), where.as_posix(), str(where).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), word, text, flags=re.IGNORECASE)
    text = re.sub(r"(?i)\b" + re.escape(socket.gethostname()) + r"\b", "<machine>", text)
    text = re.sub(r"\?k=[\w-]+", "?k=<key>", text)
    return "\n".join(line[:240] for line in text.splitlines())


parts = [f"===== {name}\n{(HERE / name).read_text('utf-8')}"
         for name in ("r4-cli.log", "r4-api-surface.log", "r4-api-solo.log", "r4-restart.log")]
OUT.write_text(clean("\n".join(parts)) + "\n", encoding="utf-8", newline="\n")
left = [w for w in (Path.home().name, socket.gethostname()) if w.lower() in OUT.read_text("utf-8").lower()]
print(OUT.name, len(OUT.read_text("utf-8").splitlines()), "lines; names left:", len(left))
