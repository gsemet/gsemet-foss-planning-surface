# CR-751 investigation: the file-read check
smallest change: a new module in `src/core/render/` that reads a diagram as PlantUML does wherever a read can come from, sees the reads the check misses today and refuses a target it cannot follow; `plantUmlIncludes.ts` calls it; tests with counterparts and the specification's documents. Renderer unchanged.
question Q1 (case A): for this case the text alone does not let the check tell that a read happens. (a) keep it as a known limit, in general words; (b) widen the scope: a stricter run mode of the renderer for diagrams with no confirmed local read; (c) refuse much more broadly. Recommended: (b) if the unmodified JAR confirms it, else (a).
risk R1, case A: the specification's goal is not fully met by the check alone (Q1).
risk R2, followed constructs: refusing every construct the check does not follow today would break diagrams that existing tests require to stay accepted.
risk R3, newly refused diagrams: some harmless diagrams will be refused; the owner accepted this, the user page and the report must say so.
risk R4, size limit: `plantUmlIncludes.ts` is close to its limit; the new code cannot go there.
risk R5, host: some cases cannot be settled on Windows; they are refused as a precaution and reported "not settled".
risk R6, private list: not written by the Investigator (write refused); the Coder needs it before coding.

## Basis

Everything here comes from reading the code and the PlantUML 1.2026.8 source. No check, probe or JAR was run, so no case is confirmed by execution.

## Files and entry points

- `src/core/render/plantUmlIncludes.ts`: `findEscapingPlantUmlInclude` is the entry. It holds the walks over the text, the per-line check, the follow-up of definitions and `examine`, the one place where a target is judged.
- New module in `src/core/render/`: the reading of the constructs the check must follow or refuse. It hands its targets to `examine`, so bounds and messages stay in one place.
- `src/core/render/plantUmlRenderer.ts`: the only production caller; it refuses before any process starts or any cached result is used. No change for the smallest change.
- `src/core/security/resource-policy.ts`: judges each target for the check. Other readers share it, so prefer a fix in the PlantUML modules; a change there needs its own tests.
- Tests: `test/core/render/plantUmlJarIncludes.test.ts` (or a new file beside it), `plantUmlIncludes.test.ts`, `plantUmlRenderer.test.ts`, `plantUmlFakes.ts`.
- Documents: `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-048.md`, `requirements/tiers/log.md` (then `just requirements-update`), `docs/security-evidence.md`, `docs/user/plantuml.md`, `CHANGELOG.md`. The writing skill does not change.

## Risks

- No size or value that other code measures from changes. Under Q1 (b) this is no longer true: the run mode is part of the render cache key, `SwRS-MDOKFSTUDIO-DIAG-016` and `DIAG-044` and `docs/security-evidence.md` state the current one, and the specification lists it as out of scope. A custom command may also not honour it.
- R2: following must stay limited to simple, single definitions. Anything else is refused only when a read depends on it.
- The check must stay linear on long hostile lines; the new module takes the existing bounds rather than adding its own.
- A test must guard the last narrowing of CR-724; the private starting notes hold candidates.

## Questions for the user

- Q1, above. The specification says both that every case in scope is refused and that a construct alone refuses nothing; case A cannot satisfy both with a text check.

## Evidence plan

Kind of change: a refusal behaviour. Nothing new to see on screen beyond an existing refusal message.

| Shows | Technique |
| --- | --- |
| C1, C2 | each case with its counterpart, a fake runner that records any process; the cases run against `origin/main` (accepted) and the head (refused) |
| C3 | differential run of `origin/main` and the head on the same generated inputs, plus a deliberately weakened check that the run must catch |
| C4, C7 | the diagrams of `test/`, `docs/` and `examples/`, ordinary diagrams using procedures, variables, loops and the standard library, and the existing tests with no assertion weakened |
| C5 | unmodified JAR where this Windows host can settle it; otherwise "not settled" |
| C6 | timing of long hostile lines and texts, under the specification's limit |
| C8 | diff, commit messages, pull request text and this folder read against the private list before the push |
| C9 | `just check` on the rebased head, then the completion gate of `AGENTS.md` |

Cannot be shown on this host: what PlantUML does with the cases that depend on another host's path rules. macOS is not run.

Scripts, logs and probe output that hold a case stay beside the private list, never in this folder.
