# Pin the update tool, serve released plugins, close PlantUML scan gaps

## Goal

- The maintainer who runs `just update` runs a version of `npm-check-updates` that the lock file pins.
- A person who installs the plugin in Claude Code or Codex gets the skills and scripts of the last
  release, as its version label says, not those of the current `main` commit.
- A person who draws PlantUML with their own JAR is protected from a diagram that reads a file
  outside the workspace through a form the check misses today.

Destination: batch-16, merged before the version commit of 1.19.0.

## Sources

There is no `02-answers.md`: the source is `intake/request.md`. The owner decided one thing, the
destination. The choices below marked "proposed" come from the intake's proposals or from the code;
the two that need the owner are in "Questions".

File names and behaviour were rechecked on `main` at `1b846272`. All three points are still there.

## What changes

### 1. The update tool

- `package.json` and `package-lock.json`: `npm-check-updates` becomes a dev dependency (proposed;
  the intake allows this or an exact version). This change request is the permission the
  constitution, section 5, asks for to add it, and no other dependency changes. The lock file also
  pins its checksum, which an exact version on the command line does not. The version read on
  2026-12-27 is 23.1.1, which has no dependency of its own and accepts Node.js 24.15 or later.
- `justfile`, recipe `update`: the three `npm exec --yes --package=npm-check-updates -- ncu` calls
  (root, `examples/embed-vite`, `.github/release-tools`) become `npm exec --no -- ncu`, with their
  options unchanged. `--no` refuses to download: without installed dependencies the recipe stops on
  its first `ncu` call, before it removes anything.
- The first call upgrades the pin of `npm-check-updates` like any other, so the two later calls use
  the version just locked.
- `CONTRIBUTING.md`, "Dependency Updates": one sentence says the tool is a locked dev dependency and
  that `just dev` must have run first.

### 2. The Claude Code and Codex catalogs

This section assumes the recommended answer to question 1.

- `.claude-plugin/marketplace.json`: `"source": "./"` becomes
  `{"source": "github", "repo": "gsemet/markdown-okf-schema-studio", "ref": "v1.18.0"}`.
- `.agents/plugins/marketplace.json`: the `local` source becomes
  `{"source": "url", "url": "https://github.com/gsemet/markdown-okf-schema-studio.git", "ref": "v1.18.0"}`,
  the form the Codex documentation gives for a plugin at a repository root. `policy` and `category`
  stay.
- `v1.18.0` is the last release at the time of writing, and its tag holds both hosts' plugin
  manifests. If another version is released first, use its tag.
- `scripts/version.py`: setting a version also sets `ref` to `vX.Y.Z` in these two catalogs, in the
  same version commit. Both files join the paths that must have no uncommitted edit and that are
  committed. No other key changes and line endings stay LF. The Copilot catalog keeps its own tag
  and its own workflow.
- `test/build/test_plugin_manifests.py`: each of the two sources must name this repository and the
  tag `v` + the version of `package.json`. The checks that expect `"./"` go.
- `test/build/test_release.py`: its test repository gains the two catalogs.
- `test/shared/writingSkillExamples.ts`, `installWritingSkill`: it joins `plugin.source` to a path,
  so it breaks when the source is an object. It must check that the source names this repository,
  then copy `skills/` from the checkout under test. It must not download the released tag: the tests
  that use it (`test/walks/delivery.test.ts` and
  `test/integration/acceptance/rendering-core.acceptance.ts`) prove the skill at the head.
- `CONTRIBUTING.md`, "How to Release": step 3 lists the two catalogs among the updated files. It also
  says that between the merge of the version PR and the creation of the tag, a new install from
  these two catalogs fails, and that a red release run extends this until a version is tagged.
- `README.md`, "Usage with coding agent": one sentence says that the Claude Code and Codex installs
  serve the last release.

### 3. The check before the PlantUML JAR

The intake asked for the behaviour of PlantUML to be tested first. It was read in the source code of
PlantUML 1.2026.8, the version the requirements name; no JAR was run, so C6 asks for that proof.

| Form | What PlantUML 1.2026.8 does | Check today |
| --- | --- | --- |
| `!includeurl ../x.puml` | Same code as `!include`: a name that is not `http://`, `https://` or `<...>` is read as a file | Missed |
| `!include"../x.puml"`, `!include../x.puml`, and the same with `!import`, `!includesub`, `!include_many`, `!include_once` | The space after the word is optional | Missed |
| `<img src=../x.png>`, `<img src="../x.png">` | Reads the file | Missed |
| `<img ../x.png>` (a space, not a colon) | Same pattern as `<img:...>`: reads the file | Missed |
| `sprite $name ../x.png`, `sprite $name ../x.zip~entry` | Reads the image or the archive | Missed, see question 2 |

In `src/core/render/plantUmlIncludes.ts`:

- The include line accepts `!includeurl`, and white space after the directive becomes optional
  where PlantUML makes it optional. `!includedef` stays out: it names a definition, not a file. A
  word that only starts like a directive (`!includefoo`) is not an include.
- The image scan accepts `<img` followed by a colon or white space, with or without `src=`, white
  space around `=`, quotes, and `vspace` or `valign` attributes. When a tag can be read in two ways,
  each candidate name is checked, and one refusal refuses the diagram.
- Every new form follows the existing rules: a path inside the workspace passes, one outside is
  refused with the existing message, a computed one is refused as computed, an `http(s)` URL passes,
  a `file:` URL is refused, and a file included with `!includeurl` is followed into its own includes.
- The scan stays linear on long lines.
- If the owner accepts question 2, `sprite NAME PATH` is checked like an image: the file only, cut at
  the last `~` for an archive. A `jar:` name and a sprite written in the diagram name no file.
- The comment of `findEscapingPlantUmlInclude` lists the forms it now checks.

The built-in engine (the default) is not touched: it still refuses `!includeurl`.

### Requirements, changelog and evidence documents

- `SwRS-MDOKFSTUDIO-DIAG-048`: S2 gains rows for the new forms, and its verification notes say
  what C6 proved.
- `SwRS-MDOKFSTUDIO-DELIV-003`: the normative text, S1 and S2 say that all three catalogs name a tag.
- `SwRS-MDOKFSTUDIO-DELIV-004`: S1 and S2 include the two catalogs' `ref`.
- No StRS changes. `requirements/tiers/log.md` gets a dated entry; run `just requirements-update`.
- `docs/security-evidence.md`, "PlantUML": the line on refused includes names the image forms too.
- `CHANGELOG.md`, `## Unreleased`: a line for the PlantUML fix and one for the plugin installs. The
  update tool gets none.

## Out of scope

- The Copilot catalog, its tag, its branch and its workflow.
- Plugins already installed: Claude Code replaces its copy only when the version changes, as today.
- Other unpinned tools, and Python dependencies.
- PlantUML's own security profile and the `useJar` and `jarPath` settings.
- `%load_json`, `!theme` and `!define` handling.

## Evidence

- **C1**: `package.json` and `package-lock.json` hold `npm-check-updates`, and no recipe of the
  `justfile` holds `--package=npm-check-updates`. A test reads the shipped `justfile` and
  `package.json`.
- **C2**: `just update` run in a disposable worktree uses the locked `ncu` for its three calls. With
  `node_modules` absent it stops with an error, and `package-lock.json` is still there. The upgrades
  it makes are not part of the pull request.
- **C3**: the shipped Claude Code and Codex catalogs name this repository and the tag of the
  `package.json` version. The test fails on a changed copy with `"./"`, a branch, another repository
  or another version.
- **C4**: in the test repository, `scripts/version.py` moves both `ref` values in the version commit,
  and refuses when one of the two catalogs has uncommitted edits.
- **C5**: with the catalogs of the branch, a real install in Claude Code and one in Codex, each in a
  temporary profile, give the `skills/` folder of the tag `v1.18.0`, byte for byte.
  `claude plugin validate . --strict` passes. If a host cannot be run, the report says so: the check
  is then missing, not passed.
- **C6**: PlantUML 1.2026.8, started as the extension starts it (same security profile and allowed
  folder), is given each form of the table with a file outside the workspace, without the check. The
  report says for each whether the file is read. A form it does not read is still refused, and the
  requirement says it is a precaution.
- **C7**: for each form, unit tests in `test/core/render/plantUmlJarIncludes.test.ts` show the outside
  path refused, the inside path accepted, a computed path refused as computed, a URL accepted and a
  `file:` URL refused. They fail on the code before the change for the outside paths.
- **C8**: for at least `!includeurl` and `<img src=...>`, no process starts when the path is outside,
  and the diagram shows the message.
- **C9**: a file included with `!includeurl` that itself includes an outside file is refused.
- **C10**: lines of 100,000 repeated `<img ` or `<img src=`, and `!includeurl` followed by 100,000
  spaces, are checked in under a second each.
- **C11**: `!includedef`, `!includefoo`, and plain text holding `<image` or `img src=` outside a tag
  are not refused.
- **C12**: the tests that install the writing skill still read the `skills/` folder of the checkout.
- **C13**: `just check` passes on the rebased head, and the pull request CI is green.

C5 and C6 need tools CI does not install. They are done once, by the Verifier, on a machine with
Claude Code, Codex and Java.

## Questions

1. **Which tag do the Claude Code and Codex catalogs name?** Recommended: the release tag `vX.Y.Z`,
   set by the version commit. It is a small change and the tag holds everything both hosts need. Its
   cost: the tag is created only after the release run on `main` (20 minutes for 1.18.0), so new
   installs fail during that time, and for longer if the run is red. The alternative is the Copilot
   tag, which exists before the merge. It has no such gap, but its content lacks both hosts'
   manifests, so the publication script and package would change just before 1.19.0.
2. **Does this change also check `sprite $name path`?** It is a third form that reads a file, found
   while checking the two of the intake. Recommended: yes. It is the same check, in the same file,
   and leaving it out would leave the promise broken by a known form.
