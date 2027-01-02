# CR-724 blocked after round 3 (2026-12-28)

Nothing committed, pushed or opened: no PR, no CI run. The worktree `batch-16-CR-724` is dirty
(all of rounds 1 to 3), on base 2567b41b, behind origin/main (which also edits `requirements/tiers/log.md`).

## Blocking (inspector-r3.json)

1. `plantUmlIncludes.ts:522`: an inner loop's `!endwhile`/`!endfor` ends the whole procedure body and drops its parameters, so an outside include built from a parameter passes. DIAG-048 S2 claims it is refused.
2. DIAG-048 line 73 says `~/x.puml` is refused unless the workspace holds it; the code refuses every `~/` include. Per the owner's rule: correct the row.

## Minor

- `!theme $theme` (theme set in a variable) is now refused as computed; it was accepted before.
- A note that only quotes `"%load_json"` is now refused as computed; it was accepted before.

## For the steering session to decide

Round 3 went well past the specification: about ten further bypasses fixed and the scanner split
into `plantUmlJarLines.ts` and `plantUmlJarReads.ts` (about 840 new lines). Two options:

- A. One more round: fix the two blockers and the two false refusals, keep the wide hardening.
- B. One more round that cuts back to the specification's forms plus the small bypasses of rounds 2 and 3
  (`~` hiding, `~/`, `::`, scheme names, inner `<img`), and files the deeper preprocessor cases
  (procedures, variables, indirect calls) as a follow-up change.

Sections 1 (update tool) and 2 (catalogs) passed review from round 1 on.

Not run yet: C2, C5, C6, the C12 walk, C13.

## Product bugs fixed in the worktree (one line each, for the Foreman)

- `<img::../x>` (extra colons) was not checked.
- A name starting `<` without a closing `>` was skipped as standard library.
- A `!define` word expanding to `src=` in an image tag was not checked.
- URL-like names (`zz:/../..`, `http:/../..`, `data:/../..`) that PlantUML opens as files passed, in every form.
- `!import` and `sprite` passed `http://../..`.
- An `<img` starting inside another tag was not checked.
- `~` hiding in image paths let a path climb out.
- `~/x` and `::x` includes were read as workspace folders.
- `!theme x y from ../..` passed; `!theme ../../x` with no folder was not checked.
- `<style file=../x>` was not checked, nor a sprite or style line after `%breakline()`.
- A reading directive after text PlantUML removes (before `@startuml`, `@append`) passed.
- A name continued over lines, or cut by a comment, passed.
- `!import` cut the name at `!`.
- A word defined later or given as a parameter in a procedure, function or loop body was not replaced.
- `%load_json` called through its quoted name passed.

## SwRS rows

- DIAG-048 `~/` row: to correct (not done).
