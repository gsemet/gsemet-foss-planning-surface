from replace import apply

SVG = "how-chantier-works.svg"
TXT = "how-chantier-works-texts.md"

# Description (the SVG's <desc> and the first paragraph of the texts file).
DESC_EDITS = [
    (
        "not recommended in a remote session, the conversation with the Chief of Staff stays fully dynamic and "
        "natural.",
        "not recommended in a remote session, the conversation with the Chief of Staff stays fully dynamic and "
        "natural; the Foreman runs the model configured for it, Sonnet 5.5 by default at effort medium (Copilot "
        "takes no effort).",
    ),
    (
        "Verifier, which runs it at the pushed head, and Debugger.",
        "Verifier, which runs it at the pushed head, and Debugger; both the CR driver and the stack driver can run "
        "the conflict resolver. At a batch's pause the steering session starts a read-only retro critic, which "
        "checks the retro's points and drops by default. When a stack is ready to merge, the Chief of Staff offers "
        "a demo and, on your yes, starts a demo explorer, which writes it.",
    ),
    (
        "Foreman mode runs in Claude Desktop or a Copilot SDK host; direct mode in any Claude Code entry point or "
        "a Copilot agent session.",
        "Foreman mode runs in Claude Desktop, a Copilot SDK host or T3 Code; direct mode in any Claude Code entry "
        "point, a Copilot agent session or a T3 Code thread.",
    ),
]

HELPERS = """  <!-- Demo explorer: the Chief of Staff's, on your yes -->
  <path d="M690,228 V262 H718" stroke="#334155" stroke-width="1.6" fill="none" marker-end="url(#arrow)"/>
  <rect x="722" y="236" width="126" height="104" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>
  <text x="730" y="256" font-size="13.5" font-weight="700" fill="#0f172a">🎬 Demo explorer</text>
  <g font-size="12" fill="#475569"><text x="730" y="274">writes the demo of</text><text x="730" y="289">a stack ready to</text><text x="730" y="304">merge · started by</text><text x="730" y="319">the Chief of Staff,</text><text x="730" y="334">on your yes</text></g>

  <!-- Retro critic: started by the steering session -->
  <line x1="915" y1="360" x2="915" y2="344" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="854" y="236" width="122" height="104" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>
  <text x="862" y="256" font-size="13.5" font-weight="700" fill="#0f172a">🔬 Retro critic</text>
  <g font-size="12" fill="#475569"><text x="862" y="274">read-only · checks</text><text x="862" y="289">the retro's points,</text><text x="862" y="304">drops by default ·</text><text x="862" y="319">started by the</text><text x="862" y="334">steering session</text></g>

  <!-- Chief of Staff ⇄ Foreman half: orders and asks -->
"""

WORKERS_OLD_BUS = """    <line x1="150" y1="558" x2="900" y2="558"/>
  </g>
  <g stroke="#334155" stroke-width="1.5" fill="none" marker-end="url(#arrow)">
    <line x1="150" y1="558" x2="150" y2="570"/>
    <line x1="300" y1="558" x2="300" y2="570"/>
    <line x1="450" y1="558" x2="450" y2="570"/>
    <line x1="600" y1="558" x2="600" y2="570"/>
    <line x1="750" y1="558" x2="750" y2="570"/>
    <line x1="900" y1="558" x2="900" y2="570"/>
  </g>
"""
WORKERS_NEW_BUS = """    <line x1="140" y1="558" x2="788" y2="558"/>
  </g>
  <g stroke="#334155" stroke-width="1.5" fill="none" marker-end="url(#arrow)">
    <line x1="140" y1="558" x2="140" y2="572"/>
    <line x1="268" y1="558" x2="268" y2="572"/>
    <line x1="396" y1="558" x2="396" y2="572"/>
    <line x1="524" y1="558" x2="524" y2="572"/>
    <line x1="652" y1="558" x2="652" y2="572"/>
    <line x1="780" y1="558" x2="780" y2="572"/>
    <line x1="888" y1="558" x2="888" y2="572"/>
    <!-- The CR driver and the stack driver start the conflict resolver -->
    <path d="M385,524 V540 H928 V572"/>
  </g>
  <line x1="788" y1="558" x2="888" y2="558" stroke="#334155" stroke-width="1.5"/>
"""

WORKERS_OLD = """    <rect x="80" y="574" width="140" height="74" rx="9" fill="#e0e7ff"/><text x="150" y="616">🔦 Investigator</text>
    <rect x="230" y="574" width="140" height="74" rx="9" fill="#e0e7ff"/><text x="300" y="616">🔨 Coder</text>
    <rect x="380" y="574" width="140" height="74" rx="9" fill="#e0e7ff"/><text x="450" y="600">📏 Inspector</text><g font-size="12" font-weight="500" fill="#475569"><text x="450" y="621">reads the diff,</text><text x="450" y="637">before the commit</text></g>
    <rect x="530" y="574" width="140" height="74" rx="9" fill="#e0e7ff"/><text x="600" y="600">✅ Verifier</text><g font-size="12" font-weight="500" fill="#475569"><text x="600" y="621">runs it, at the</text><text x="600" y="637">pushed head</text></g>
    <rect x="680" y="574" width="140" height="74" rx="9" fill="#e0e7ff"/><text x="750" y="616">🔧 Debugger</text>
    <rect x="830" y="574" width="140" height="74" rx="9" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.5" stroke-dasharray="5 3"/><text x="900" y="616">➕ your agents</text>
"""
WORKERS_NEW = """    <rect x="80" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="140" y="616">🔦 Investigator</text>
    <rect x="208" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="268" y="616">🔨 Coder</text>
    <rect x="336" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="396" y="600">📏 Inspector</text><g font-size="12" font-weight="500" fill="#475569"><text x="396" y="621">reads the diff,</text><text x="396" y="637">before the commit</text></g>
    <rect x="464" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="524" y="600">✅ Verifier</text><g font-size="12" font-weight="500" fill="#475569"><text x="524" y="621">runs it, at the</text><text x="524" y="637">pushed head</text></g>
    <rect x="592" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="652" y="616">🔧 Debugger</text>
    <rect x="720" y="574" width="120" height="74" rx="9" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.5" stroke-dasharray="5 3"/><text x="780" y="616">➕ your agents</text>
    <rect x="848" y="574" width="120" height="74" rx="9" fill="#e0e7ff"/><text x="908" y="607">⛓️ Conflict</text><text x="908" y="625">resolver</text>
"""

AGENTS_OLD = """  <rect x="1000" y="668" width="280" height="146" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="1020" y="698" font-size="17.5" font-weight="700" fill="#0f172a">Coding Agents</text>
  <text x="1020" y="722" font-size="13" font-weight="700" fill="#c2410c">👷 Foreman mode</text>
  <text x="1020" y="741" font-size="14.5" fill="#334155">Claude Desktop · Copilot SDK host</text>
  <text x="1020" y="765" font-size="13" font-weight="700" fill="#1e3a8a">🤵 direct mode</text>
  <text x="1020" y="784" font-size="14.5" fill="#334155">any Claude Code entry point ·</text>
  <text x="1020" y="802" font-size="14.5" fill="#334155">Copilot agent session</text>
"""
AGENTS_NEW = """  <rect x="1000" y="668" width="280" height="164" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="1020" y="696" font-size="17.5" font-weight="700" fill="#0f172a">Coding Agents</text>
  <text x="1020" y="719" font-size="13" font-weight="700" fill="#c2410c">👷 Foreman mode</text>
  <text x="1020" y="737" font-size="14.5" fill="#334155">Claude Desktop · T3 Code ·</text>
  <text x="1020" y="755" font-size="14.5" fill="#334155">Copilot SDK host</text>
  <text x="1020" y="780" font-size="13" font-weight="700" fill="#1e3a8a">🤵 direct mode</text>
  <text x="1020" y="798" font-size="14.5" fill="#334155">any Claude Code entry point ·</text>
  <text x="1020" y="816" font-size="14.5" fill="#334155">Copilot agent session · T3 Code</text>
"""

FOREMAN_OLD = """    <text x="248" y="448">a nested session · one per batch</text>
    <text x="248" y="468">fully dynamic, natural talk with the Chief of Staff</text>
    <text x="248" y="488">not recommended in remote</text>
"""
FOREMAN_NEW = """    <text x="248" y="440">a nested session · one per batch</text>
    <text x="248" y="455">fully dynamic, natural talk with the Chief of Staff</text>
    <text x="248" y="470">not recommended in remote</text>
    <text x="248" y="486" font-weight="700">its configured model: Sonnet 5.5 by default,</text>
    <text x="248" y="501" font-weight="700">effort medium (Copilot: no effort)</text>
"""

edits = [(SVG, old, new) for old, new in DESC_EDITS] + [(TXT, old, new) for old, new in DESC_EDITS]
edits += [
    (SVG, "/chantier:chief-of-staff · direct</text>", "/chantier:chief-of-staff · foreman or direct</text>"),
    (SVG, "  <!-- Chief of Staff ⇄ Foreman half: orders and asks -->\n", HELPERS),
    (SVG, FOREMAN_OLD, FOREMAN_NEW),
    (SVG, WORKERS_OLD_BUS, WORKERS_NEW_BUS),
    (SVG, WORKERS_OLD, WORKERS_NEW),
    (SVG, AGENTS_OLD, AGENTS_NEW),
    (TXT, "/chantier:chief-of-staff · direct\n", "/chantier:chief-of-staff · foreman or direct\n"),
    (
        TXT,
        "## Arrows Chief of Staff <-> Foreman mode\n",
        "## Demo explorer\n\n```md\n🎬 Demo explorer\nwrites the demo of\na stack ready to\nmerge · started by\n"
        "the Chief of Staff,\non your yes\n```\n\n## Retro critic\n\n```md\n🔬 Retro critic\nread-only · checks\n"
        "the retro's points,\ndrops by default ·\nstarted by the\nsteering session\n```\n\n"
        "## Arrows Chief of Staff <-> Foreman mode\n",
    ),
    (
        TXT,
        "not recommended in remote\n```\n",
        "not recommended in remote\nits configured model: Sonnet 5.5 by default,\n"
        "effort medium (Copilot: no effort)\n```\n",
    ),
    (TXT, "🔧 Debugger\n➕ your agents\n", "🔧 Debugger\n➕ your agents\n⛓️ Conflict resolver\n"),
    (
        TXT,
        "👷 Foreman mode\nClaude Desktop · Copilot SDK host\n🤵 direct mode\nany Claude Code entry point ·\n"
        "Copilot agent session\n",
        "👷 Foreman mode\nClaude Desktop · T3 Code ·\nCopilot SDK host\n🤵 direct mode\n"
        "any Claude Code entry point ·\nCopilot agent session · T3 Code\n",
    ),
]
apply(edits)
