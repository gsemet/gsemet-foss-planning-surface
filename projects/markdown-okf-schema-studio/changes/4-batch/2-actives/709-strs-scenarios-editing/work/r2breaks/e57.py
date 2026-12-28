BREAKS = [
  ("included-not-atomic", "src/core/mapping/rawCopyKinds.ts",
   '|| hasAttribute(probe, "data-sphinx-preview-included");', ';', ["core/mapping/rawCopy.test.ts"]),
  ("math-not-atomic", "src/core/mapping/rawCopyKinds.ts",
   '|| ATOMIC_BLOCK_CLASSES.some((name) => probe.hasClass(name))', '|| ATOMIC_BLOCK_CLASSES.filter((name) => !name.includes("math")).some((name) => probe.hasClass(name))', ["core/mapping/rawCopy.test.ts"]),
]
