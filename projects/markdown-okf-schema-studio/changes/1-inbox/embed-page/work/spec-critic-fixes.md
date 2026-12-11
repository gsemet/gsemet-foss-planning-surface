# Spec-critic fixes (apply each, or say why not; never against 02-answers.md)

1. Section 3 asset table and index: add the render worker's text module (R1), and align section 5.
2. This part adds `out/embed/**` to `.vscodeignore`, with a check on the shipped file (R8).
3. Evidence 6: the new build script goes into `scripts/visual-scope-paths.txt`, and the known builds of `test/build/visualScope.test.ts` are updated.
4. Section 3, licences: write next to each asset module the list of npm packages it bundles (from its metafile), part 4's input for the notices.
5. Section 5: say the proof of "no eval" is the CSP at run time (Evidence 1 and 2) and that the asset text may hold those tokens.
6. Extend inline mode to the status pages (`buildStatusWebviewHtml`), with a unit test.
7. Section 2: inline mode is tested before the `bundleUri === undefined` branch; that branch stays.
8. Section 4: drop "an embedding application that wants to override a token".
9. Evidence 5: reword to "the VS Code page HTML holds no placeholder and no page-state element, and existing page HTML tests pass unchanged".
10. Evidence 4: limit the "no URL" assertion to bundle assets (document images and links stay).
11. The StRS question is settled (R6).
