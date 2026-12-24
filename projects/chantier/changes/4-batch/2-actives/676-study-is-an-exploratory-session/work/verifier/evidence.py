"""Copy the probe transcripts from work/scratch into verifier/evidence, home paths rewritten."""

from __future__ import annotations

import re
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
OUT = WORK / "verifier" / "evidence"
OUT.mkdir(exist_ok=True)
ANSI = re.compile(r"\x1b\[[0-9;]*m")
NAMES = {
    "c1c6.log": "c1-c6-briefs.txt",
    "c2.log": "c2-join-refusal.txt",
    "c3.log": "c3-recorded-study.txt",
    "c3b.log": "c3-recorded-study-end.txt",
    "c3c.log": "c3-recorded-study-record.txt",
    "c3board.log": "c3-board-readers.txt",
    "c4.log": "c4-validate-pruning.txt",
    "c5.log": "c5-config.txt",
    "hosts.log": "card-host-rows.txt",
    "c10.log": "c10-three-ends.txt",
    "mod.log": "c8-just-mod.txt",
    "v/modbase.log": "c8-head-tests-base-hook.txt",
    "base-tests.log": "study-tests-on-base.txt",
}


def clean(text: str) -> str:
    text = ANSI.sub("", text)
    for folder, name in ((WORK / "scratch" / "v", "<scratch>"), (Path.home(), "<home>")):
        for form in (str(folder), str(folder).replace("\\", "\\\\"), folder.as_posix()):
            text = re.sub(re.escape(form), lambda _: name, text, flags=re.IGNORECASE)
        posix = folder.as_posix()
        text = text.replace("/" + posix[0].lower() + posix[2:], name)
    return re.sub(re.escape(Path.home().name), "<user>", text, flags=re.IGNORECASE)


for source, target in NAMES.items():
    path = WORK / "scratch" / source
    if not path.is_file():
        print("missing", source)
        continue
    text = clean(path.read_text(encoding="utf-8", errors="replace"))
    (OUT / target).write_text(text, encoding="utf-8", newline="\n")
    print(target, len(text), text.count("<user>"))
sys.exit(0)
