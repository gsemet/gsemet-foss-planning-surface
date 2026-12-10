from replace import apply

SVG = "release-driver.svg"
TXT = "release-driver-texts.md"

OLD_DESC = (
    "A loop arrow goes from the archive back to the intake: the retro and the owner's remarks become "
    "process CRs, in the example two process pull requests the same day."
)
NEW_DESC = (
    "A loop arrow goes from the archive back to the intake. Today the retro's points on that arrow pass two "
    "steps, which were not part of the example: at the batch's pause the release's retro.md points join the "
    "batch's points and a read-only retro critic keeps, merges or drops each one, dropping by default; then the "
    "owner is offered the kept points only, and nothing is filed without the owner's word, a chantier point "
    "becoming a GitHub issue. The owner's own remarks go to the intake without the critic. In the example the "
    "retro and the owner's remarks became process CRs, two process pull requests the same day."
)

BOXES = """  <path d="M1694,676.0 H1797 V650" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="568" width="150" height="80" rx="9" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="1797" y="587" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">🔬 retro critic</text>
  <text x="1797" y="604" font-size="13" fill="#0f172a" text-anchor="middle">at the pause: keep,</text>
  <text x="1797" y="621" font-size="13" fill="#0f172a" text-anchor="middle">merge or drop,</text>
  <text x="1797" y="638" font-size="13" fill="#0f172a" text-anchor="middle">drops by default</text>
  <path d="M1797,568 V540" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="482" width="150" height="56" rx="9" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
  <text x="1797" y="505" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">👤 owner's word</text>
  <text x="1797" y="524" font-size="13" fill="#166534" text-anchor="middle">on the kept points only</text>
  <path d="M1797,482 V466 H1696" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>
  <rect x="1722" y="396" width="150" height="48" rx="9" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
  <text x="1797" y="416" font-size="14" font-weight="700" fill="#166534" text-anchor="middle">👤 owner remarks</text>
  <text x="1797" y="434" font-size="13" fill="#166534" text-anchor="middle">no retro critic</text>
  <path d="M1722,420 H1696" fill="none" stroke="#16a34a" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="1797" y="700" font-size="13" fill="#b91c1c" text-anchor="middle">a chantier point:</text>
  <text x="1797" y="716" font-size="13" fill="#b91c1c" text-anchor="middle">a GitHub issue</text>
  <text x="1797" y="744" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">the retro loop today,</text>
  <text x="1797" y="760" font-size="13" font-style="italic" fill="#475569" text-anchor="middle">not in the example</text>
"""

apply(
    [
        (SVG, 'viewBox="0 0 1720 1308" width="1720"', 'viewBox="0 0 1884 1308" width="1884"'),
        (SVG, OLD_DESC, NEW_DESC),
        (
            SVG,
            '  <text x="1142" y="111" font-size="14" fill="#0f172a">not needed in the example</text>\n',
            '  <text x="1142" y="111" font-size="14" fill="#0f172a">not needed in the example</text>\n'
            '  <rect x="1352" y="98" width="22" height="16" rx="4" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>\n'
            '  <text x="1384" y="111" font-size="14" fill="#0f172a">🔬 retro critic</text>\n',
        ),
        (
            SVG,
            '  <path d="M1694,676.0 H1708 V448 H1696" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#arrow-red)"/>\n',
            BOXES,
        ),
        (TXT, OLD_DESC, NEW_DESC),
        (TXT, "CI · forge\nowner touchpoint\nCI run\nnot needed in the example\n", "CI · forge\nowner touchpoint\nCI run\nnot needed in the example\n🔬 retro critic\n"),
        (
            TXT,
            "(in the example: two\nprocess PRs the same day)\n",
            "(in the example: two\nprocess PRs the same day)\n"
            "🔬 retro critic\nat the pause: keep,\nmerge or drop,\ndrops by default\n"
            "👤 owner's word\non the kept points only\n"
            "👤 owner remarks\nno retro critic\n"
            "a chantier point:\na GitHub issue\n"
            "the retro loop today,\nnot in the example\n",
        ),
    ]
)
