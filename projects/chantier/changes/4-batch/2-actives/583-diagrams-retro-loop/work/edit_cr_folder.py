from replace import apply

SVG = "cr-folder-lifecycle.svg"
TXT = "cr-folder-lifecycle-texts.md"

OLD_SRC = "the chat, a Markdown file, or QA and retro findings) is converted"
NEW_SRC = (
    "the chat, a Markdown file, QA findings, or the retro points a read-only retro critic kept, filed on "
    "your word) is converted"
)

apply(
    [
        (SVG, OLD_SRC.replace("is converted", "is converted"), NEW_SRC),
        (
            SVG,
            '<rect x="40" y="150" width="200" height="278" rx="12" fill="#fef2f2"',
            '<rect x="40" y="150" width="200" height="316" rx="12" fill="#fef2f2"',
        ),
        (SVG, ">📝 QA / Retro findings</text>", ">📝 QA findings</text>"),
        (
            SVG,
            '  <text x="140" y="414" font-size="12.5" fill="#b91c1c" text-anchor="middle">the request, any source</text>\n',
            '  <rect x="56" y="406" width="168" height="40" rx="8" fill="#e0e7ff" stroke="#1e3a8a" stroke-width="1.5"/>\n'
            '  <text x="140" y="423" font-size="13.5" font-weight="600" fill="#0f172a" text-anchor="middle">🔬 kept retro points</text>\n'
            '  <text x="140" y="440" font-size="12" fill="#1e3a8a" text-anchor="middle">filed on your word</text>\n'
            '  <text x="140" y="460" font-size="12.5" fill="#b91c1c" text-anchor="middle">the request, any source</text>\n',
        ),
        (SVG, ">merged, named by the merge time · batches/batch-NN.json, .md</text>", ">merged, named by the merge time</text>"),
        (
            SVG,
            '<rect x="1040" y="1012" width="290" height="96" rx="10"',
            '<rect x="1040" y="1012" width="290" height="114" rx="10"',
        ),
        (
            SVG,
            '    <text x="1054" y="1102">  in the CR\'s PR (no work/, no logs)</text>\n',
            '    <text x="1054" y="1102">  in the CR\'s PR (no work/, no logs)</text>\n'
            '    <text x="1054" y="1119">· batches/batch-NN.json, .md: the batch\'s record</text>\n',
        ),
        (TXT, OLD_SRC, NEW_SRC),
        (TXT, "📝 QA / Retro findings\n", "📝 QA findings\n🔬 kept retro points\nfiled on your word\n"),
        (TXT, "merged, named by the merge time · batches/batch-NN.json, .md\n", "merged, named by the merge time\n"),
        (
            TXT,
            "  in the CR's PR (no work/, no logs)\n",
            "  in the CR's PR (no work/, no logs)\n· batches/batch-NN.json, .md: the batch's record\n",
        ),
    ]
)
