# Answers

## 2026-12-11, recorded by the Chief of Staff

The owner approved this item in the performance rework group ("Les 3 reprises de performance P1, avec `edit-mode-restyle` et la mesure des blocs visibles, qui touchent le même code." => "ok") and said: "je te laisse finaliser et planifier" (I let you finalize and plan).

Settled by the Chief of Staff (routine):
- Source of facts and figures: the accepted study report `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/3-done/592-performance-analysis/04-study-report.md`.
- No visible behaviour change other than speed, and the end of unwanted page reloads. A change of what the user sees or can do is a question, not a default.
- The target is the study's threshold for the journeys this item touches; where it cannot be reached by this item alone, the specification states the figure to improve and how it is measured before and after, with the campaign tools CR-593 brings (`just perf-campaign`). No new blocking threshold in CI.
- It runs after the web embedding change requests (CR-594 to CR-597), which change the same session and page code: the specification names behaviour and seams, not line numbers, and covers the web host as well as VS Code.

## Settled by the Chief of Staff under the delegation of the user (2026-12-11)

- Order: stop-reloading, then source keystroke, then comment save, in series after CR-594 to CR-597; CR-593 is a dependency.
- The after figure is reported against the before figure; no minimum gain is required.
- make-a-page-patch-cost-follow-the-change is not planned: it comes after this one.
