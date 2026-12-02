# Spec critic, round 1: deps1202 (03-change-spec.md)

Blocking: 3. Non-blocking: 8.

Checked against the repository and still true: `origin/main` is f9a111d9. The use counts of 3.1 are
18 / 17 / 15 / 1 / 1. The 14 explicit `enable-cache: true`. The five SHAs, each resolved from its
tag through the GitHub API, and each equal to the SHA in the Dependabot diff. The #578 and #579
coupling, both ways: run 46826968062 of #579 is missing `chromium_headless_shell-1255`, and run
46866719962 of #578 is missing `-1248`. npm `playwright-core` 1.65.1 and 1.65.2, and the PyPI
`playwright` 1.65.2 wheel, all name revision 1255. The MyST guard: `scripts/myst-patches.mjs` holds
1.7.5 and 1.0.19, and the test's `'"1.0.19"'` is on line 190. CORE-070 S3. The only change in
`markdown-it-myst` 1.1.0 `dist/directives.js` is the `'run_directives'` argument, and
`myst-to-html` 1.8.0 `dist/utils.js` has the same import. The vsce check reads only
`manifest.devDependencies['@types/vscode']` (`out/package.js:1044`). #580 is green. The defaults
of the majors for checkout v5 to v7 and setup-uv v6 to v10. The README of upload-pages-artifact
v5 and its `include-hidden-files` input. The latest `studio-site-attempt-1` artifact (run
46839587149) has 0 hidden paths out of 2607. TRUST-075, CORE-070 and DIAG-032 are all `proposed`,
so no approval is needed.

1. BLOCKING. Kind: inconsistency. Where: 3.2, the commands, and the sentence "the other ranges
   take Dependabot's new floors"; A1; the `project.guidelines.md` edit "becomes `^12.4.0`".
   Evidence: `npm install pkg@^X` saves `^<resolved version>`, not the range given. I tested this
   in a scratch folder: `parse5@^8.1.0` was saved as `^8.1.1`. Today `mermaid` resolves to 12.4.1
   and `playwright-core` to 1.65.2, so the commands write `^12.4.1` and `^1.65.2`, not Dependabot's
   `^12.4.0` and `^1.65.1`. A1 then fails as written, or is ambiguous. Touches behaviour: no.
   Fix: say which `package.json` ranges are wanted, then make the commands and A1 match them,
   along with the mermaid text in `project.guidelines.md`.

2. BLOCKING. Kind: inconsistency with constitution section 3 and with AGENTS.md ("every feature
   or fix touches an SwRS"). Where: 3.7 (the `fix(render)` commit), 3.8, the branch "If it shows".
   Evidence: in that branch, the change ships a fix the user can see, with a `CHANGELOG.md` line,
   but the spec names no test that fails on `main` and no SwRS. The only check is a scratch
   fixture that is not committed. Touches behaviour: yes.
   Draft question: "If the Verifier shows the MyST double parse on `main`, what proves the fix?"
   (a) Recommended: a committed test that fails on `main`, a caption given as an inline option
   that is rendered once, under an SwRS scenario (a new row or scenario of the MyST code-block
   SwRS), and the log entry. (b) The same test, with no SwRS change, and the reason given in the
   pull request. (c) Treat the fix as a dependency effect only: no `fix(render)` commit, a
   `CHANGELOG.md` line only, and the constitution gap stated in the pull request.

3. BLOCKING. Kind: inconsistency with `ci.guidelines.md` rule 13. Where: section 5 (A10 to A13)
   and the host matrix.
   Evidence: rule 13 says to run the heavy jobs before merging a change to the webview, "and run
   `npm run test:integration` and `npm run test:acceptance` locally (one VS Code window at a
   time)". This change replaces the renderers the webview bundle runs (`mermaid`, `shiki`, MyST,
   `parse5`, `@plantuml/core`). The spec proves only the heavy run in CI; on Windows,
   `just preflight` skips those stages. Touches behaviour: no.
   Fix: add an acceptance item for the two local runs on Windows at the head, or quote the rule
   and say why this change is outside it.

4. Non-blocking. Kind: claim. Where: 2.1, setup-uv v10. Evidence: three uses keep the default
   `enable-cache: auto`: `ci.yml` `release-check` (line 363), `ci.yml` `tag-release`, and
   `release.yml`. `release.yml` has a `push: tags` trigger, and the v10.4.0 `action.yml` says
   `auto` turns the cache off on "release, tag push, pull_request_target, and workflow_run". In
   practice nothing changes, because `ci.yml` dispatches `release.yml`. Touches behaviour: no.
   Fix: in 2.1, name the three `auto` uses and their events, and add the tag-push case to "Known
   gaps and effects".

5. Non-blocking. Kind: intent (deps1202-R7). Where: 3.3, last paragraph. Evidence: R7 allows an
   `ignore` entry for `@types/vscode` if "the specification shows a version that vsce would refuse
   again". #579 is such a proposal: it rewrites the range to `^1.146.0`. The spec expects Dependabot
   to propose it again with every npm group. That group pull request passes the pull request CI,
   because the vsce check runs only in `npm run package` (`release.yml`, `just release-check`). A
   merge would then break the next release. Touches behaviour: yes (repository tooling).
   Draft question: "How are future npm groups that carry the `@types/vscode` range rewrite held
   back?" (a) Recommended: re-rule R7 with this fact, so `dependabot.yml` keeps the range from
   being rewritten. (b) Keep the spec as written: the Chief of Staff declines each such group, and
   the pull request body lists this as a known effect. (c) File a separate CR that runs the vsce
   types check in the pull request CI.

6. Non-blocking. Kind: inconsistency. Where: 3.7, Autonomous decisions, and the body sections.
   Evidence: the spec says "the six rulings deps1202-R1 to R10", but there are ten. The template
   `.github/PULL_REQUEST_TEMPLATE.md` also has "Changes" and "Blast radius", and 3.7 does not name
   them. Touches behaviour: no.
   Fix: write "the ten rulings", and name "Changes" and "Blast radius" (every renderer of the
   preview, and the CI).

7. Non-blocking. Kind: inconsistency with a pending item. Where: section 7. Evidence:
   `2-backlog/P3/525-detect-a-failed-built-in-plantuml-diagra/03-change-spec.md` rests on
   `@plantuml/core` 1.2026.9: lines 12, 74, 160 and 269 cite `plantuml.js` 1.2026.9, and it also
   relies on the fixture. Touches behaviour: no.
   Fix: in section 7, name CR-525, whose engine facts must be re-checked against 1.2026.10 once
   this change merges.

8. Non-blocking. Kind: inconsistency. Where: 3.2 (DIAG-032 recapture) and A8. Evidence: if the
   fixture does not change, nothing at the head shows that the capture was run ("the fixture if
   recaptured"). Touches behaviour: no.
   Fix: A8 adds that the Verifier re-runs the capture with 1.2026.10 and gets the committed
   `syntax-error-pictures.json` byte for byte.

9. Non-blocking. Kind: claim. Where: A2, and the MyST pins of 3.2. Evidence: A2 requires exactly
   `@types/vscode` 1.146.0. That holds today, but a later 1.x published before the Driver runs
   would fail A2, while 3.2 accepts newer patches inside a range. Also, `myst-parser` and
   `myst-to-html` 1.8.1 came out on 2026-12-01 (still with `markdown-it-myst` 1.1.0), and the spec
   pins 1.8.0 without saying so. Touches behaviour: no.
   Fix: A2 reads "1.146.0 or the newest 1.x npm resolves". 3.2 states that 1.8.0 is taken on
   purpose and that 1.8.1 will come through Dependabot, as 2.1 says for action-gh-release 3.0.5.

10. Non-blocking. Kind: inconsistency. Where: F3. Evidence: `ci-static` also runs `just audit`
    (`npm audit --omit=dev --audit-level=high`) and the size and bundle checks (`check-limits`,
    and `test/build/bundleSplit.test.ts`, which matches mermaid inputs). MyST 1.8 brings a new
    unified 11 tree, and F3 covers neither of these failures. Touches behaviour: no.
    Fix: extend F3, with the same rule, to a high advisory or a broken limit caused by an update.

11. Non-blocking. Kind: claim. Where: 3.2, the `project.guidelines.md` edit. Evidence: line 120
    says GitHub uses "a newer Mermaid than the site's `mermaid ^12.2.0`". After the floor moves to
    12.4.x, nobody has re-checked that GitHub's Mermaid is still newer. Touches behaviour: no.
    Fix: either re-check the claim, or reword the sentence so the comparison is dated to its check.