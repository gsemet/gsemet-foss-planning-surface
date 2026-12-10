"""Compare the ordinary pass and fail runs of two flow outputs, with run-specific words masked."""

import difflib
import re
import sys
from pathlib import Path


def ordinary(path: str) -> list[str]:
    text = Path(path).read_text("utf-8")
    text = text[text.index("## ordinary run: ok") : text.index("## cancel while")]
    text = re.sub(r"\d{8}-\d{6}", "<stamp>", text)
    text = re.sub(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])", "<sha>", text)
    text = re.sub(r"at [0-9a-f]{7}\b", "at <sha7>", text)
    text = re.sub(r"scratch([\\/])[ab]\b", r"scratch\1<repo>", text)
    return text.splitlines()


diff = list(difflib.unified_diff(ordinary(sys.argv[1]), ordinary(sys.argv[2]), lineterm=""))
print(f"lines compared: {len(ordinary(sys.argv[1]))} and {len(ordinary(sys.argv[2]))}")
print("\n".join(diff) if diff else "no difference")
