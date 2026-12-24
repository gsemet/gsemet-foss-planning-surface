# CR-677: raw results of focus-run.cjs

- commit: 2ad92058611a341eb5c810e127b5763cb5f01bc6 (src/ untouched)
- Chromium: 160.0.8195.19 (headless, --disable-smooth-scrolling, window 800x600)
- script: evidence/focus-run.cjs

| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |
|---|---|---|---|---|---|---|---|
| radio: ArrowDown, next option above the window | features/checkboxes.ts:254 | span.myst-radio, above | 1600 -> 55 | yes | 55; reported | 1564 (55); features/checkboxes.ts:254 1600->55; pending 1, lost 36 px above; reported no [] (control yes) | yes |
