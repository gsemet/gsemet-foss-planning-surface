"""CR-583 round 2: layout only. The in-project dashed "starts" line leaves the Chief of Staff
box by its left side and runs in the margin, so it no longer crosses the two text lines."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

F = "planning-modes.svg"

apply(
    [
        (
            F,
            '<line x1="90" y1="232" x2="90" y2="320" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-orange)"/>\n'
            '  <text x="98" y="312" ',
            '<path d="M58,206 H50 V320" fill="none" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-orange)"/>\n'
            '  <text x="60" y="312" ',
        ),
    ]
)
