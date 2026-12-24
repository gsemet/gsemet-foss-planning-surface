# CR-677: raw results of focus-run.cjs

- commit: 2ad92058611a341eb5c810e127b5763cb5f01bc6 (src/ untouched)
- Chromium: 160.0.8195.19 (headless, --disable-smooth-scrolling, window 800x600)
- script: evidence/focus-run.cjs

| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |
|---|---|---|---|---|---|---|---|
| contents column, 500 px wide window: Escape with the focus on an entry of the rail | modules/tocColumn.ts:183 | div, inside | 900 -> 900 | no | 900; not scrolled |  |  |
