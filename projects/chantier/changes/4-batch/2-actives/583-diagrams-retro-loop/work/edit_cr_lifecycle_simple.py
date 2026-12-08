from replace import apply

SVG = "cr-lifecycle-simple.svg"
TXT = "cr-lifecycle-simple-texts.md"

OLD_PATH = (
    '  <path d="M926,782 V828 H20 V247 H62" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none" marker-end="url(#arrow-red)"/>\n'
    '  <text x="936" y="810" font-size="13" fill="#b91c1c">retro</text>\n'
)
NEW_PATH = """  <path d="M715,828 H20 V247 H62" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none" marker-end="url(#arrow-red)"/>
  <path d="M189,828 H715" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none"/>
  <!-- The retro points: the critic first, then your word, then the intake -->
  <path d="M926,782 V880 H794" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none" marker-end="url(#arrow-red)"/>
  <path d="M530,880 H494" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none" marker-end="url(#arrow-red)"/>
  <path d="M300,880 H20 V828" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 4" fill="none"/>
  <rect x="530" y="860" width="260" height="40" rx="10" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>
  <text x="660" y="877" font-size="13.5" font-weight="700" fill="#0f172a" text-anchor="middle">🔬 retro critic · read-only</text>
  <text x="660" y="893" font-size="12" fill="#475569" text-anchor="middle">keep, merge or drop · drops by default</text>
  <rect x="300" y="860" width="190" height="40" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="1.8"/>
  <text x="395" y="877" font-size="13.5" font-weight="700" fill="#14532d" text-anchor="middle">👤 your word</text>
  <text x="395" y="893" font-size="12" fill="#166534" text-anchor="middle">on the kept points only</text>
  <g font-size="12.5" fill="#b91c1c"><text x="936" y="810">retro</text><text x="936" y="828">points:</text><text x="936" y="846">release and</text><text x="936" y="862">each pause</text></g>
"""

apply([
    (SVG, 'viewBox="0 0 1040 910" width="1040" height="910"', 'viewBox="0 0 1040 970" width="1040" height="970"'),
    (SVG, '<rect width="1040" height="910" fill="#f8fafc"/>', '<rect width="1040" height="970" fill="#f8fafc"/>'),
    (SVG, "👷 Foreman · 🚜 driver · 🔨 worker</text>", "👷 Foreman · 🚜 driver · 🔨 worker · 🔬 retro critic</text>"),
    (SVG, OLD_PATH, NEW_PATH),
    (SVG, '<text x="24" y="874" font-size="13.5"', '<text x="24" y="934" font-size="13.5"'),
    (SVG, '<text x="24" y="894" font-size="13.5"', '<text x="24" y="954" font-size="13.5"'),
    (TXT, "👷 Foreman · 🚜 driver · 🔨 worker\n```", "👷 Foreman · 🚜 driver · 🔨 worker · 🔬 retro critic\n```"),
    (TXT, "🐞 out-of-scope bug\nfindings\nretro\n📝 findings go back to the intake",
     "🐞 out-of-scope bug\nfindings\n📝 findings go back to the intake\nretro points: release and each pause\n"
     "🔬 retro critic · read-only\nkeep, merge or drop · drops by default\n👤 your word\non the kept points only"),
])

OLD = "Out-of-scope bugs, QA findings, the release retro and the retro of each pause (with your word) go back to the intake as findings."
NEW = ("Out-of-scope bugs and QA findings go back to the intake as findings. The retro points of each pause, "
       "the release's among them, take another way: a read-only retro critic (🔬) keeps, merges or drops each "
       "one, dropping by default, and only the kept points, on your word, go back to the intake (a point about "
       "chantier itself becomes a GitHub issue, posted on your yes).")
apply([(SVG, OLD, NEW), (TXT, OLD, NEW)])
