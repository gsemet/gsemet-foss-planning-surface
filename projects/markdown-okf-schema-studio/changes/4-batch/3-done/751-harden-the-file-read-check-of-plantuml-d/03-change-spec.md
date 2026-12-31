# Harden the file-read check of PlantUML diagrams

## Status

Not ready for a Coder: questions 1 to 3 at the end are open. This folder has no `01-intent.md` and no
`02-answers.md`; the only source is `intake/request.md`. It decides three things:

- the check of the files a PlantUML diagram may read is hardened, after CR-724, which is merged;
- it is done before the 1.19.0 release (owner, 2026-12-28);
- nothing about an unfixed case is published before the fix ships.

Everything marked "proposed" below is the Spec-writer's proposal, not a decision.

## Goal

A person who draws PlantUML with their own JAR or command can open a document they did not write,
and no diagram in it reads a file outside the folders the document may read. When Studio cannot tell
which file a diagram would read, it says so on the diagram and starts no process.

The built-in engine, which is the default, is not concerned.

## Confidentiality

This repository and the code repository are public.

- The exact cases are in the **private list**, on the owner's machine. The Chief of Staff gives its
  location to the Coder, the Inspector and the Verifier in their briefs, never in this folder.
- Until the fix ships, no case, form, count or reproduction goes in this folder (`work/` and
  `evidence/` included), a branch name, a commit, a pull request, a CI log or an issue. Reports name
  a case only by its position in the private list, with "pass" or "fail".
- Scripts, logs and probe output that hold a case stay beside the private list. This is an exception
  to the rule that a change request's folder holds its work.
- How the regression tests, which must hold the cases, are published is question 2.

## Today

Checked on `main` at `27cd6f626`:

- `findEscapingPlantUmlInclude` in `src/core/render/plantUmlIncludes.ts` checks a diagram before
  `src/core/render/plantUmlRenderer.ts` starts the JAR or the command.
- Its comment, the known limits of `SwRS-MDOKFSTUDIO-DIAG-048` and `docs/security-evidence.md`
  already say publicly that deeper preprocessor forms, such as procedures, variables and indirect
  calls, are not covered.
- The cases of the private list were run again on this commit: the check still accepts them. What
  PlantUML does with them was read in the source of PlantUML 1.2026.8, not proved with its JAR.

## What changes

### The check (`src/core/render/`)

- Each case in scope (question 1) is refused before any process starts, in the diagram itself and in
  a file it includes, in a workspace and with restricted reads.
- Proposed: follow a construct only when that is simple. When a file read depends on a construct the
  check cannot follow, refuse the diagram as not checkable. CR-724 tried to follow every form and
  took that code out again after review.
- Proposed: such a construct alone refuses nothing. A diagram that uses it and reads no file through
  it is still drawn.
- The existing messages are reused, with no new text: "is outside the workspace folder and was not
  read", "is computed and cannot be checked" and "could not be checked".
- Everything the check refuses today stays refused.
- The existing bounds on depth, number of files, scans and scanned text stay, and the check stays
  linear on long hostile lines.
- `plantUmlIncludes.ts` has 754 lines and the limit is 800, so new code of any size goes in a new
  module of the same folder. The file-size baseline gets no new entry.

### Tests

- `test/core/render/plantUmlJarIncludes.test.ts` (898 lines, limit 1,500), or a new file beside it,
  covers each case in scope and its harmless counterpart. When it is published depends on question 2.
- The last narrowing made in CR-724 has no test that guards it. This change adds one, under the same
  confidentiality rule.

### Requirements and documents

- `SwRS-MDOKFSTUDIO-DIAG-048`: scenario rows for what is now refused, and "Known limits" reduced to
  what is still not covered, in general words. Markers stay in the code and tests, and move with them.
- `requirements/tiers/log.md`: a dated entry; then `just requirements-update`.
- `docs/security-evidence.md`, "PlantUML": the sentence on deeper preprocessor forms matches the new
  behaviour.
- `docs/user/plantuml.md`: one sentence, if a diagram that was drawn is now refused as not checkable.
- `CHANGELOG.md`, `## Unreleased`: one `fix:` line that gives the effect for the user and no form.
- The writing skill does not change: it describes the built-in engine, not the JAR.

## Out of scope

- The built-in engine.
- PlantUML's own security profile, the environment and arguments the process gets, and the `useJar`
  and `jarPath` settings.
- Any change to a third-party JAR. No JAR is patched or instrumented to get round a platform limit.
- The update tool and the plugin catalogs of CR-724.

## Evidence

- **C1**: every case in scope is refused, and the renderer starts no process for it. The same cases
  are accepted on the code before the change.
- **C2**: each case in scope has a harmless counterpart, inside the allowed folder or reading no
  file, that is accepted; or the report names it as newly refused, by its position in the private
  list, for the Chief of Staff to confirm.
- **C3**: on the same generated inputs, `main` and the head are compared: nothing that `main` refuses
  is accepted by the head. The run includes the constructs in scope and also finds a deliberately
  weakened check, which shows it can fail.
- **C4**: the PlantUML diagrams of `test/`, `docs/` and `examples/` that `main` accepts are still
  accepted, and so are ordinary diagrams that use procedures, variables, loops and the standard
  library without reading a file outside.
- **C5**: an unmodified PlantUML 1.2026.8 JAR, started as the extension starts it but without the
  check, is given each case in scope with a marker file outside the workspace. The report says for
  each "read", "not read" or "not settled on this host". A case that is not read is still refused, as
  a precaution. "Not settled" is never reported as a pass.
- **C6**: long hostile lines and texts made of the constructs in scope are each checked in under a
  second, and the existing bounds still refuse what they refused.
- **C7**: the existing tests of `plantUmlJarIncludes.test.ts`, `plantUmlIncludes.test.ts` and
  `plantUmlRenderer.test.ts` pass with no assertion weakened.
- **C8**: before anything is pushed, the diff, the commit messages, the pull request text and this
  folder are read against the private list: they hold no more than question 2 allows.
- **C9**: `just check` passes on the rebased head, and the completion gate of `AGENTS.md` is met in
  the way question 2 settles.

C1 to C4 depend on the host, because path rules differ:

| Host | Check (C1 to C4) | JAR (C5) |
| --- | --- | --- |
| Windows | run | run; some cases cannot be settled there |
| Linux | run | run; settles the cases Windows cannot |
| macOS | not run, reported as such | not run, reported as such |

Public CI must not run C5, or any case, before the fix ships: its logs are public. The Linux row
therefore needs a private Linux machine (question 3).

## Questions

1. **Which cases are in scope for 1.19.0?** Recommended: the whole private list, with the "refuse
   what cannot be followed" rule above. The cost is that some harmless diagrams that compute a file
   name are newly refused. The alternative is to fix only the simple cases now and keep the known
   limit for the rest; it is smaller, but leaves the hole open in 1.19.0.
2. **How are the fix and its tests published?** The request forbids a reproduction in a commit before
   the fix ships, and the constitution (section 3) asks for a test that fails on the previous code in
   the same change. Recommended: prepare the change in the private fork of a draft GitHub security
   advisory, tests included, merge it just before the release and publish the advisory after it.
   GitHub runs no CI in such a fork, and `just preflight` on Windows runs only some stages, so the
   owner must accept that the full CI runs on `main` after the merge. The alternative is a normal
   pull request with the fix and a neutral text, and the tests in a second one after the release; it
   needs an exception to section 3, and the public diff still shows what was fixed.
3. **Which private Linux machine runs C5?** The owner's Windows machine had neither WSL nor a
   container tool when CR-724 was probed. Recommended: the owner allows WSL to be installed, or names
   a machine. Without one, the affected cases are refused as a precaution and reported "not settled".
