# Answers

## 2026-12-11, relevance check (Chief of Staff)

The owner, verbatim: "demandea. un sous agent opus de verifier si deep-analysis-review sera toujours d'actualité apres le rework de perf planifié. S'il reste au moins un element, le mettre a la suite." (have an Opus sub-agent check whether `deep-analysis-review` is still relevant after the planned performance rework; if at least one element remains, schedule it after it.)

Result: elements remain, so the item is scheduled after the performance rework. Its scope is only what follows; every other finding is fixed, obsolete or covered by the performance rework. Checked by reading `origin/main` at `170f3d3d`; nothing was run.

1. SEC-02 (rest): a trusted repository's `.vscode/settings.json` can turn on `useJar` and pick `jarPath` (`package.json:434-444`, `plantUmlRenderer.ts:236-237`); `java`/`plantuml` started by bare name with the workspace as working folder (`plantUmlRenderer.ts:359`).
2. SEC-08: Ajv runs workspace `pattern`s with no time limit on the extension host thread (`schemaValidator.ts:6-10`, `rendering.ts:239`).
3. SEC-09: a linked target is read whole, with no byte cap (`fileLinks.ts:53`).
4. SEC-06 (rest): the page CSP still lets scripts load from the webview source (`csp.ts:17`).
5. SEC-04 (rest): a trusted repository can set `bundleRoot`/`projectRoot` outside the workspace and `allowOutsideWorkspaceLinks` (`fileLinks.ts:123-126`).
6. SUP-04: test-only `snapshotWorkspace.ts`, `sourceTransforms.ts`; `docs/security-evidence.md:12,55` describes the retired Sphinx pipeline.
7. PERF-14: frontmatter analysed several times per edit (`rendering.ts:239`, `session/features/frontmatter.ts:104,117,132`).
8. PERF-16: recursive `**/*` watcher on the resource root (`sessionFactory.ts:159`).
9. SEC-01 (rest): the JAR child process gets the full host environment (`processRunner.ts:19`).
10. SEC-10 (rest): no size limit on `editedText`, `originalText`, `fieldName` (`pageToHost.ts:236,274`).
11. SEC-11: a link tooltip shows the absolute resolved path (`links.ts:225`, `linkNavigation.ts:207`).
12. SUP-03 (rest): `.vscodeignore` is a deny-list; no check fails the build on unexpected files in the VSIX.

Most serious first: SEC-02, SEC-08, SEC-09.

## Answers of the user (2026-12-11)

- A workspace value of useJar, jarPath or allowOutsideWorkspaceLinks is ignored and the preview shows a diagnostic naming the setting and saying to set it in the user settings.
- A workspace value of bundleRoot or projectRoot counts only inside a workspace folder; a user value stays free.
- Delivered as four CRs: (A) settings and process: points SEC-01, SEC-02, SEC-04 (spec sections 1, 5, 9); (B) bounds: spec sections 2, 3, 10, plus 4 and 11 on the page side; (C) performance: spec sections 7 and 8, after the performance rework; (D) documentation and packaging: spec sections 6 and 12, no src behaviour, can run now.

## Settled by the Chief of Staff under the delegation of the user

- Restricted settings get scope machine; a relative jarPath is refused with the same diagnostic.
- A schema pattern is bounded without a new native dependency (the coder picks the way); over the bound it is a warning, the field shown as not checked.
- Caps as in the review: 64 KiB read from a linked file, 1 MiB for editedText and originalText, 1024 characters for fieldName.
- An edit over the cap is refused with a message the editor shows; the editor stays open with the text.
- A host without SettingScopes treats bundleRoot and projectRoot as workspace values.

- This folder now holds part A only: settings and process (spec sections 1, 5 and 9). Parts B, C and D are the CRs bound-preview-sizes, narrow-frontmatter-and-watch-work and fix-security-docs-and-package-check.

## Settled by the Chief of Staff (2026-12-11)

- This part updates docs/security-evidence.md for what it changes (part D rewrites that document first).

## Settled by the Chief of Staff (2026-12-11)

- On a host without SettingScopes (memory host, web host), useJar, jarPath and allowOutsideWorkspaceLinks are read as today, with no diagnostic: their values come from the host application, not from a repository.
