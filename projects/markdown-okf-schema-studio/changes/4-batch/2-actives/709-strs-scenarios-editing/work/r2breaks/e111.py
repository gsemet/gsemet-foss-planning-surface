M = "src/page/modules/pasteImage.ts"
B = "src/page/features/blockSourceEditor.ts"
T = ["page/paletteReq.requirements.test.js", "page/modules/paletteReq.requirements.test.js", "page/modules/pasteImage.test.js", "page/runtimePaletteActions.test.js"]
BREAKS = [
    ("111-s1 type not sent", M, 'const mime = String(file.type || "");', 'const mime = "image/png";', T),
    ("111-s1 live selection", B, "imageParagraphEdit(textarea.value, start, end, name)", "imageParagraphEdit(textarea.value, textarea.selectionStart, textarea.selectionEnd, name)", T),
    ("111-s1 not autosaved", B, "resizeTextarea();\n            blockEditor.autosaveBlockEdit();\n          });\n        },\n      })) return;", "resizeTextarea();\n          });\n        },\n      })) return;", T),
    ("111-s1 status not restored", M, "hooks.restoreStatus();", "", T),
    ("111-s2 text does not win", M, 'if (typeof text === "string" && text !== "") return false;', "", T),
    ("111-s2 svg accepted", M, '"image/webp"];', '"image/webp", "image/svg+xml"];', T),
    ("111-s2 last file wins", M, "if (file) break;", "", T),
    ("111-s2 large limit", M, "10 * 1024 * 1024;", "12 * 1024 * 1024;", T),
    ("111-s2 small limit", M, "10 * 1024 * 1024;", "1024 * 1024 - 1;", T),
    ("111-s3 reader failure silent", M, 'if (hooks.isCurrent()) hooks.status("The image could not be read.");\n      };', "};", T),
    ("111-s3 reader failure on closed", M, 'if (hooks.isCurrent()) hooks.status("The image could not be read.");\n      };', 'hooks.status("The image could not be read.");\n      };', T),
    ("111-s3 closed gets answer", M, "if (!hooks.isCurrent()) return;\n          if (result", "if (result", T),
    ("111-s3 reason dropped", M, 'typeof (result && result.reason) === "string" ? String(result.reason) : "The image was not saved."', '"The image was not saved."', T),
    ("111-s3 no default reason", M, ': "The image was not saved."', ': "undefined"', T),
    ("111-s4 tabs kept", M, ' || value[from - 1] === "\\t"', "", T),
    ("111-s4 doubled blank", M, "/\\n[ \\t]*\\n$/u.test(before)", "false", T),
    ("111-s4 no lead", M, ': before.endsWith("\\n") ? "\\n" : "\\n\\n";', ': before.endsWith("\\n") ? "\\n" : "\\n";', T),
    ("111-s5 name not selected", M, "selectionEnd: at + name.length,", "selectionEnd: at,", T),
    ("111-s5 no clamp", M, "Math.max(0, Math.min(start, length))", "start", T),
]
