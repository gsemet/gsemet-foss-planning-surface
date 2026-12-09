"""Search a CR folder for session, transcript and agent ids and home folder paths.
Prints file, pattern class and counts; every matched value is masked. Args: <CR folder> [--show]."""
import os, re, sys
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1])
user = Path.home().name
P = {
    "uuid": r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    "uuid-nodash": r"(?i)(?<![0-9a-f])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{32}(?![0-9a-f])",
    "agent-id": r"(?i)\bagent[-_:][0-9a-f]{6,}|(?<![0-9a-zA-Z])a[0-9a-f]{16}(?![0-9a-zA-Z])",
    "api-or-thread-id": r"\b(?:msg|toolu|req|sess|session|thread|task|run|call)[_:][A-Za-z0-9-]*\d[A-Za-z0-9-]{7,}",
    "t3-id": r"(?i)\b(?:mcp|subagent|delegat\w*)[:_-][0-9a-f]{8}",
    "id-field": r"(?i)(?:session|transcript|agent|thread)[_ -]?id[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9_:-]{8,}",
    "transcript-file": r"(?i)\b[\w-]*[0-9a-f]{8}[\w-]*\.jsonl|rollout-\d{4}",
    "home-path": r"(?i)[a-z]:(?:\\|\|/)+users(?:\\|\|/)+(?!<)[\w.~-]+|(?<![\w.])/(?:c/)?users/(?!<)[\w.-]+|(?<![\w./])/home/(?!<)[\w.-]+|C--Users-[\w-]+|%5C" + "Users%5C",
    "user-name": r"(?i)(?<![a-z])" + re.escape(user) + r"(?![a-z])",
    "email": r"[\w.+-]+@[\w-]+\.(?:com|org|net|fr|io)\b",
}
files = total = 0
for d, _, names in os.walk(root):
    for n in sorted(names):
        f = Path(d) / n
        rel = f.relative_to(root).as_posix()
        raw = f.read_bytes()
        text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8", "replace").replace("\x00", "")
        files += 1
        for label, pat in P.items():
            hits = [(text.count("\n", 0, m.start()) + 1, m[0]) for m in re.finditer(pat, rel + "\n" + text)]
            if hits:
                total += len(hits)
                mask = lambda v: v.replace(user, "<user>") if "--show" not in sys.argv else v
                sample = Counter(re.sub(r"[0-9a-f]", "x", mask(v))[:48] for _, v in hits).most_common(3)
                print(f"{rel} | {label} | {len(hits)} | lines {[l - 1 for l, _ in hits][:6]} | shape {sample}")
print(f"files searched: {files}; hits: {total}")
