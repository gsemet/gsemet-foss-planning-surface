PI = "src/page/modules/pasteImage.ts"
PH = "src/page/modules/pasteHtml.ts"
BSE = "src/page/features/blockSourceEditor.ts"
T = ["page/paletteReq.requirements.test"]
BREAKS = [
    ("111S1 live selection", PI, "hooks.insert(result.fileName, start, end);",
     "hooks.insert(result.fileName, textarea.selectionStart, textarea.selectionEnd);", T),
    ("111S1 status not restored", PI, "hooks.restoreStatus();\n          } else", "\n          } else", T),
    ("111S2 last file sent", PI, "if (file) break;", "if (!file) continue;", T),
    ("111S2 limit 512K", PI, "const MAX_BYTES = 10 * 1024 * 1024;", "const MAX_BYTES = 512 * 1024;", T),
    ("112S4 no fallback", PH, 'const text = markdown !== "" ? markdown : fallback;', "const text = markdown;", T),
    ("112S4 gone editor", PH, "if (!hooks.isCurrent()) return;\n        const markdown", "const markdown", T),
    ("112S4 no clamp", BSE, "const from = Math.min(start, length);\n          const to = Math.max(from, Math.min(end, length));",
     "const from = start;\n          const to = end;\n          void length;", T),
    ("112S2 reason", "src/session/features/hostRequests.ts",
     "markdown: htmlToMarkdown(String(message.html)) });\n    } catch (error) {\n      this.postHostResult(preview, message, { ok: false, reason: error instanceof Error ? error.message : String(error) });",
     "markdown: htmlToMarkdown(String(message.html)) });\n    } catch (error) {\n      this.postHostResult(preview, message, { ok: false, reason: String(error) });",
     ["session/paletteReq.requirements.test"]),
]
