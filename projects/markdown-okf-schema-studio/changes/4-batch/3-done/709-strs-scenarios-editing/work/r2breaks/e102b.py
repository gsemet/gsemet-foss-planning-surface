S = ["session/paletteReq.requirements.test.js"]
H = "src/session/features/hostRequests.ts"
BREAKS = [
    ("102-s3-cancel-answer", H, 'this.postHostResult(preview, message, { ok: true, cancelled: true });\n        return;\n      }\n      const reference',
     'this.postHostResult(preview, message, { ok: true });\n        return;\n      }\n      const reference', S),
]
