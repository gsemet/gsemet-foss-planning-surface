"""CR-583 round 2: surface-server: the server's own read of a batch's PRs while a client asks for
them (AGENTS.md, "one named exception, a batch's PRs"). The board's box grows by 28; what is below
it moves down as much."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

SVG = "surface-server.svg"
TEXTS = "surface-server-texts.md"
MONO = 'font-family="ui-monospace, Menlo, monospace"'

GROW = [
    (
        'viewBox="0 0 1240 1040" width="1240" height="1040"',
        'viewBox="0 0 1240 1068" width="1240" height="1068"',
    ),
    ('<rect width="1240" height="1040" fill="#f8fafc"/>', '<rect width="1240" height="1068" fill="#f8fafc"/>'),
    ('<rect x="300" y="110" width="640" height="728"', '<rect x="300" y="110" width="640" height="756"'),
    ('<rect x="320" y="152" width="600" height="100"', '<rect x="320" y="152" width="600" height="128"'),
]

OLD_BOARD_END = f"""    <text x="338" y="230">serves the record, the planning folder's files and the web client's files</text>
  </g>

  <rect x="320" y="266" """
NEW_BOARD_END = f"""    <text x="338" y="230">serves the record, the planning folder's files and the web client's files</text>
    <text x="338" y="248">while a client asks for a batch's PRs, it reads them itself, read-only, with your <tspan {MONO}>gh</tspan> or <tspan {MONO}>glab</tspan>:</text>
    <text x="338" y="265">at most every 10 s, while one is not done; a merge not yet recorded: a journal line</text>
  </g>

  <g transform="translate(0,28)">
  <rect x="320" y="266" """

OLD_ARROW = """  <line x1="282" y1="202" x2="318" y2="202" """
NEW_ARROW = """  </g>

  <line x1="282" y1="202" x2="318" y2="202" """

OLD_FORGE = """  <!-- The forge and the surface's git remote -->
"""
NEW_FORGE = """  <!-- The server's own read of a batch's PRs -->
  <path d="M994,448 H970 V248 H922" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <g font-size="11.5" fill="#475569">
    <text x="980" y="346">the board's read of a batch's PRs,</text>
    <text x="980" y="362">while a client asks for them</text>
  </g>

  <!-- The forge and the surface's git remote -->
  <g transform="translate(0,28)">
"""

OLD_END = """    <text x="320" y="1003">also written there: its Griller's work in one CR's folder, a logged-in client's command</text>
  </g>
</svg>"""
NEW_END = """    <text x="320" y="1003">also written there: its Griller's work in one CR's folder, a logged-in client's command</text>
  </g>
  </g>
</svg>"""

DESC = (
    "within 5 minutes of a change. For a holder of the private key",
    "within 5 minutes of a change. Apart from the hub, while a client asks for a batch's PRs "
    "(one read or a subscription), the server reads them on the forge itself, read-only, with "
    "your own gh or glab, at most once every 10 s per project and batch while a PR of the batch "
    "is not done, and appends a journal line for a merge the record does not hold. For a holder "
    "of the private key",
)

apply(
    [(SVG, old, new) for old, new in GROW]
    + [
        (SVG, OLD_BOARD_END, NEW_BOARD_END),
        (SVG, OLD_ARROW, NEW_ARROW),
        (SVG, OLD_FORGE, NEW_FORGE),
        (SVG, OLD_END, NEW_END),
        (SVG, *DESC),
        (TEXTS, *DESC),
    ]
)
