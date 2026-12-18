# Verify CR-644: install the Copilot canvas from the marketplace without a build

Result: VERIFIED (the description is not judged in this full pass beyond the plan's step 7; one wording item)
Head: 57141c45605ead2154c6eb0d08ed46bfb3ff6f94
Open: none
Recorded, not reproduced: local Copilot CLI install proof (evidence/local-proof.md, step 5)
Not done by design (PR Known gaps, honest): GITHUB_TOKEN push never run, macOS/Linux, github.com, update, Copilot App
Wording: 1, below (CI green box)

All commands ran at head 57141c4 in the CR worktree (the base `origin/main` = c108dff for the before side). Catalog stays `"./"` (description only) per answer 5; the spec's catalog switch is a later change, so no `github` source is expected here.

## 1. New and changed tests pass at the head, fail on the base (57141c4)

- `uv run --no-sync pytest test/build/test_copilot_plugin_publish.py test/build/test_release_copilot_plugin_job.py test/build/test_plugin_manifests.py test/build/test_workflows.py -q` -> `206 passed in 29.52s`. The two new files alone: `21 passed` (15 publish tests including the real-package test, which ran, not skipped; 6 workflow-job tests).
- Before: detached worktree of origin/main (c108dff) with only the three test files of the head copied in: `19 failed, 54 passed, 1 skipped`. 14 publish tests fail (script absent), the 4 workflow-job tests fail (`KeyError: 'copilot-plugin'`), `test_the_copilot_plugin_manifests_name_the_canvas` fails (old description has no "canvas"). The real-package test skips on the base. The new "build untracked" test passes on the base: it is a guard of an invariant, not a behaviour change (the catalog test accepts both forms by design of answer 5, so it does not fail either). Accepted.
- Base worktree and scratch removed after the run.

## 2. Publication script by the real flow (57141c4)

- `fnm exec -- npm run package:copilot` -> `Installable plugin folder: out\reports\package\copilot-plugin`, `Copilot canvas built`.
- `node scripts/copilot-plugin-publish.mjs v1.17.0 --dry-run`, exit 0: `Plugin tree of v1.17.0: 33 files, 31.7 MiB, tree f28f0e00...`; tree holds `plugin.json` (867 bytes, with the new description), `skills/`, `com.github.copilot/extensions/markdown-studio/{extension.json,extension.mjs,build/host.cjs,build/assets/...}`, `build/LICENSE`, `build/THIRD-PARTY-NOTICES.md`; `Commit a99e60db... (orphan, no parent), built from 57141c45...`; `no branch, tag or remote was changed`.
- Wrong tag: `node scripts/copilot-plugin-publish.mjs v1.16.0 --dry-run` -> `Release tag v1.16.0 does not match package.json version 1.17.0`, exit 1.
- Dry run moves nothing: before and after the two runs, `git branch -a --list '*copilot-plugin*'` and `git tag -l 'copilot-plugin*'` are empty; the only new ref was `refs/copilot-plugin-dry-run/v1.17.0` (deleted by me afterwards, `git for-each-ref refs/copilot-plugin-dry-run` -> 0).
- Push to a local bare repository only (scratch clone of the CR branch whose `origin` I set to the scratch bare repo before any push; the CR repo's real origin was never used with `--push`):
  - `--push` v1.17.0: `Commit 038fe2e7... (orphan, no parent)`, `Pushed origin: copilot-plugin new branch at 038fe2e72df8, tag copilot-plugin-v1.17.0`; bare repo log `038fe2e parent= | Publish the Copilot plugin v1.17.0`; 33 blobs, all mode `100644`; `git grep '^version https://git-lfs'` -> 0 matches; no `.gitattributes`.
  - same tree again: `Tag copilot-plugin-v1.17.0 is already published with this tree (038fe2e7...): nothing to do.`, exit 0.
  - second publication (scratch copy with package.json and plugin.json at 1.17.1): `Commit 3ee4cfbb... (child of 038fe2e7...)`, `038fe2e72df8..3ee4cfbbe22d (fast-forward), tag copilot-plugin-v1.17.1`; bare log: `3ee4cfb parent=038fe2e`, `038fe2e parent=`; tags v1.17.0 and v1.17.1.
  - v1.17.0 with a changed tree: `Tag copilot-plugin-v1.17.0 already names another tree (f28f0e00..., this one is 34444a92...): a published version is never replaced`, exit 1.
  - missing `build/host.cjs`: `... holds no com.github.copilot/extensions/markdown-studio/build/host.cjs: run npm run package:copilot first`, exit 1.
- Scratch clone, bare repo and package copies removed; `git status --short` of the CR worktree is empty.

## 3. Build untracked, VSIX exclusion kept

- `git ls-files com.github.copilot/extensions/markdown-studio/build | wc -l` -> `0`.
- `.vscodeignore:68: com.github.copilot/**`; `.gitignore:23: /com.github.copilot/extensions/markdown-studio/build/` and `git check-ignore -v .../build/host.cjs` matches it; `git diff origin/main...HEAD -- .vscodeignore .gitignore` is empty (unchanged).

## 4. Release workflow (read from `git diff origin/main...HEAD -- .github/workflows/release.yml`)

- Input `publish`, choice, default `vsix`, options `vsix`, `copilot-plugin`.
- `package` job: `if: github.event_name != 'workflow_dispatch' || inputs.publish != 'copilot-plugin'`: skipped on the plugin dispatch, runs on tag push and on any other dispatch.
- `copilot-plugin` job: `if: github.event_name == 'workflow_dispatch' && inputs.publish == 'copilot-plugin'`, `timeout-minutes: 15`, `permissions: contents: write` only (no `id-token`, no `environment`), checkout of the tag with `fetch-depth: 0`, `persist-credentials: false`, `npm ci --ignore-scripts`, tag verification like `package`, `npm run package:copilot`, then `node scripts/copilot-plugin-publish.mjs "$RELEASE_TAG" --push` with `GITHUB_TOKEN`.
- ci.yml:1120 `gh workflow run release.yml --ref "$DEFAULT_BRANCH" -f tag="$TAG"`: no `publish`, so it takes `vsix`. ci.yml is not in the diff.
- `just copilot-plugin-publish TAG` recipe present in the diff (dry run). Covered by the passing tests of step 1.

## 5. Local Copilot CLI install proof: recorded, not reproduced

I did not run `copilot plugin install` or `marketplace add` (the CLI writes caches outside COPILOT_HOME). Judged `evidence/local-proof.md` for consistency only: Windows, CLI 1.0.107, isolation by COPILOT_HOME with the outside-cache caveat stated; step 1 dry run on the real package (33 files, 31.7 MiB, same file list and sizes as my step 2 except the skill and plugin.json changes of the docs commit, which is consistent: the proof was built at c108dff, my run at 57141c4); step 2 branch `ref` accepted by `git clone --branch`, a `no-such-branch` ref fails, no ref installs the decoy default branch (justifies the later catalog `ref`); step 3 installed folder 33 files, 32M, no LFS pointer, `import()` of `build/host.cjs` exports `CanvasDocument, CanvasFiles, startCanvasServer`. Consistent with the spec's Evidence 2 and 3 and with what step 2 above produces. Caveat honestly in the proof: a local-directory marketplace with a `url` source, not the `github` source form.

## 6. Docs and requirements

- README, `docs/copilot-canvas.md` ("Install and enable" first, then "Build from source"), both skills' `references/copilot-canvas.md` (byte-identical by `cmp`), CONTRIBUTING step 7, release guideline, CHANGELOG line, plugin and catalog description: read in the diff, mutually consistent. Each says the marketplace install carries the skills only (`studio_not_built`) until the catalog follow-up switches to the `copilot-plugin` branch, the direct install takes the default branch without the build, and a reinstall or `copilot plugin update markdown-okf-schema-studio` replaces an older canvas. The writing skill stays self-contained. The "no option to choose a ref" claim matches `copilot plugin install --help` (source forms only, no `--ref`).
- SwRS-MDOKFSTUDIO-DELIV-042: scenario S3 added, `implemented_in_files` adds the script, `tested_in_files` adds the two new test files, description and index updated; the `@implements_req` marker is on `writePluginTree` (script line 121). StRS-MDOKFSTUDIO-DELIV-005 rationale corrected with the "once the catalog serves" condition. Log entry dated 2026-12-18 present.
- `just requirements-lint` -> exit 0, `736 requirements, 0 errors, 34 warnings` (pre-existing cross-link placeholders and EDIT-139/140 title length; none on DELIV-042 or DELIV-005), `requirements-log: passed`, `0 requirement OKF projections would change`.

## 7. PR body (posted body equals work/pr-body.md modulo a trailing newline)

- PR 746: draft, base `main`, head 57141c45605ead2154c6eb0d08ed46bfb3ff6f94; `gh pr checks 746`: static, static-windows, security, embed, viewer-graph, visual x4, report, checks, visual-scope all `pass`; integration, acceptance, perf, stress, release skipped by design. PR 742 is `MERGED` (2026-12-18T18:07:07Z), so "follows the merge of #742" is true.
- Claims match the diff and the proofs above (script behaviours, workflow input and job, recipe, descriptions, tests, requirements, docs; the 15 publish tests plus one real-package test count matches the collection). Autonomous decisions (catalog stays `"./"`, new workflow test file because of the file size limit) match answer 5 and the diff. Known gaps list the unverified token push and the not-done hosts. Review box unchecked with no Driver approval claimed.
- The symlink refusal is stated in the body and exists in the script (line 89) but has no test; not a claimed test, left as an observation.

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (the checks are green at 57141c4, proof in step 7)
