# String literals (docstrings apart) of the CLI's Python that hold the word chief: python -I strings.py <worktree>
import io
import re
import sys
import tokenize
from pathlib import Path

src = Path(sys.argv[1]) / "skills/chantier/scripts/cli/src/chantier"
word = re.compile(r"(?<![A-Za-z_])chiefs?(?![A-Za-z_])", re.I)
for path in sorted(src.rglob("*.py")):
    for tok in tokenize.generate_tokens(io.StringIO(path.read_text(encoding="utf-8")).readline):
        kind = tokenize.tok_name[tok.type]
        if kind in ("STRING", "FSTRING_MIDDLE") and word.search(tok.string) and not tok.string.startswith('"""'):
            print(f"{path.relative_to(src).as_posix()}:{tok.start[0]}: {tok.string[:160]}")
