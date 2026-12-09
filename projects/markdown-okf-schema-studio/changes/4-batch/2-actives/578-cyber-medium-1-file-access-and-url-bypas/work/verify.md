# CR-578 verification

Head: 6aa9099c31ad130bdebbd64ecd665c2f8af8681b

Judged at the pushed head `6aa9099c` (PR #659, draft, base `main`, head SHA confirmed by `gh pr view 659`,
`work/verifier/evidence/pr-view.txt`). Windows 11, Node v24.22.2, parse5 8.1.1 (`node_modules/parse5/package.json`,
lock file). `out/` rebuilt with `npm run compile` at the head. Parent = `61ad844b` (= `origin/main`, merge-base).
Evidence files are under `work/verifier/evidence/`; my probe scripts under `work/verifier/`.

Verdict summary: every behaviour the spec asks for is proved at the head except the PlantUML JAR semantics (Evidence 6),
which are UNVERIFIED for lack of a Java runtime. Per the spec (Q8) that does not fail the CR as long as the PR body says so
honestly; the PR body understates it, see "PR body" below (wording lines).

## 1. New tests fail at the parent and pass at the head (Evidence 1)

Judged at: head `6aa9099c` and parent `61ad844b`.

Command (both trees, same test files: the 8 files changed by the branch, copied onto a detached worktree of `61ad844b`
and compiled with `npx tsc -p .`, which type-errors on the new API and still emits):

```
node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec \
  out/test/core/frontmatter/schemaRefBoundary.test.js out/test/node-services/schemaFiles.test.js \
  out/test/security/trustReq.pageBuild.requirements.test.js out/test/core/preview/previewStatus.test.js \
  out/test/core/export/htmlExport.test.js out/test/core/render/plantUmlEngine.test.js \
  out/test/core/render/plantUmlJarIncludes.test.js out/test/core/render/plantUmlRenderer.test.js
```

- Parent (`evidence/base-tests.txt`, `base-compile.txt`): `tests 116, pass 83, fail 33`.
- Head (`evidence/head-new-tests.txt`): `tests 116, pass 116, fail 0`.

The 33 failures at the parent, by spec section (all pass at the head):

| Section | Tests failing at the parent |
| --- | --- |
| 2 `$` pattern | `a diagnostic whose text holds a dollar sign is shown as written...` (pageBuild), `a dollar sign in a diagnostic stays text...`, `a second status replaces the first one...` (previewStatus) |
| 3 export | `a disguised script URL is dropped: a tab inside the scheme, a leading control and the SMIL animation values` |
| 4 gaps (S9) | `an include behind a block comment, a line continuation or a lone CR`, `an include name with a # is checked cut at the last ! only`, `an object-like !define path is replaced...`, `an include that uses a !define with parameters, a !definelong or a redefined word is refused as computed`, `%load_json, !theme from and <img:>...`, `a definition inside a block comment...`, `a URL is passed through...`, `a file that uses a word before defining it is scanned again...`, `an included file is checked again when a definition changed...`, `a long hostile line is checked in linear time` |
| 5 limits (S10) | `an include tree 9 files deep is refused...`, `65 distinct included files are refused, 64 are checked...`, `an included file over 5 MiB or one that cannot be read...`, `a diagram whose includes cannot all be checked shows the message...`, `a file read again after a changed definition counts once...`, `the characters scanned in one diagram are capped...` |
| 6 restricted reads (S11) | `with restricted reads an include in a dot-folder is refused...`, `with restricted reads any include is refused when the document's folder is the home folder`, `with restricted reads the JAR is given the include rules of the built-in engine`, `with restricted reads a relative JAR or executable path is refused and no process is started`, `with restricted reads on Windows a bare java or plantuml is the one found on the PATH...`, `a bare program name is looked up on the PATH only, in order...`, `the pipeline hands restricted reads to the JAR renderer...` |
| 7 schema `$ref` | `a reference that climbs out of the schema folder is not read...`, `an absolute reference is refused...`, `a sibling folder whose name starts like the schema folder...`, `a symbolic link in the schema folder that points outside it is refused...` (ran, not skipped, on this Windows host), `a second analysis of the same document still shows the row...`, `realpath gives the real path of a file and of a link...` |

Section 1 (step 2a): the page-build guard tests (`a meta content with a head end tag...`, `... body start tag...`,
`... body end tag...`, `a first-line comment ...` x3, `an attribute value with ...` x2, `a normal page keeps each
insertion where it always was`, `the text of a document that holds an end tag stays where it was, once`) pass at the
parent as the spec says (no failure of them in `base-tests.txt`).

Own probes (independent of the committed tests), parent vs head:

- `work/verifier/probe-includes.cjs`, outputs `evidence/probe-includes-base.txt` and `probe-includes-head.txt`: at the
  parent 15 escaping constructs (block comment, multi-line block comment, lone CR, `dummy#1/../../x`, object-like
  `!define` path, `!define` with parameters, `!definelong`, redefined word, `%load_json` double and single quote,
  `!theme x from ..`, `<img:..>` with and without `{scale}`) all return `undefined` (not refused); at the head each is
  refused, the same constructs written inside the workspace pass (`define object-like inside`, `load_json inside`,
  `theme from inside`, `img inside`, `lone CR inside`), URL and `<stdlib>` includes pass, a missing include still returns
  `undefined`. A 9-deep chain, a 5 MiB+10 file and 65 files return `undefined` at the parent and the "could not be
  checked (too many, too deep or too large)" message at the head. With restricted reads (4th argument) a dot-folder
  include is refused at the head ("PlantUML file sub/.hid/h.puml could not be read."), not at the parent.
- `work/verifier/probe-export.cjs`, `evidence/probe-export-base.txt` / `probe-export-head.txt`: through
  `buildHtmlExport`, `java&#x09;script:`, `&#x01;javascript:`, `&#x1F; javascript:`, SVG `set to`, `animate values`,
  `animate from/by`, `xlink:href` with a tab and `form action` with a tab keep their `javascript` URL at the parent and
  are all dropped at the head; `https:` link, `data:` image and `values="0;1"` are kept at both.

## 2. Existing tests pass (Evidence 2)

Judged at the head. Command, output `evidence/head-tests.txt`:

```
node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec "out/test/security/*.test.js" \
  "out/test/core/preview/**/*.test.js" "out/test/core/export/**/*.test.js" "out/test/core/render/**/*.test.js" \
  "out/test/core/frontmatter/**/*.test.js" "out/test/node-services/**/*.test.js"
```

Result: `tests 1396, pass 1393, fail 0, skipped 3` (the 3 skips are the POSIX process-group tests of
`processRunner`, unrelated: "process groups are POSIX only"). Static checks run directly at the head
(`evidence/static-checks.txt`, exit 0): `npm run check-types`, `check:markers`, `check:exports`, `check:boundaries`,
`check:limits`. `just requirements-lint` (`evidence/req-lint.txt`): exit 0. Forge checks at the head
(`evidence/pr-checks.txt`, run `48384863399`): static, static-windows, security, visual, visual-2, visual-3, visual-4,
viewer-graph, visual-scope, report, checks pass; integration, acceptance, perf, stress skipped (PR). The
`before first push at 88b30b7f: just check: pass` note names the SHA before the last commit; the last commit
`6aa9099c` is covered by the CI `static` pass above, not by that note (carried from 88b30b7: not claimed for the head).
No long gate is defined for this project (`handoff CR-578` says none in chantier.yaml); I did not run one.

## 3. Item 0: replay of the splice vectors (Evidence 0)

Judged at: head `6aa9099c` and parent `61ad844b`. The Driver's `replay.cjs` (copied to `work/verifier/replay.cjs`),
run through `renderPreviewDocument` -> `buildPreviewWebviewHtml` (scroll context on) -> `setPreviewStatus` -> parse5:

```
node --import ./scripts/register-myst-patches.mjs work/verifier/replay.cjs <worktree>
```

- Head (`evidence/replay-head.txt`) and parent (`evidence/replay-base.txt`): the 6 spec vectors and the 5 extra ones
  all give `img: 0`, one accessibility style last in head, status then toolbar first in body, `preview` runtime scripts
  last in body: 11 of 11 lines match `"img":0,"accessOk":true,"accessCount":1,"statusIdx":0,"toolbarIdx":1`, in both trees.
  No vector reaches the page, so step 2a (no `htmlTagScan.ts`) is the right branch. The diff has no `htmlTagScan.ts`.
- My own 11 extra vectors (`work/verifier/replay-extra.cjs`, `evidence/replay-extra-head.txt`): textarea, `<title>`,
  noscript, template, svg and math-annotation comments, single-quoted and unquoted attribute values, comment inside
  `<details>`, a document of comments around a heading, end tags in text. All keep the insertions in place. One gave
  `img: 1` (V3, `<noscript></body><img src=x></noscript>`): dumped (`replay-extra.cjs ... dump V3`), the sanitizer
  removed `noscript` and the markdown renderer produced an `<img alt="">` (src stripped) inside the `<p>` of `<main>`,
  an ordinary image in the content, not a displaced element; the insertions stay in place. Not a bypass.
- The diff of the four splices: `webview.ts` and `webviewScripts.ts` gain only an `@implements_req ...TRUST-011`
  marker line; `setPreviewStatus` slices (section 2).
- The "audit of the other `replace` calls" claim of the PR body: I listed every `.replace(`/`.replaceAll(` of
  `src/core/preview` and `src/session` (`grep -rn -A3 -E "\.replace(All)?\("`): the splices and `injectPropertiesTable`
  use callbacks, `normalizeNonces` builds its replacement from the constant `NONCE_PLACEHOLDER`, `webview.ts:137-140`
  and `:280` and `sessionDocuments.ts:38` use constants or callbacks, `flushWait.ts`/`htmlExport.ts` `replace(..., "")`.
  Only `reuseNonce` (`replaceAll(nonce, () => loadedNonce)`) was changed. Claim holds.

## 4. Windows `PATH` behaviour (Evidence 3, Q5)

Judged at the head, real Windows host, Node v24.22.2: `work/verifier/spawn-cwd-probe.cjs` ->
`evidence/spawn-probe-head.txt`: a program only in the child's `cwd` -> `ENOENT`; in the `cwd` and on the `PATH` ->
started from the `PATH` folder; in the parent's own cwd only -> `ENOENT`. So a shell-less spawn does not search the
working folder (PR body: "a hardening, not a reproduced bypass" holds; tested with the Node CLI of this host, not with the
Electron extension host). `work/verifier/probe-path.cjs` (`evidence/probe-path-head.txt`), `resolveCommandOnPath` with the
real file system and `platform: "win32"`: a `java.exe` in a `PATH` entry is returned with its absolute path, also when
the entry is quoted and when a relative `.` entry comes first; a `java.exe`/`plantuml.exe` that exists only in the
document's folder gives `undefined`; a `plantuml.cmd` alone gives `undefined`; an empty `PATH` gives `undefined`.
The last commit's platform-aware absolute check (`isAbsoluteOn`) is exercised by the head tests
`with restricted reads on Windows a bare java or plantuml ...` and `a bare program name is looked up on the PATH only`
(pass at the head, fail at the parent; CI `static` on Linux passes at the head).

## 5. PlantUML constructs against a real JAR (Evidence 6, Q8): UNVERIFIED

`java` is not on `PATH`, `JAVA_HOME` is empty, no JDK/JRE under `C:\Program Files`, scoop apps, VS Code extensions,
`~/.m2`, and no `plantuml*.jar` was found (`which java`: not found; directory listings, a depth-6 search of
`Projets`, `.vscode`, `scoop`). Without a Java runtime a JAR cannot run, and downloading one is not "available offline
on this host". Each construct is therefore UNVERIFIED against a real JAR:

- include name cut at the last `!` (and `#` in a folder name): UNVERIFIED, no JVM.
- `/' ... '/` block comments, one-line and multi-line: UNVERIFIED, no JVM.
- `\` line continuation: UNVERIFIED, no JVM.
- lone CR as line break: UNVERIFIED, no JVM.
- object-like `!define`, `!define` with parameters, `!definelong`, carrying across the include tree: UNVERIFIED, no JVM.
- `%load_json`: UNVERIFIED, no JVM.
- `!theme ... from`: UNVERIFIED, no JVM.
- `<img:...>`: UNVERIFIED, no JVM.

The check only adds refusals of escaping paths (probe above: every inside form still passes), so an unconfirmed
construct keeps its check, as Q8 says. What I did prove for these constructs is the check's own behaviour (section 1),
not that the JAR reads the file.

## PR body (`work/pr-body.md`, identical to the live PR body: `evidence/pr-body-live.txt`)

Claims proved: the `$` fix and the `reuseNonce` audit; `isScriptUrl` and SMIL `to`/`from`/`by`/`values`; the include
check list; the limits (depth 8, 65th file, 5 MiB, unreadable, 8 MiB of scanned text, in the tests and the CHANGELOG);
restricted reads (include rules, relative paths refused, Windows `PATH` lookup); the schema `$ref` refusal with the
`realpath` port (symlink test ran); the requirements list (`DIAG-088` note, `FMSCHEMA-023/024` known-issue removal are in
the diff stat); the Windows spawn probe; "None reaches the page, so the four splices are unchanged" (diff and replay);
the Known gaps (`.cmd`/`.bat` shim not found: `plantuml.cmd` gives `undefined` above).

Claims I cannot prove as written:

- Changes, restricted reads bullet: "The JAR semantics the checks follow are those of the report; not all are confirmed
  against a real JAR yet." Not one is confirmed.
  Wording: `The JAR semantics the checks follow (the include name cut at the last "!", block comments, line
  continuations, a lone CR, !define and !definelong, %load_json, !theme from, <img:>) are those of the security report;
  none has been run against a real PlantUML JAR yet (no Java runtime was available to the Verifier).`
- Deliverables: "The full per-vector table is in the repository history of this change". The table
  (`work/replay-table.md`) is in the planning surface, not in the branch (`git ls-files | grep -i replay` finds only
  `test/integration/realInput/qa210Replays.ts`). The spec says the PR body carries the table.
  Wording: `Replay of the page-splice vectors through the shipped pipeline (parse5 8.1.1 from the lock file), parent and
  head alike: the 6 vectors of the spec (a <meta> content holding </head>, <body> or </body> plus <img>; a head comment
  holding </head> or <body>; a trailing comment holding </body>) and 5 more (attribute values and inline or multi-line
  comments) give no <img> element, one accessibility style last in the head, the toolbar first in the body and the
  runtime scripts last in the body.`
- Test plan: "(they fail on the previous code; the page-build tests pass there as guards)". Eight of the page-build tests
  pass at the parent as guards but the `$` test of the same file fails there.
  Wording: `(they fail on the previous code, except the page-build guards for the splices, which pass there)`.
- Impacts omits two refusals the CHANGELOG names: for a file outside a workspace folder, the JAR's includes in a
  dot-folder or in the home folder, and a bare `java`/`plantuml` found only in the document's folder on Windows (which
  the spawn probe shows is not started today). Not wrong, incomplete.
  Wording: `... a relative JAR or executable path, an include in a dot-folder or in the home folder of a file outside a
  workspace folder, and a bare java or plantuml found only in the document's folder on Windows (not started today by a
  shell-less spawn: a hardening); a schema reference leaving the schema folder.`
- Test plan box "Local gates: just check passed (15 steps)" is the note `before first push at 88b30b7f`, one commit
  before the head; the head's own static pass is CI's (`static`, `static-windows`, `security`).
  Wording: `Local gates: just check passed at 88b30b7f (15 steps); CI static, static-windows and security pass at 6aa9099c.`
- "Blast radius: Grade 2": a judgment, not provable here.

## Background tasks

Two host background tasks of mine (a `find /` and a PowerShell search for a JAR) were stopped with `TaskStop`; no probe
app or server was started. The detached base worktree `markdown-okf-schema-studio.worktrees/c578-base` (with a
`node_modules` junction, removed first) was removed with `git worktree remove`; the CR worktree's `node_modules` is intact
(539 entries) and `git status` is clean.

VERIFIED
