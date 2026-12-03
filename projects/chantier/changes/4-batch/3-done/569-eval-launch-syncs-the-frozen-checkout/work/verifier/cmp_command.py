"""Verifier: the shipped command against the specification's block (argv: spec readme)."""
import re
import sys
import textwrap
from pathlib import Path


def command(path: str) -> str:
    body = Path(path).read_text(encoding="utf-8")
    blocks = [b for b in re.findall(r"```bash\n(.*?)```", body, flags=re.S) if "python -P -c" in b]
    assert len(blocks) == 1, (path, len(blocks))
    return textwrap.dedent(blocks[0]).strip()


spec, shipped = command(sys.argv[1]), command(sys.argv[2])
print("identical:", spec == shipped)
print("identical once the two quote pairs around <this checkout> are removed:",
      spec == shipped.replace('"<this checkout>"', "<this checkout>"))
print("quoted placeholders in the shipped command:", shipped.count('"<this checkout>"'))
