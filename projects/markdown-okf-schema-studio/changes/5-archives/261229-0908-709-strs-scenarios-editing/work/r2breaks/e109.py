H = "src/session/features/hostRequests.ts"
T = ["session/pasteImageWrite.test.js", "session/paletteReq.requirements.test.js"]
P = ["core/protocol/pageToHost.test.js"]
BREAKS = [
    ("109-s3 outside workspace accepted", H, '} else if (!host.workspace.folderOf(file.path)) {', '} else if (!host.workspace.folderOf(file.path) && file.path === "") {', T),
    ("109-s3 non-local accepted", H, "if (!file.local || !isImageFileName(file.path)) {", "if (!isImageFileName(file.path)) {", T),
    ("109-s2 cancelled silently", H, 'if (!file) {\n        this.postHostResult(preview, message, { ok: true, cancelled: true });\n        return;\n      }\n      if (!file.local', 'if (!file) {\n        this.postHostResult(preview, message, { ok: false, reason: "cancelled" });\n        return;\n      }\n      if (!file.local', T),
    ("110-s1 wrong folder names", H, "nextImageName(new Set(entries.map(([name]) => name)), extension)", "nextImageName(new Set(entries.map(([name]) => name.toLowerCase() === name ? name : \"\")), extension)", T),
    ("110-s2 overwrite", H, "{ overwrite: false });\n    placed = true;", "{ overwrite: true });\n    placed = true;", T),
    ("110-s2 six attempts", H, "const PASTE_NAME_ATTEMPTS = 5;", "const PASTE_NAME_ATTEMPTS = 6;", T),
    ("110-s2 retries other errors", H, "if (!taken || attempt >= PASTE_NAME_ATTEMPTS) throw error;", "if (attempt >= PASTE_NAME_ATTEMPTS) throw error;", T),
    ("110-s3 long suffix removed", H, "\\.[0-9a-z]{1,8}\\.partial$", "\\.[0-9a-z]{1,9}\\.partial$", T),
    ("110-s3 failed delete stops", H, "// The file vanished or cannot be removed: it is not in the way of the paste.", "throw new Error(\"cannot remove\");", T),
    ("110-s5 limit off by one", H, "if (bytes.length > MAX_PASTED_IMAGE_BYTES)", "if (bytes.length >= MAX_PASTED_IMAGE_BYTES)", T),
    ("110-s7 webp rejected", "src/core/protocol/pageToHost.ts", "&& isBase64(message.dataBase64),", "&& isBase64(message.dataBase64) && message.mime !== \"image/webp\",", P),
]
