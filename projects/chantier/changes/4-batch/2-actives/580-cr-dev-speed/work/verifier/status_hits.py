"""Name the STATUS.md and STATUS.json lines that hold an id or a home path, values masked."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1]); user = Path.home().name
for name in ("STATUS.md", "STATUS.json"):
    for i, line in enumerate((root / name).read_text(encoding="utf-8").splitlines(), 1):
        m = line.replace(user, "<user>")
        masked = re.sub(r"(?<![0-9A-Za-z])(?=[0-9a-f-]*\d)(?:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|[0-9a-f]{16,39}|a[0-9a-f]{16})(?![0-9A-Za-z])", "<id>", m)
        masked = re.sub(r"(?i)(\b(?:agent|session|thread|task)[\w ]*[:=\"' ]+)(?=[\w:-]*\d)[\w:-]{10,}", r"\1<id>", masked)
        if masked != line:
            print(f"{name}:{i}: {masked.strip()[:260]}")
