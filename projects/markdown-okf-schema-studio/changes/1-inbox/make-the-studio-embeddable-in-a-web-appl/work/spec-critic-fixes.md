# Spec-critic fixes (apply each, or say why not; never against 02-answers.md)

1. Thin entry before the first `createStudio` (R7); scenario 1 proves it.
2. KaTeX and highlighter in the worker (embed-Q18): reword the claim and scenario 2, report the worker size on its own line.
3. The worker text module comes from part 2 (R1).
4. The build check for `eval`/`new Function` covers only the package's own code; scenario 3 proves the engines.
5. Notices: from the metafiles of the engine and worker bundles (part 2's package lists) plus its copied licences; list the allowed non-JavaScript files.
6. Release-notes rule: applies only when the current version has no tag yet.
7. `.vscodeignore`: add `docs/embed/**` and `examples/**`; `out/embed/**` is part 2's (R8).
8. StRS settled (R6): this part moves or adds its acceptance to the sample scenarios; create SwRS only for its own behaviour and add `@tests_req` to those of parts 2 and 3.
9. Desktop: Chromium over http is the proof (embed-Q19); say so.
10. `serve.mjs` serves some fixtures over http without CORS for `url()` (expired = a URL that fails once); scenario 3 reads "no request other than img and media".
11. One smoke scenario under the Vite dev server (R7).
12. Say scenarios 4 to 8, 10 and 11 rerun part 3's assertions on the packed build under the CSP; "absent" for the edit button; copy and paste per R5.
13. Sample dependencies are installed by `just dev` and `just dev-ci`; its lock file joins update, audit and dependabot; add the three texts the finding names (CI rule 13, `AGENTS.md` target and job lists, the Windows `preflight` skip message).
14. Package name and no size maximum are settled (embed-Q20, R7).
15. Note the overlap with backlog item 544 (R10).
