B = "src/session/bibScan.ts"
H = "src/session/features/hostRequests.ts"
S = "session/paletteReq.requirements.test"
BREAKS = [
    ("108S1 order", B, "if (documentPath !== undefined) await search(path.dirname(documentPath));\n    const folder = documentPath !== undefined ? services.workspace.folderOf(documentPath) : undefined;\n    if (folder) await search(folder.path);", "const folder = documentPath !== undefined ? services.workspace.folderOf(documentPath) : undefined;\n    if (folder) await search(folder.path);\n    if (documentPath !== undefined) await search(path.dirname(documentPath));", [S]),
    ("108S6 thrown value", H, "truncated: scan.truncated,\n      });\n    }, (error: unknown) => {\n      this.postHostResult(preview, message, { ok: false, reason: error instanceof Error ? error.message : String(error) });", "truncated: scan.truncated,\n      });\n    }, (error: unknown) => {\n      this.postHostResult(preview, message, { ok: false, reason: (error as Error).message });", [S]),
]
