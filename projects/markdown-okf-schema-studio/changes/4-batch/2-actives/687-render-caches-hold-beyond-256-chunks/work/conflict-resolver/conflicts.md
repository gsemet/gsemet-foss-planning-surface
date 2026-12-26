# CR-687 restack conflicts

- Rebase: done. ae90f3a4 (on 5d285785) replayed onto dd299b54 as fe4af875. Tree clean, not pushed.
- Fast gate: the rules name none. Run instead: `npm run compile` (passed) and `node scripts/node-test.mjs conflict` on 7 touched test files (69 pass, 0 fail).
- `requirements_log.py --check`: passed. `just requirements-ids-check origin/main`: passed. `just requirements-lint`: exit 0.
- Not run: `just check` (the launch note leaves the gate to the pull request CI; constitution section 4 asks for it before a push).

open: none

## requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-007.md, `implemented_in_files`

- Base side (98d52a9f) added `src/core/render/csharpGrammar.ts`; CR side added `src/core/render/boundedCache.ts`.
- Choice: both, in alphabetical order (`boundedCache.ts`, `csharpGrammar.ts`).

Merged by git without conflict, checked in the result:

- Same file: S13, `csharpGrammar.test.ts` and the removal of the C# known issue (base) stand with the new cache note and the two cache tests (CR).
- `src/core/render/highlight.ts`: the rewritten C# grammar import and its comment (base) stand with `startHighlightRender` and the cache comment (CR). No shared logic: the cache key is the language and the text.
- `requirements/tiers/log.md` (union): no dropped blank line, no repeated heading.
- `CHANGELOG.md`: both entries present.
