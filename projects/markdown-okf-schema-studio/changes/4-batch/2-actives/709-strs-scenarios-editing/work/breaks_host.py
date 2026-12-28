BREAKS = [
    ("032-S9 the new document is not rendered after the switch", "src/session/previewManager.ts",
     'fireAndForget(this.host.logger, this.rendering.refreshPreviewDocument(session, document), "refreshPreviewDocument");\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-WORK-023',
     '}\n\n  // @implements_req SwRS-MDOKFSTUDIO-WORK-023',
     ["host/previewTiming.test.ts"]),
]
