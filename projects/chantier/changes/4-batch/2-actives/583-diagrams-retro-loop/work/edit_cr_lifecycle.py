from replace import apply

SVG = "cr-lifecycle.svg"
TXT = "cr-lifecycle-texts.md"

RETRO = """  <!-- ============ RETRO LOOP ============ -->
  <path d="M600,1387 V1450 H1470 V1492" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <rect x="852" y="1438" width="316" height="24" rx="12" fill="#c2410c"/><text x="1010" y="1454.5" font-size="12.5" font-weight="700" fill="#ffffff" text-anchor="middle">👷 Foreman drafts the points at each pause</text>
  <rect x="1370" y="1496" width="200" height="82" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>
  <text x="1470" y="1520" font-size="14.5" font-weight="700" fill="#0f172a" text-anchor="middle">📝 <tspan font-family="ui-monospace, Menlo, monospace" font-size="13">retro-points.md</tspan></text>
  <g font-size="12.5" fill="#475569" text-anchor="middle"><text x="1470" y="1541">the pause's draft points,</text><text x="1470" y="1558">the release's among them</text></g>
  <path d="M1370,1536 H1334" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <rect x="1100" y="1496" width="230" height="82" rx="10" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>
  <text x="1215" y="1517" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle">🔬 retro critic</text>
  <g font-size="12" fill="#475569" text-anchor="middle"><text x="1215" y="1536">read-only · keep, merge or drop</text><text x="1215" y="1552">drops by default, checks sources</text><text x="1215" y="1568">started by the steering session</text></g>
  <path d="M1100,1536 H1064" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <rect x="850" y="1496" width="210" height="82" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>
  <text x="955" y="1520" font-size="14.5" font-weight="700" fill="#0f172a" text-anchor="middle">📝 <tspan font-family="ui-monospace, Menlo, monospace" font-size="13">4-batch/retro.md</tspan></text>
  <g font-size="12.5" fill="#475569" text-anchor="middle"><text x="955" y="1541">the kept points only</text><text x="955" y="1558">dropped: <tspan font-family="ui-monospace, Menlo, monospace" font-size="11.5">retro-dropped.md</tspan></text></g>
  <path d="M850,1536 H814" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <rect x="590" y="1496" width="220" height="82" rx="10" fill="#1e3a8a"/>
  <text x="700" y="1517" font-size="14.5" font-weight="700" fill="#ffffff" text-anchor="middle">🤵 offers the kept points</text>
  <g font-size="12" fill="#dbeafe" text-anchor="middle"><text x="700" y="1536">with the Completion report,</text><text x="700" y="1552">before any close;</text><text x="700" y="1568">no ranking of its own</text></g>
  <path d="M590,1536 H554" stroke="#334155" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>
  <rect x="390" y="1496" width="160" height="82" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="470" y="1532" font-size="15" font-weight="700" fill="#14532d" text-anchor="middle">👤 your word</text>
  <text x="470" y="1551" font-size="12.5" fill="#166534" text-anchor="middle">on each point</text>
  <path d="M390,1522 H30 V400 H74" stroke="#b91c1c" stroke-width="1.8" fill="none" stroke-dasharray="6 4" marker-end="url(#arrow-red)"/>
  <rect x="146" y="1510" width="190" height="24" rx="12" fill="#b91c1c"/><text x="241" y="1526.5" font-size="12.5" font-weight="700" fill="#ffffff" text-anchor="middle">project point → 1-inbox/</text>
  <path d="M390,1566 H344" stroke="#b91c1c" stroke-width="1.8" fill="none" stroke-dasharray="6 4" marker-end="url(#arrow-red)"/>
  <rect x="110" y="1542" width="230" height="58" rx="10" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/>
  <text x="225" y="1561" font-size="13.5" font-weight="700" fill="#b91c1c" text-anchor="middle">🐙 chantier point: GitHub issue</text>
  <g font-size="12" fill="#475569" text-anchor="middle"><text x="225" y="1577">posted on your yes</text><text x="225" y="1592">(chantier itself: an inbox item)</text></g>
"""

apply([
    (SVG, 'viewBox="0 0 1720 1588" width="1720" height="1588"',
     'viewBox="0 0 1720 1752" width="1720" height="1752"'),
    (SVG, '<rect width="1720" height="1588" fill="#f8fafc"/>',
     '<rect width="1720" height="1752" fill="#f8fafc"/>'),
    (SVG, '  <g font-size="12.5" fill="#334155">\n    <rect x="76" y="103"',
     '  <g font-size="12.5" fill="#334155">\n'
     '    <rect x="943" y="80" width="22" height="16" rx="4" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/><text x="973" y="93">🔬 retro critic</text>\n'
     '    <rect x="76" y="103"'),
    (SVG, '<rect x="24" y="626" width="1672" height="830" rx="12" fill="#e2e8f0"/>',
     '<rect x="24" y="626" width="1672" height="992" rx="12" fill="#e2e8f0"/>'),
    (SVG, '<rect x="52" y="1322" width="1632" height="104" rx="10" fill="#f8fafc"/>',
     '<rect x="52" y="1322" width="1632" height="104" rx="10" fill="#f8fafc"/>\n'
     '  <rect x="52" y="1466" width="1632" height="142" rx="10" fill="#f8fafc"/>'),
    (SVG, '<text x="120" y="1378">PAUSE</text>',
     '<text x="120" y="1378">PAUSE</text>\n    <text x="130" y="1488">RETRO LOOP</text>'),
    (SVG, '📝 <tspan font-family="ui-monospace, Menlo, monospace">retro.md</tspan></text><text x="1470.0" y="1101.0" font-size="12.5" fill="#475569" text-anchor="middle">long-term fixes, each pause too<',
     '📝 <tspan font-family="ui-monospace, Menlo, monospace">work/retro.md</tspan></text><text x="1470.0" y="1101.0" font-size="12.5" fill="#475569" text-anchor="middle">the release\'s long-term fixes<'),
    (SVG, '    <path d="M1555,1086 H1618 V1446 H30 V400 H74" stroke="#b91c1c" stroke-width="1.8" fill="none" stroke-dasharray="6 4" marker-end="url(#arrow-red)"/>\n',
     '  <path d="M1555,1086 H1618 V1536 H1574" stroke="#b91c1c" stroke-width="1.8" fill="none" stroke-dasharray="6 4" marker-end="url(#arrow-red)"/>\n'),
    (SVG, '<text x="1618" y="1131" font-size="12">📝 recommendations</text><text x="1618" y="1147" font-size="12" font-weight="500" fill="#fee2e2">process improvement</text>',
     '<text x="1618" y="1131" font-size="12">📝 its points join</text><text x="1618" y="1147" font-size="12" font-weight="500" fill="#fee2e2">the pause\'s points</text>'),
    (SVG, '  <text x="24" y="1484" font-size="14"', RETRO + '  <text x="24" y="1646" font-size="14"'),
    (SVG, '<text x="1696" y="1484" font-size="14"', '<text x="1696" y="1646" font-size="14"'),
    (SVG, '<text x="24" y="1508" font-size="14"', '<text x="24" y="1670" font-size="14"'),
    # texts
    (TXT, "🔨 worker · ✍️ spec-writer · 🧐 spec critic\n⌨️",
     "🔨 worker · ✍️ spec-writer · 🧐 spec critic\n🔬 retro critic\n⌨️"),
    (TXT, "RELEASE\nPAUSE\n```", "RELEASE\nPAUSE\nRETRO LOOP\n```"),
    (TXT, "## 📝 retro.md\n\nlong-term fixes, each pause too", "## 📝 work/retro.md\n\nthe release's long-term fixes"),
    (TXT, "📝 recommendations\nprocess improvement", "📝 its points join\nthe pause's points"),
    (TXT, "## Footer\n",
     "## Retro loop\n\n"
     "```md\n👷 Foreman drafts the points at each pause\n```\n\n"
     "```md\n## 📝 retro-points.md\n\nthe pause's draft points,\nthe release's among them\n```\n\n"
     "```md\n## 🔬 retro critic\n\nread-only · keep, merge or drop\ndrops by default, checks sources\nstarted by the steering session\n```\n\n"
     "```md\n## 📝 4-batch/retro.md\n\nthe kept points only\ndropped: retro-dropped.md\n```\n\n"
     "```md\n## 🤵 offers the kept points\n\nwith the Completion report,\nbefore any close;\nno ranking of its own\n```\n\n"
     "```md\n## 👤 your word\n\non each point\n```\n\n"
     "```md\nproject point → 1-inbox/\n```\n\n"
     "```md\n🐙 chantier point: GitHub issue\nposted on your yes\n(chantier itself: an inbox item)\n```\n\n"
     "## Footer\n"),
])

# The long description: the same sentences in the SVG's <desc> and in the texts file.
SENTENCES = [
    ("writes retro.md, whose recommendations come back to the intake as a process-improvement CR, and hands back ready",
     "writes work/retro.md, the release's long-term fixes, whose points join those of the batch's next pause, and hands back ready"),
    ("the Foreman then writes the batch's retro in 4-batch/retro.md (each problem met with its long-term fix, one line each; a retro comes at each pause, not only at a release): the batch is paused",
     "the Foreman then drafts the retro points (each problem met with its long-term fix, one line each; a retro comes at each pause, not only at a release), the release's points among them; a retro critic (🔬), read-only, which the steering session starts, checks each point against its sources and answers keep, merge or drop, dropping by default; the kept points are appended to 4-batch/retro.md and the dropped ones are listed apart: the batch is paused"),
    ("who shows you the report and the cost. ",
     "who shows you the report and the cost, and with them offers you the kept retro points only, with no ranking of its own, before any close, the dropped list being given on request; only on your word is a project point filed in 1-inbox, and a chantier point posted as a GitHub issue on your yes (in chantier's own repository, an inbox item). "),
    ("So each part ends with findings or recommendations back in the intake: often several findings from QA, bugs from implementation, a process-improvement CR from release; from there the loop starts again.",
     "So work comes back to the intake: often several findings from QA, bugs from implementation, and the retro points of the pause and the release, through the retro critic and your word; from there the loop starts again."),
]
apply([(f, old, new) for f in (SVG, TXT) for old, new in SENTENCES])
