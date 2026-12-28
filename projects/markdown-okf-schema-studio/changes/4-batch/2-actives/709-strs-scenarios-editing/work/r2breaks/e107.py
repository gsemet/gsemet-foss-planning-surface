T = ["core/mapping/mystTargets.test.js", "session/paletteReq.requirements.test.js"]
M = "src/core/mapping/mystTargets.ts"
B = "src/session/bibScan.ts"
BREAKS = [
    ("107-s3 no skip of other labels", M, "while (next < lines.length && LABEL_LINE.test(lines[next])) next += 1;", "", T),
    ("107-s3 no collapse", M, 'const flat = text.replace(/\\s+/gu, " ").trim();', "const flat = text.trim();", T),
    ("107-s3 80 not clipped", M, "return flat.length > MAX_TITLE_LENGTH ?", "return flat.length > MAX_TITLE_LENGTH * 2 ?", T),
    ("108-s5 last file wins", M, "if (!byKey.has(entry.key)) byKey.set(entry.key, entry);", "byKey.set(entry.key, entry);", T),
    ("108-s4 code point order", M, '(a, b) => a.key.localeCompare(b.key, "en")', "(a, b) => (a.key < b.key ? -1 : 1)", T),
    ("108-s2 excluded folders", B, "**/_build/**,", "", T),
    ("108-s3 no timer abort", B, "const timer = setTimeout(() => cancellation.abort(), SCAN_TIMEOUT_MS);", "const timer = setTimeout(() => undefined, SCAN_TIMEOUT_MS);", T),
    ("108-s6 no detail", "src/session/features/hostRequests.ts", "...(item.title ? { detail: item.title } : {}) })),\n        truncated: scan.truncated", "})),\n        truncated: scan.truncated", T),
]
