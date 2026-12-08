"""CR-583 round 2: cr-lifecycle-line: the draft PR, then CI, then the Verifier
(topics/cr-ship.md); the rare "ready locally" (no PR yet, concepts.md) stays just before the PR."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import DOCS, apply

SVG = "cr-lifecycle-line.svg"
TEXTS = "cr-lifecycle-line-texts.md"

raw = (DOCS / SVG).read_bytes().decode("utf-8")
eol = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace(eol, "\n")

start = text.index('  <rect x="511.0" y="124"')
end = text.index('  <rect x="803.6" y="124"')
old_block = text[start:end]
parts = re.split(r'(?=  <rect x=")', old_block)
parts = [p for p in parts if p]
assert len(parts) == 3, len(parts)
verifier, local, draft = parts


def move(block: str, shift: float) -> str:
    """Shift every x, x1 and x2 of a block by `shift`."""
    return re.sub(
        r'\b(x|x1|x2)="([0-9.]+)"',
        lambda m: f'{m[1]}="{float(m[2]) + shift:.1f}"',
        block,
    )


# Slots after the Driver: 511.0 (92.2 wide), 615.2 (84.2), 711.4 (80.2).
local = move(local, 511.0 - 603.2)
draft = move(draft, 615.2 - 707.4)
verifier = move(verifier, 711.4 - 511.0)

draft = draft.replace(
    '>the PR</text>\n',
    '>the PR,</text>\n  <text x="657.3" y="242" font-size="13.5" fill="#475569" '
    'text-anchor="middle">then 🧪 CI</text>\n',
)
verifier = verifier.replace(
    ">✅ Verifier</text>\n",
    ">✅ Verifier</text>\n"
    '  <text x="751.5" y="200" font-size="13.5" fill="#475569" text-anchor="middle">at the</text>\n'
    '  <text x="751.5" y="220" font-size="13.5" fill="#475569" text-anchor="middle">pushed head</text>\n',
)
new_block = local + draft + verifier

OLD_ORDER = (
    "Driver: the CR driver, with its Coder, Inspector, gate and CI. Verifier: the Verifier. "
    "Ready locally, drawn dashed and rare, no PR yet: the driver hands back. PR in draft: the "
    "driver opens the PR."
)
NEW_ORDER = (
    "Driver: the CR driver, with its Coder, Inspector and gate. Ready locally, drawn dashed and "
    "rare, no PR yet: the driver hands back. PR in draft: the driver opens the PR, then CI runs. "
    "Verifier: the Verifier, at the pushed head."
)

OLD_STEPS = """```md
## Driver

🚜 CR driver
🔨 Coder ·
📏 Inspector
gate · 🧪 CI
```

```md
## Verifier

✅ Verifier
```

```md
## 🟣 Ready locally

🚜 hands
back
rare:
no PR yet
```

```md
## 🟤 PR in draft

🚜 opens
the PR
```
"""
NEW_STEPS = """```md
## Driver

🚜 CR driver
🔨 Coder ·
📏 Inspector
gate
```

```md
## 🟣 Ready locally

🚜 hands
back
rare:
no PR yet
```

```md
## 🟤 PR in draft

🚜 opens
the PR,
then 🧪 CI
```

```md
## Verifier

✅ Verifier
at the
pushed head
```
"""

apply(
    [
        (SVG, old_block, new_block),
        (SVG, ">gate · 🧪 CI</text>", ">gate</text>"),
        (SVG, OLD_ORDER, NEW_ORDER),
        (TEXTS, OLD_ORDER, NEW_ORDER),
        (TEXTS, OLD_STEPS, NEW_STEPS),
    ]
)
