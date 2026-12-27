# CR-122 verification (delta pass, PR #99 draft)

Result: VERIFIED
Head: b89722857240cbc5447e2b3b7f9da33c593c3ba6
open: none

New claims D1 to D6 are judged at `b897228`; claims 2 to 12 are carried from `0b9e655`.
Note for the launcher: the CI run at this head concludes `failure` because no runner took the macOS job (D2). No release path waits on it.
Wording: 3 (at the end). Previous full text: `verifier/verify-0b9e655.md`.

Placeholders: `<worktree>` the CR's worktree, `<work>` this folder, `<scratch>` `<work>/scratch` (removed at the end). Probe: `verifier/probe-r4/release.py`, run with the worktree's Python as `python -I release.py <worktree> <scratch>/r4`: exit 0.

## D1. Head and gate

SHA `b897228`. `git rev-parse HEAD`, `git status --porcelain`, `gh pr view 99 --json headRefOid,isDraft,mergeable`:

```text
b89722857240cbc5447e2b3b7f9da33c593c3ba6   (worktree and PR head)
status: empty, at the start and at the end
draft true, MERGEABLE, merge state UNSTABLE
```

Long gate not run again. `work/gates/20261223-171130.log`, first line, three of its lines and last line; `chantier handoff CR-122`:

```text
gate CR-122 branch chantier/batch-03/cr-122-okfreq-report-choose-the-example-require head b89722857240cbc5447e2b3b7f9da33c593c3ba6
release-notes: docs/releases-notes/2026-12-23-v0.21.0/release-notes.md ok
2319 passed, 16 skipped in 307.73s
build succeeded.
result: pass at b89722857240cbc5447e2b3b7f9da33c593c3ba6
[x] long gate passed
```

## D2. ci.yml: macOS alone may fail, nothing that releases waits on it

SHA `b897228`. `release.py`, `ci.yml` parsed with anchors expanded, compared with `0b9e655`:

```text
preflight: ubuntu-latest, 3.12 and 3.13, needs none
cross-platform: matrix os ['windows-latest'], needs none
macos: macos-latest, continue-on-error True, needs none
tag-release: needs ['preflight', 'cross-platform'], push to main only
publish-requirements-site: needs ['preflight']
macos steps == old cross-platform steps: True; cross-platform steps unchanged: True
preflight, tag-release, site jobs unchanged: True
```

Other release paths: the only workflows are `ci.yml` and `publish.yml`. `publish.yml` has no `needs` and no `workflow_run`; it starts on a `v*.*.*` tag, `workflow_call` or dispatch, and `tag-release` dispatches it. A search for `workflow_run`, `uses: ./` and `ci.yml` finds no caller.
`gh api .../branches/main/protection`: `required_status_checks` with `"contexts":[]`, `"checks":[]`, so the renamed macOS check blocks no merge. `gh api .../rulesets`: one ruleset, `Automatic Copilot code review`, target branch; no tag rule.

The real run of this workflow at the head, `gh run view 51379631951` and the macOS annotations:

```text
preflight (3.12) success; preflight (3.13) success; cross-platform (windows-latest) success
macos cancelled, 0 steps, 16:17:51 to 16:32:52: "The job was not acquired by Runner of type hosted even after multiple attempts"
tag-release skipped; publish-requirements-site skipped (event pull_request)
run conclusion: failure
```

So `continue-on-error` does not keep the run green when no runner takes the job. `tag-release` reads only its `needs`, so this does not hold it. A push to `main` with this workflow has not happened yet: that part rests on the job graph.
`CONTRIBUTING.md` step 6 says the same as the graph.

## D3. Version 0.21.0 and its release notes

SHA `b897228`. `release.py`, then `uv build --out-dir <scratch>/r4/dist <worktree>`:

```text
pyproject 0.21.0, uv.lock ['0.21.0'], uv lock --check exit 0
docs/spec/okf-schema.md, okf-kb.md, okf-rec.md: | **Tool version** | 0.21.0 |
release_notes.py --check: exit 0, release-notes: docs/releases-notes/2026-12-23-v0.21.0/release-notes.md ok
release_notes.py --prepare v0.21.0: exit 0; output == the notes file: True
release_notes.py --prepare v0.22.0: exit 1, ... found 0   (control)
one folder for 0.21.0, dated today
built okf_schema-0.21.0.tar.gz and okf_schema-0.21.0-py3-none-any.whl
```

Links, checked at the head since the tag does not exist yet (`gh api .../contents/<path>?ref=<head>`, HTML): the three pages exist, and the anchor `#choose-the-example-of-the-html-report` is in the rendered configuration page.
Claims: the entry, the warning and fallback, the coloured, numbered and marked excerpts and the Pygments dependency agree with D6 and claims 2 to 6 and 9. "The default colours suit a light one": `viewer.css` and the embed guide, section 8, say light only, and give the dark settings. Commits since `v0.20.0`: the feature, its fix and changelog, the CI change, the version and the notes; CI is rightly left out (guideline rule 3).

## D4. The release tooling would tag 0.21.0 on merge

SHA `b897228`. `release.py` calls `tag_release` of the real `scripts/version.py` (what `tag-release` runs), reading the real remote, with `git push` intercepted:

```text
--tag-before 24c205b   INTERCEPTED, not run: git push origin HEAD:refs/tags/v0.21.0   returned v0.21.0
--tag-before b897228   Project version unchanged; no release tag needed.   returned None   (control)
remote v0.21.0: '' ; local v0.21.0: '' ; remote main: 24c205b
publish.yml version tests: tag v0.21.0 == v<pyproject>: True; lock agrees: True
```

Nothing was tagged, pushed or published. `publish.yml` itself was not run.

## D5. The PR description carries the same notes

SHA `b897228`. `release.py`, on `gh pr view 99 --json body,headRefOid`:

```text
PR head b89722857240cbc5447e2b3b7f9da33c593c3ba6
notes file found verbatim in the description: True | times: 1
block from '## New Features' to '## Type of Change' == notes file: True
```

Only this and the three lines below were judged on the description.

## D6. The feature behaves as verified

SHA `b897228`. `git diff --stat 0b9e655 b897228 -- src tests docs/source skills examples requirements justfile scripts CHANGELOG.md`: empty. The whole interdiff is `ci.yml`, `CONTRIBUTING.md`, the notes file, three spec rows, `pyproject.toml` and `uv.lock` (version only).
The wheel of D3 installed in a clean Python 3.13 environment (`okf-schema==0.21.0`, `pygments==2.21.1`), then the earlier pass's probes:

```text
probe-r3/matrix.py     exit 0, 251 PASS lines, 121 generate-report runs, FAILS: []
                       (lint and validate with and without the entry; init --force keeps the entry, a new project writes none)
probe-r3/excerpts.py   8 cases RESULT PASS, FAILS: []
probe-r3/own.py        StRS-...-OKFREQ-001 and StRS-...-CORE-001: exit 0, "it has no code marker. The report shows SwRS-OKFSCHEMA-CORE-001 instead."
```

The browser colour checks and the screenshots were not redone: no file they exercise changed. No new or changed image to open.

## Wording

Wording: Known gaps: "No hosted runner acquired the macOS CI job at `0b9e655`, and the job no longer blocks a release." -> "No hosted runner acquired the macOS CI job at `0b9e655` or `b897228`, and the job no longer blocks a release."
Wording: Known gaps: "**UNVERIFIED:** how GitHub marks the macOS job when no runner ever takes it. No release waits for it either way." -> "At `b897228`, with no runner for it, GitHub marked the macOS job cancelled and the whole CI run failed. No release waits for it."
Wording: Test plan: "- [ ] CI green at `b897228`" -> "- [ ] CI at `b897228`: Linux and Windows passed; no runner took the macOS job, so the run shows failed"
