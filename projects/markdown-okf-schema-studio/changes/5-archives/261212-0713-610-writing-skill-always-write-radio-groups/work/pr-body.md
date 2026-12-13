## Summary

An agent following the writing skill wrote a radio group without list markers (`( ) A` / `(x) B` on
bare lines). Markdown merges those lines into one paragraph, the preview shows no radio and nothing
warns the reader. The skill now shows the one correct form and names the common mistakes.

## Deliverables

The skill gains a `## Radio groups` section with one complete example, written as a Markdown list:

````markdown
Rollout:

- ( ) Pilot first
- (x) Everyone at once
````

It also lists the common mistakes: no `- ` before `( )` or `(x)`, all choices on one line, `[ ]` or
`[x]` (a task list), and several `(x)` in one group.

## Changes

- `skills/writing-for-markdown-okf-schema-studio/SKILL.md`: the "Choices" row says the choices are items of a
  Markdown list; new "Radio groups" section; a pointer from "Taste"; a paragraph telling the agent to open
  `references/examples.md` for syntax without an example in `SKILL.md`.
- `references/examples.md`: a definition-list example, so every syntax the new paragraph names has an example.
- `test/core/render/writingSkill.test.ts`: line limit raised to 180; tests that the section, its example and
  its mistakes list exist and that the example renders one radio group.
- SwRS CORE-073, its dated entry in `requirements/tiers/log.md` and the writing-skill maintenance guideline are updated to match.

## Impacts

No renderer change and no visual change. Agents that load the skill write radio groups that render.

## Blast radius

Grade: 1. Shipped skill text, its test and requirement only; a plain `git revert` restores the previous
behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): seen failing first on the unchanged skill (5
      failures), then passing
- [x] Requirements: SwRS CORE-073 updated, `just requirements-update` run
- [x] Changelog: No user-facing change (a `docs` change adds no line)
- [x] Local gates at `49ebd02`: `just check` pass (its release-tests step run after installing its Python groups: 752 passed)
- [x] Review: approved at `c9d7510` (committed as `49ebd02`)
- [x] CI green at `49ebd02` (simulated jobs; the real VS Code jobs are skipped on a pull request)
- [x] Verified at `49ebd02`: the `SKILL.md` example renders one labelled radio group; the form without list markers renders none
