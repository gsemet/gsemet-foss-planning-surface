"""CR-583 round 2: where the critic is drawn, it checks each point against the sources
(references/retro-critic.md, CR-582 on the base) in release-driver, cr-lifecycle-simple and
batch-lifecycle; release-driver's GitHub issue hangs from the owner's word, on the owner's yes
(topics/retro-route.md, retro-route-chantier.md)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

MID = 'font-size="13" fill="#0f172a" text-anchor="middle"'
SMALL = 'font-size="12.5" fill="#0f172a" text-anchor="middle"'
RED = 'fill="#b91c1c" text-anchor="middle"'

# release-driver
RD = "release-driver.svg"
RDT = "release-driver-texts.md"
RD_GROW = (
    'viewBox="0 0 1884 1308" width="1884" height="1308"',
    'viewBox="0 0 1896 1308" width="1896" height="1308"',
)
RD_OLD_CRITIC = f"""  <path d="M1694,676.0 H1797 V650" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="568" width="150" height="80" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="1797" y="587" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">🔬 retro critic</text>
  <text x="1797" y="604" {MID}>at the pause: keep,</text>
  <text x="1797" y="621" {MID}>merge or drop,</text>
  <text x="1797" y="638" {MID}>drops by default</text>
  <path d="M1797,568 V540" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
"""
RD_NEW_CRITIC = f"""  <path d="M1694,676.0 H1797 V658" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="556" width="150" height="100" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="1797" y="574" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">🔬 retro critic</text>
  <text x="1797" y="590" {SMALL}>at the pause: keep,</text>
  <text x="1797" y="605" {SMALL}>merge or drop,</text>
  <text x="1797" y="620" {SMALL}>drops by default,</text>
  <text x="1797" y="635" {SMALL}>checks each point</text>
  <text x="1797" y="650" {SMALL}>against the sources</text>
  <path d="M1797,556 V540" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
"""
RD_OLD_ISSUE = f"""  <text x="1797" y="700" font-size="13" {RED}>a chantier point:</text>
  <text x="1797" y="716" font-size="13" {RED}>a GitHub issue</text>
  <text x="1797" y="744" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">the retro loop today,</text>
  <text x="1797" y="760" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">not in the example</text>"""
RD_NEW_ISSUE = f"""  <path d="M1872,510 H1884 V736 H1874" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="698" width="150" height="76" rx="9" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/>
  <text x="1797" y="716" font-size="13" font-weight="700" {RED}>a chantier point:</text>
  <text x="1797" y="733" font-size="13" {RED}>a GitHub issue,</text>
  <text x="1797" y="749" font-size="13" {RED}>posted only on the</text>
  <text x="1797" y="765" font-size="13" {RED}>owner's yes</text>
  <text x="1797" y="798" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">the retro loop today,</text>
  <text x="1797" y="814" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">not in the example</text>"""
RD_DESC = (
    "a read-only retro critic keeps, merges or drops each one, dropping by default; then the "
    "owner is offered the kept points only, and nothing is filed without the owner's word, a "
    "chantier point becoming a GitHub issue.",
    "a read-only retro critic checks each one against its sources and keeps, merges or drops "
    "it, dropping by default; then the owner is offered the kept points only, and nothing is "
    "filed without the owner's word, a chantier point becoming a GitHub issue, posted only on "
    "the owner's yes.",
)
RD_TEXTS = (
    """at the pause: keep,
merge or drop,
drops by default
""",
    """at the pause: keep,
merge or drop,
drops by default,
checks each point
against the sources
""",
)
RD_TEXTS_ISSUE = (
    """a chantier point:
a GitHub issue
""",
    """a chantier point:
a GitHub issue,
posted only on the
owner's yes
""",
)

# cr-lifecycle-simple
LS = "cr-lifecycle-simple.svg"
LST = "cr-lifecycle-simple-texts.md"
LS_EDITS = [
    ('viewBox="0 0 1040 970" width="1040" height="970"', 'viewBox="0 0 1040 986" width="1040" height="986"'),
    ('<rect width="1040" height="970" fill="#f8fafc"/>', '<rect width="1040" height="986" fill="#f8fafc"/>'),
    (
        '<rect x="530" y="860" width="260" height="40" rx="10" fill="#e0e7ff"',
        '<rect x="530" y="860" width="260" height="56" rx="10" fill="#e0e7ff"',
    ),
    (
        '>keep, merge or drop · drops by default</text>\n',
        '>keep, merge or drop · drops by default</text>\n'
        '  <text x="660" y="909" font-size="12" fill="#475569" text-anchor="middle">'
        "checks each point against the sources</text>\n",
    ),
    (
        '>a chantier point: a GitHub issue</text>\n',
        '>a chantier point: a GitHub issue,</text>\n'
        '  <text x="36" y="913" font-size="12.5" fill="#b91c1c">posted on your yes</text>\n',
    ),
    ('<text x="24" y="934" ', '<text x="24" y="950" '),
    ('<text x="24" y="954" ', '<text x="24" y="970" '),
]
LS_DESC = (
    "a read-only retro critic (🔬) keeps, merges or drops each one, dropping by default,",
    "a read-only retro critic (🔬) checks each one against its sources and keeps, merges or "
    "drops it, dropping by default,",
)
LS_TEXTS = [
    (
        "keep, merge or drop · drops by default\n",
        "keep, merge or drop · drops by default\nchecks each point against the sources\n",
    ),
    ("a chantier point: a GitHub issue\n", "a chantier point: a GitHub issue,\nposted on your yes\n"),
]

# batch-lifecycle
BL = "batch-lifecycle.svg"
BLT = "batch-lifecycle-texts.md"
BL_EDITS = [
    ('viewBox="0 0 1310 880" width="1310" height="880"', 'viewBox="0 0 1310 896" width="1310" height="896"'),
    ('<rect width="1310" height="880" fill="#f8fafc"/>', '<rect width="1310" height="896" fill="#f8fafc"/>'),
    ('<rect x="546" y="744" width="318" height="120"', '<rect x="546" y="744" width="318" height="137"'),
    (
        """    <text x="562" y="804">one read-only retro critic keeps, merges</text>
    <text x="562" y="821">or drops each one, dropping by default;</text>
    <text x="562" y="838">🤵 offers the kept ones with the report,</text>
    <text x="562" y="855">before any close; filed only on your word</text>
""",
        """    <text x="562" y="804">one read-only retro critic checks each</text>
    <text x="562" y="821">against the sources and keeps, merges</text>
    <text x="562" y="838">or drops it, dropping by default;</text>
    <text x="562" y="855">🤵 offers the kept ones with the report,</text>
    <text x="562" y="872">before any close; filed only on your word</text>
""",
    ),
]
BL_DESC = (
    "and one read-only retro critic, which drops by default, keeps, merges or drops each one;",
    "and one read-only retro critic, which drops by default, checks each one against its "
    "sources and keeps, merges or drops it;",
)
BL_TEXTS = (
    """one read-only retro critic keeps, merges
or drops each one, dropping by default;
""",
    """one read-only retro critic checks each
against the sources and keeps, merges
or drops it, dropping by default;
""",
)

apply(
    [
        (RD, *RD_GROW),
        (RD, RD_OLD_CRITIC, RD_NEW_CRITIC),
        (RD, RD_OLD_ISSUE, RD_NEW_ISSUE),
        (RD, *RD_DESC),
        (RDT, *RD_DESC),
        (RDT, *RD_TEXTS),
        (RDT, *RD_TEXTS_ISSUE),
    ]
    + [(LS, old, new) for old, new in LS_EDITS]
    + [(LS, *LS_DESC), (LST, *LS_DESC)]
    + [(LST, old, new) for old, new in LS_TEXTS]
    + [(BL, old, new) for old, new in BL_EDITS]
    + [(BL, *BL_DESC), (BLT, *BL_DESC), (BLT, *BL_TEXTS)]
)
