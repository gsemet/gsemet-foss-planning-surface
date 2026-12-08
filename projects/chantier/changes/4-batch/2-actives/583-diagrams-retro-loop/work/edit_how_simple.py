from replace import apply

F = "how-chantier-works-simple-foreman"
D = "how-chantier-works-simple-direct"


def box(x: int, starter: str, width: int = 126) -> str:
    cx = x + width // 2
    return (
        f'  <rect x="{x}" y="386" width="{width}" height="90" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>\n'
        f'  <text x="{cx}" y="404" font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle">🔬 Retro critic</text>\n'
        '  <g font-size="12" fill="#475569" text-anchor="middle">'
        f'<text x="{cx}" y="421">read-only: checks</text>'
        f'<text x="{cx}" y="436">the retro\'s points,</text>'
        f'<text x="{cx}" y="451">drops by default;</text>'
        f'<text x="{cx}" y="468" font-weight="700">{starter}</text></g>\n'
    )


F_DESC_OLD = "both the CR driver and the stack driver can run the conflict resolver. An optional Griller"
F_DESC_NEW = (
    "both the CR driver and the stack driver can run the conflict resolver. At a batch's pause the Foreman starts a "
    "read-only retro critic, which checks the retro's points and drops by default. The Foreman runs the model "
    "configured for it, Sonnet 5.5 by default at effort medium (Copilot takes no effort). An optional Griller"
)
D_DESC_OLD = "both the CR driver and the stack driver can run the conflict resolver. While a batch runs"
D_DESC_NEW = (
    "both the CR driver and the stack driver can run the conflict resolver. At a batch's pause the Chief of Staff "
    "starts a read-only retro critic, which checks the retro's points and drops by default. While a batch runs"
)

FOREMAN_OLD = """  <text x="610" y="425" font-size="22" font-weight="700" fill="#ffffff" text-anchor="middle">👷 Foreman</text>
  <text x="610" y="453" font-size="15" fill="#ffedd5" text-anchor="middle">one session per batch of changes · orchestrates</text>
"""
FOREMAN_NEW = """  <text x="610" y="413" font-size="22" font-weight="700" fill="#ffffff" text-anchor="middle">👷 Foreman</text>
  <text x="610" y="434" font-size="15" fill="#ffedd5" text-anchor="middle">one session per batch of changes · orchestrates</text>
  <g font-size="12.5" font-weight="700" fill="#ffffff" text-anchor="middle">
    <text x="610" y="453">its configured model: Sonnet 5.5 by default,</text>
    <text x="610" y="469">effort medium (Copilot: no effort)</text>
  </g>
"""

apply(
    [
        (f"{F}.svg", F_DESC_OLD, F_DESC_NEW),
        (f"{F}-texts.md", F_DESC_OLD, F_DESC_NEW),
        (f"{F}.svg", FOREMAN_OLD, FOREMAN_NEW),
        (
            f"{F}.svg",
            "  <!-- Drivers: from the Foreman -->\n",
            "  <!-- Retro critic: the Foreman starts it -->\n"
            '  <line x1="832" y1="431" x2="844" y2="431" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>\n'
            + box(846, "the Foreman starts it")
            + "\n  <!-- Drivers: from the Foreman -->\n",
        ),
        (
            f"{F}-texts.md",
            "one session per batch of changes · orchestrates\nForeman mode\n```\n",
            "one session per batch of changes · orchestrates\nits configured model: Sonnet 5.5 by default,\n"
            "effort medium (Copilot: no effort)\nForeman mode\n```\n\n## Retro critic\n\n```md\n🔬 Retro critic\n"
            "read-only: checks\nthe retro's points,\ndrops by default;\nthe Foreman starts it\n```\n",
        ),
        (f"{D}.svg", D_DESC_OLD, D_DESC_NEW),
        (f"{D}-texts.md", D_DESC_OLD, D_DESC_NEW),
        (
            f"{D}.svg",
            "  <!-- Direct mode: the Chief of Staff starts the Drivers itself -->\n",
            "  <!-- Retro critic: the Chief of Staff starts it -->\n"
            '  <path d="M780,230 V382" stroke="#334155" stroke-width="1.6" fill="none" marker-end="url(#arrow)"/>\n'
            + box(690, "the Chief of Staff starts it", 180)
            + "\n  <!-- Direct mode: the Chief of Staff starts the Drivers itself -->\n",
        ),
        (
            f"{D}-texts.md",
            "starts the Drivers itself\n```\n",
            "starts the Drivers itself\n```\n\n## Retro critic\n\n```md\n🔬 Retro critic\nread-only: checks\n"
            "the retro's points,\ndrops by default;\nthe Chief of Staff starts it\n```\n",
        ),
    ]
)
