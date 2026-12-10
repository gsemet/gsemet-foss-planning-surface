from replace import apply

apply([
    ("cr-lifecycle-simple.svg", '  <rect x="530" y="860" width="260"',
     '  <text x="36" y="897" font-size="12.5" fill="#b91c1c">a chantier point: a GitHub issue</text>\n'
     '  <rect x="530" y="860" width="260"'),
    ("cr-lifecycle-simple-texts.md", "on the kept points only\n```", "on the kept points only\na chantier point: a GitHub issue\n```"),
])
