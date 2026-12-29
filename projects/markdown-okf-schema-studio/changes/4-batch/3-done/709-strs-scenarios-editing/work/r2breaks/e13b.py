B = "src/session/features/blockEdits.ts"
BREAKS = [
 ("no-render-after-final", B, "    if (refreshes && preview.document) {", "    if (refreshes && !preview.document) {", ["session/blockReq.requirements.test.ts"]),
]
