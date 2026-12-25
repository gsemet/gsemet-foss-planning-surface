"""Every tool call and every text of one recorded session, and whether each call ran.

usage: c11_r3_dump.py <stream log name under scratch/v688>
"""

import json
import sys
from pathlib import Path

log = Path(__file__).resolve().parent.parent / "scratch" / "v688" / sys.argv[1]
home = Path.home()


def clean(text):
    for form in (home.as_posix(), str(home), str(home).replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text.replace("/projects/chantier/changes/4-batch/2-actives/688-skills-use-the-launcher/work/scratch/v688", "/...")


for line in log.read_text(encoding="utf-8").splitlines():
    try:
        ev = json.loads(line)
    except ValueError:
        continue
    msg = ev.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    if not isinstance(content, list):
        continue
    for c in content:
        if ev.get("type") == "assistant" and c.get("type") == "text":
            print(clean("say: " + c["text"].replace("\n", " ")[:600]))
        elif ev.get("type") == "assistant" and c.get("type") == "tool_use":
            i = c["input"]
            print(clean(f"{c['name']}: {str(i.get('command') or i.get('file_path') or i)[:500]}"))
        elif ev.get("type") == "user" and c.get("type") == "tool_result":
            r = c.get("content")
            if isinstance(r, list):
                r = " ".join(x.get("text", "") for x in r if isinstance(x, dict))
            print(clean(f"   -> {'ERROR' if c.get('is_error') else 'ok'}: {str(r)[:260]}".replace("\n", " ")))
