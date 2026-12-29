# CR-748 verification

Result: VERIFIED
Head: a740de45f8bacad2323d9a5cd0f18796a643fec5
open: none
Base (before): cea3e07f624bd33b1b6547579ecd79cc61d00179, parent of the head and `origin/main`
Evidence: `verifier/evidence/` (`before-after.md` says how to reproduce)

## How it was proved

All claims are judged at a740de4. `gh pr view 904 --json headRefOid` and `git rev-parse HEAD` both give a740de45f8bacad2323d9a5cd0f18796a643fec5; `git status --short` is empty.

`node probe.js <build> <fixtures>` calls the built code on real files on Windows: before on the base transpiled with esbuild, after on the worktree's `out/`. A transpiled build of the head gave identical results (`diff`: no difference). Links that leave the root: a folder junction, and a file symbolic link for the stem index.

Results below are `before -> after`, from `verifier/evidence/before.txt` and `after.txt`.

## Claims

C1 VERIFIED (a740de4): resource reads.
- trusted image `../..drafts/pic.png` and include `../..drafts/note.md` from `docs`: `refused resource-outside-root` -> `read <fx>/ws/..drafts/...` (bounded include text read too).
- controls, both builds refused: `../../outside/secret.txt`, `..`, `%2e%2e%2foutside.md` (`resource-outside-root`), `D:/x/secret.txt` (`blocked-resource-scheme`). Junction leaving from `..drafts`: after, `refused symlink-escape`.
- new case on the base: fails, `refusal: 'resource-outside-root'` where the path is expected.

C2 VERIFIED (a740de4): restricted reads and broad home folder.
- image from `docs`, image and include from the root document: `resource-outside-root` -> `hidden-path`.
- include outside the document folder: `resource-outside-root` -> `resource-outside-root`.
- home `..home`, its parent folder: `broad=false` -> `broad=true`; restricted include there: `read <fx>/homes/doc.txt` -> `refused restricted-root`. Controls unchanged: home `me` `true`, sibling folder `false`.
- both new cases fail on the base.

C3 VERIFIED (a740de4): navigation.
- link `../..drafts/note.md`, `../..top.md`: `blocked: outside the workspace` -> `opens`; wikilink by name and by path: `blocked: unavailable` -> `opens`.
- controls after: `../../outside.md` and `..` `outside the workspace`; junction leaving `escapes the workspace`; `D:/x/note.md` scheme not allowed; wikilink match outside the root blocked.
- new case fails on the base, `outside the workspace` where the file is expected.

C4 VERIFIED (a740de4): frontmatter links and roots.
- `..drafts/note.md`, document-relative, bundle-relative, project-relative: `E10 escapes` -> `valid`.
- workspace-set `bundleRoot`/`projectRoot` `..drafts`: `ignored=bundleRoot,projectRoot` -> both used, `ignored=` empty.
- default roots of a document in `..drafts`: `bundle=undefined project=undefined` -> `bundle=<fx>/ws project=<fx>/ws/..drafts`.
- controls after, each resolution: `../outside.md`, `..`, junction leaving, `D:/x/a.md` give E10; workspace-set `..`, `../outside`, `D:\elsewhere` ignored.
- new case fails on the base, `'invalid' !== 'valid'`.

C5 VERIFIED (a740de4): filename stem.
- `..top` with `ws/..top.md`: `paths=[] escaped=true` -> `paths=[<fx>/ws/..top.md]`; frontmatter link `E10 escapes its filename-stem root` -> `valid`.
- controls after: stem only inside `..drafts` not found; stem behind the junction not found; file symbolic link leaving the root `escaped=true`.
- new case fails on the base, `'invalid' !== 'valid'`.

C6 VERIFIED (a740de4): `conf.py` lookup.
- document in `..drafts/chapters`: `none` -> `<fx>/ws/conf.py`; only `docs/conf.py`: `none` -> `<fx>/ws2/docs/conf.py`.
- controls, `none` in both: document outside the workspace; `conf.py` above the workspace root.
- new case fails on the base, `undefined` where the root `conf.py` is expected.

C7 VERIFIED (a740de4): watched files.
- `<tmp>/book/..drafts/include.md`: `ignored` -> `renders again`.
- controls, `ignored` in both: `..drafts/out/include.md`, a file outside the root below `tmp`, `D:\tmp\include.md`. Ordinary `chapter/include.md`: `renders again` in both.
- new case: passes at the head; with the base `hostEvents.js` preloaded fails on `a two-dot folder below the root is examined` (`watch-test-head.txt`, `watch-test-base.txt`).

C8 VERIFIED (a740de4): no existing assertion changed.
- `git diff --numstat HEAD^ HEAD -- test tests`: seven files, `+42/+16/+23/+20/+22/+28/+28`, 0 lines removed in each.
- they pass at the head: CI `static-unit` and `static-windows-unit` (unit tests), `static` and `static-windows` (the `security` test step, `test/security/`) pass (C10).

C9 VERIFIED (a740de4): `git grep -n -F 'startsWith("..")' HEAD -- src` finds no line (exit 1). The same search with `'` or a backtick finds only `isWithin.ts:10` and `plantUmlIncludes.ts:598`, both with the separator, and `uri.ts:40` (`"../"`, not a containment test).

C10 VERIFIED (a740de4): local check and CI.
- `work/just-check.log` (first line `check: format passed (1.7 s)`, last `check: passed`, 18 steps passed, written after the commit), with the handoff note `before first push at a740de45f: just check: pass`. Not rerun.
- `gh pr checks 904` at a740de4: `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `checks`, `embed`, `equality (1-4)`, `visual` to `visual-4`, `viewer-graph`, `visual-scope`, `report` pass; `integration`, `acceptance`, `perf`, `stress` and release jobs skipped, as on any pull request.
- long gate: none in the project's rules (`handoff CR-748`).

## Specification beyond C1 to C10

- "Results after the change" table: each row shown above; also the KaTeX fonts: `fonts/a.woff2` -> `..two/b.woff2, fonts/a.woff2`, `../c.woff2` left out in both.
- `isWithin` after: root and `..drafts` true; `..`, `../outside.md`, `D:\x`, a UNC path false.
- Requirements (`git diff HEAD^ HEAD -- requirements`): the seven SwRS each gain a row or triple and a verification note, `requirements/tiers/log.md` has the 2026-12-29 entry, no StRS file changed. New tests carry `@tests_req`. `requirements-lint` passed in `just-check.log`.
- `CHANGELOG.md`: one `fix:` line added under the CR-722 line, which stays.

No images, so no look. The PR description is not judged in a full pass.
