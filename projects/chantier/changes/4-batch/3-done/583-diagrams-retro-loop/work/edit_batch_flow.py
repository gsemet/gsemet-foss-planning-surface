"""CR-583: batch-flow and batch-flow-server: the retro critic and the Debugger."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

RETRO = """  <!-- Retro critic: read-only, started by the steering session at the pause -->
  <rect x="456" y="266" width="176" height="52" rx="10" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="544" y="288" font-size="14.5" font-weight="700" fill="#1e3a8a" text-anchor="middle">🔬 Retro critic</text>
  <text x="544" y="307" font-size="12" fill="#1e3a8a" text-anchor="middle">checks the retro, at the pause</text>
  <line x1="548" y1="346" x2="548" y2="324" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>

  <!-- 01: You -> Chief of Staff -->"""

WORKERS_OLD = """    <rect x="1020" y="194" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="220">🔨 Coder</text>

    <rect x="1020" y="258" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="284">📏 Inspector</text>

    <rect x="1020" y="310" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="336">✅ Verifier</text>
"""

WORKERS_NEW = """    <rect x="1020" y="190" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="216">🔨 Coder</text>

    <rect x="1020" y="244" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="270">📏 Inspector</text>

    <rect x="1020" y="292" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="318">✅ Verifier</text>

    <rect x="1020" y="340" width="188" height="42" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
    <text x="1114" y="366">🔧 Debugger</text>
"""

PATHS_OLD = """    <path d="M916,196 C962,196 972,215 1014,215"/>
    <path d="M916,300 C962,300 972,279 1014,279"/>
    <path d="M916,312 C962,312 972,331 1014,331"/>
"""

PATHS_NEW = """    <path d="M916,196 C962,196 972,211 1014,211"/>
    <path d="M916,294 C962,294 972,265 1014,265"/>
    <path d="M916,306 C962,306 972,313 1014,313"/>
    <path d="M916,318 C962,318 972,361 1014,361"/>
"""

RETRO_SENTENCE = (
    " At the batch's pause the steering session starts a read-only retro critic, "
    "which checks the retro's points and drops by default."
)

edits = []
for name in ("batch-flow.svg", "batch-flow-server.svg"):
    edits += [
        (name, "  <!-- 01: You -> Chief of Staff -->", RETRO),
        (name, WORKERS_OLD, WORKERS_NEW),
        (name, PATHS_OLD, PATHS_NEW),
    ]

edits += [
    (
        "batch-flow.svg",
        '    <text x="428" y="112.5">Report / wake</text>\n',
        '    <text x="428" y="112.5">Report / wake</text>\n\n    <text x="536" y="112.5">🔬 Retro critic (read-only)</text>\n',
    ),
    (
        "batch-flow.svg",
        "(Investigator, Coder, Inspector, Verifier, Conflict resolver)",
        "(Investigator, Coder, Inspector, Verifier, Debugger, Conflict resolver)",
    ),
    (
        "batch-flow.svg",
        "who reports to you to merge the pull requests.</desc>",
        "who reports to you to merge the pull requests." + RETRO_SENTENCE + "</desc>",
    ),
    (
        "batch-flow-server.svg",
        '    <text x="692" y="112.5">Surface watcher / events</text>\n',
        '    <text x="692" y="112.5">Surface watcher / events</text>\n\n    <text x="880" y="112.5">🔬 Retro critic (read-only)</text>\n',
    ),
    (
        "batch-flow-server.svg",
        "CR Drivers and the Stack Driver run short-lived Workers;",
        "CR Drivers and the Stack Driver run short-lived Workers (Investigator, Coder, Inspector, Verifier, Debugger, Conflict resolver);",
    ),
    (
        "batch-flow-server.svg",
        "you merge the pull requests.</desc>",
        "you merge the pull requests." + RETRO_SENTENCE + "</desc>",
    ),
    # F: Drivers run no watcher and the server sends them nothing (AGENTS.md).
    (
        "batch-flow-server.svg",
        "A server stores events and routes states — CoS, Foreman, and Drivers watch events.</text>",
        "A server routes events and states: the CoS and the Foreman watch events; Drivers watch none.</text>",
    ),
    (
        "batch-flow-server.svg",
        "A server stores events and routes states — CoS, Foreman, and Drivers watch events.",
        "A server routes events and states: the Chief of Staff and the Foreman watch events; Drivers watch none.",
    ),
    (
        "batch-flow-server.svg",
        "and connects to CoS, Foreman, and Drivers through watchers and events.",
        "wakes the Chief of Staff and the Foreman through their watchers, and takes the Drivers' states and messages without sending them any.",
    ),
    (
        "batch-flow-server.svg",
        "<!-- Drivers <-> Surface server (states & events) -->",
        "<!-- Drivers -> Surface server (states & events) -->",
    ),
    (
        "batch-flow-server.svg",
        'stroke-linecap="round" marker-start="url(#arrow-violet)" marker-end="url(#arrow-violet)"/>',
        'stroke-linecap="round" marker-end="url(#arrow-violet)"/>',
    ),
]

if __name__ == "__main__":
    apply(edits)
