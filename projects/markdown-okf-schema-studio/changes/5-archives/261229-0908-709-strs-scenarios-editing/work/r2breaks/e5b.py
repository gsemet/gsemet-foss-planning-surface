PI = "src/page/features/pageInput.ts"
BREAKS = [
    ("005#S7 reading click opens", PI, "        if (state.editMode) {\n          event.preventDefault?.();\n          const eventTarget", "        if (state.editMode || !event.metaKey) {\n          event.preventDefault?.();\n          const eventTarget", ["page/blockReq.requirements.test.ts"]),
]
