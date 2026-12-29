BREAKS = [
  ("included-not-atomic", "src/core/mapping/rawCopyKinds.ts",
   '|| hasAttribute(probe, "data-sphinx-preview-included");', ';', ["core/mapping/rawCopy.test.ts"]),
  ("atomic-edge-not-whole", "src/core/mapping/rawCopy.ts",
   'if (atomic) return { kind: "placed", offset: side === "start" ? atomic.start : atomic.end, frames };', '', ["core/mapping/rawCopy.test.ts"]),
]
