M = "src/page/modules/pasteHtml.ts"
B = "src/page/features/blockSourceEditor.ts"
T = ["page/paletteReq.requirements.test.js", "page/runtimePaletteActions.test.js"]
P = ["core/protocol/pageToHost.test.js"]
BREAKS = [
    ("112-s1 live selection", B, "const from = Math.min(start, length);", "const from = textarea.selectionStart;", T),
    ("112-s1 answer selected", B, "selectionStart: from + text.length, selectionEnd: from + text.length,", "selectionStart: from, selectionEnd: from + text.length,", T),
    ("112-s1 not autosaved", B, "}, () => {\n            resizeTextarea();\n            blockEditor.autosaveBlockEdit();\n          });\n        },\n      });", "}, () => {\n            resizeTextarea();\n          });\n        },\n      });", T),
    ("112-s3 ctrl not plain", M, "(event.metaKey || event.ctrlKey)", "event.metaKey", T),
    ("112-s3 modifier clears", M, '!["Shift", "Meta", "Control", "Alt"].includes(String(event.key))', "true", T),
    ("112-s3 never cleared", M, "plainNext = false;\n      }\n    },", "}\n    },", T),
    ("112-s3 blank taken", M, 'html.trim() === ""', 'html === ""', T),
    ("112-s3 limit larger", M, "const MAX_HTML_LENGTH = 1_000_000;", "const MAX_HTML_LENGTH = 1_000_001;", T),
    ("112-s3 limit smaller", M, "const MAX_HTML_LENGTH = 1_000_000;", "const MAX_HTML_LENGTH = 999_999;", T),
    ("112-s5 edit id unbounded", "src/core/protocol/pageToHost.ts", 'isBoundedString(message.editId, MAX_EDIT_ID_LENGTH) && message.editId !== "";', 'message.editId !== "";', P),
    ("112-s5 html limit strict", "src/core/protocol/pageToHost.ts", "isBoundedString(message.html, MAX_PASTED_HTML_LENGTH)", "isBoundedString(message.html, MAX_PASTED_HTML_LENGTH - 1)", P),
]
