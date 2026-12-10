from replace import apply

SVG = "batch-lifecycle.svg"
TXT = "batch-lifecycle-texts.md"

OLD_DESC = "the batch's STATUS.md is its exit report; the Completion report goes to you."
NEW_DESC = (
    "the batch's STATUS.md is its exit report; the Completion report goes to you. At the pause the steering "
    "session (the Foreman, or the Chief of Staff in direct mode) drafts the retro points, and one read-only "
    "retro critic, which drops by default, keeps, merges or drops each one; the Chief of Staff offers only the "
    "kept points with the Completion report, before any close, and nothing is filed without your word."
)

BOX = """  <!-- Retro at the pause -->
  <path d="M832,620 V740" stroke="#1e3a8a" stroke-width="1.8" stroke-dasharray="5 3" fill="none" marker-end="url(#arrow)"/>
  <rect x="546" y="744" width="318" height="120" rx="10" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="562" y="766" font-size="14" font-weight="700" fill="#1e3a8a">🔬 retro, at the pause</text>
  <g font-size="12.5" fill="#0f172a">
    <text x="562" y="787">the steering session drafts the points;</text>
    <text x="562" y="804">one read-only retro critic keeps, merges</text>
    <text x="562" y="821">or drops each one, dropping by default;</text>
    <text x="562" y="838">🤵 offers the kept ones with the report,</text>
    <text x="562" y="855">before any close; filed only on your word</text>
  </g>

  <!-- Hold is not a state -->
"""

apply(
    [
        (SVG, OLD_DESC, NEW_DESC),
        (SVG, '<text x="468" y="430">✅ every CR merged</text>', '<text x="468" y="430">✅ every CR merged,</text>'),
        (SVG, '<text x="468" y="447">or cancelled</text>', '<text x="468" y="447">cancelled or abandoned</text>'),
        (SVG, '<text x="710" y="531">Completion report to you</text>', '<text x="710" y="531">Completion report and retro to you</text>'),
        (SVG, "  <!-- Hold is not a state -->\n", BOX),
        (TXT, OLD_DESC, NEW_DESC),
        (TXT, "✅ every CR merged\nor cancelled\n", "✅ every CR merged,\ncancelled or abandoned\n"),
        (TXT, "Completion report to you\n", "Completion report and retro to you\n"),
        (
            TXT,
            "## Paused to running\n",
            "## Retro at the pause\n\n```md\n## 🔬 retro, at the pause\n\n"
            "the steering session drafts the points;\n"
            "one read-only retro critic keeps, merges\n"
            "or drops each one, dropping by default;\n"
            "🤵 offers the kept ones with the report,\n"
            "before any close; filed only on your word\n```\n\n## Paused to running\n",
        ),
    ]
)
