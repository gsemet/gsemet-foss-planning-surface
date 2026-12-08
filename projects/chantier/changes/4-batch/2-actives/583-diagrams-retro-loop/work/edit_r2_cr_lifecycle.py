"""CR-583 round 2: cr-lifecycle: no recommendation of the steering session's own and the dropped
list on request (A.3); the Debugger and the Conflict resolver (roles.yaml, debugger.md,
conflict-resolver.md, topics/ci.md, topics/cr-ship.md)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

SVG = "cr-lifecycle.svg"
TEXTS = "cr-lifecycle-texts.md"

# The retro row grows from 82 to 96 so that the offer's box holds its lines.
BOXES = [
    ('<rect x="1370" y="1496" width="200" height="82"', '<rect x="1370" y="1496" width="200" height="96"'),
    ('<rect x="1100" y="1496" width="230" height="82"', '<rect x="1100" y="1496" width="230" height="96"'),
    ('<rect x="850" y="1496" width="210" height="82"', '<rect x="850" y="1496" width="210" height="96"'),
    ('<rect x="390" y="1496" width="160" height="82"', '<rect x="390" y="1496" width="160" height="96"'),
]

OLD_OFFER = """  <rect x="590" y="1496" width="220" height="82" rx="10" fill="#1e3a8a"/>
  <text x="700" y="1517" font-size="14.5" font-weight="700" fill="#ffffff" text-anchor="middle">🤵 offers the kept points</text>
  <g font-size="12" fill="#dbeafe" text-anchor="middle"><text x="700" y="1536">with the Completion report,</text><text x="700" y="1552">before any close;</text><text x="700" y="1568">no ranking of its own</text></g>
"""
NEW_OFFER = """  <rect x="590" y="1496" width="220" height="96" rx="10" fill="#1e3a8a"/>
  <text x="700" y="1516" font-size="14.5" font-weight="700" fill="#ffffff" text-anchor="middle">🤵 offers the kept points</text>
  <g font-size="11.5" fill="#dbeafe" text-anchor="middle"><text x="700" y="1534">with the report, before any close;</text><text x="700" y="1550">the steering session adds no</text><text x="700" y="1566">recommendation or ranking;</text><text x="700" y="1582">dropped list shown on request</text></g>
"""

OLD_RETRO_HEAD = """  <!-- ============ RETRO LOOP ============ -->
"""
NEW_RETRO_HEAD = """  <!-- Workers a driver starts only when needed -->
  <text x="540" y="1222" font-size="12.5" fill="#475569">🚜 a driver starts these two only when needed:</text>
  <rect x="540" y="1232" width="220" height="68" rx="10" fill="#e0e7ff" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 3"/>
  <text x="650" y="1253" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle">🔧 Debugger</text>
  <g font-size="12.5" fill="#475569" text-anchor="middle"><text x="650" y="1272">a red check, cause not plain:</text><text x="650" y="1289">a diagnosis, not a fix</text></g>
  <rect x="780" y="1232" width="220" height="68" rx="10" fill="#e0e7ff" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 3"/>
  <text x="890" y="1253" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle">⛓️ Conflict resolver</text>
  <g font-size="12.5" fill="#475569" text-anchor="middle"><text x="890" y="1272">a rebase conflicts: resolves it,</text><text x="890" y="1289">keeps both sides' intent</text></g>

  <!-- ============ RETRO LOOP ============ -->
"""

WORKERS = (
    "and a red check or a failed verification is a new round. chantier take moves",
    "and a red check or a failed verification is a new round. A driver starts two more workers "
    "only when needed: a Debugger, when a red check's cause is not plain, which hands over a "
    "diagnosis, not a fix; and a Conflict resolver, when a rebase conflicts, which resolves it, "
    "never by a merge, keeping both sides' intent. chantier take moves",
)
OFFER = (
    "offers you the kept retro points only, with no ranking of its own, before any close, "
    "the dropped list being given on request;",
    "offers you the kept retro points only, the steering session adding no recommendation or "
    "ranking of its own, before any close, the dropped list being shown on request;",
)

OLD_TEXTS_INVESTIGATOR = """## Rounds

```md
## 🔨 Coder
"""
NEW_TEXTS_INVESTIGATOR = """## Workers started only when needed

```md
🚜 a driver starts these two only when needed:
```

```md
## 🔧 Debugger

a red check, cause not plain:
a diagnosis, not a fix
```

```md
## ⛓️ Conflict resolver

a rebase conflicts: resolves it,
keeps both sides' intent
```

## Rounds

```md
## 🔨 Coder
"""

OLD_TEXTS_OFFER = """with the Completion report,
before any close;
no ranking of its own
"""
NEW_TEXTS_OFFER = """with the report, before any close;
the steering session adds no
recommendation or ranking;
dropped list shown on request
"""

apply(
    [(SVG, old, new) for old, new in BOXES]
    + [
        (SVG, OLD_OFFER, NEW_OFFER),
        (SVG, OLD_RETRO_HEAD, NEW_RETRO_HEAD),
        (SVG, *WORKERS),
        (SVG, *OFFER),
        (TEXTS, *WORKERS),
        (TEXTS, *OFFER),
        (TEXTS, OLD_TEXTS_INVESTIGATOR, NEW_TEXTS_INVESTIGATOR),
        (TEXTS, OLD_TEXTS_OFFER, NEW_TEXTS_OFFER),
    ]
)
