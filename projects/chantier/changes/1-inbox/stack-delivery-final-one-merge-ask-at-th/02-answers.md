# Answers

Grill of 2026-12-08, in French; the user's words quoted. The filed request is the scope.

1. continuous-stack-Q1, default mode of a stack batch: "Continu". The user is asked to merge the bottom part as soon as it is mergeable; the single final ask is chosen by word (for a night, for instance).
2. continuous-stack-Q2, how the mode is chosen and changed: "En le disant". The user says it at the go or during the batch ("passe en continu"), the Chief of Staff records it, `status` shows it. No `chantier.yaml` setting.

The names are `continuous-stack` and `final`. The user's standing preference: "il faut guider l agent pas trop le contraindre". Inbox `ready-crs-sit-in-draft-with-no-ask-parti` is material (the continuous side). Put any question of behaviour or scope under Open questions; implementation detail is yours.

## Answers to the writer's open questions (2026-12-08)

1. Releases in `final`: "Une seule fois". One ask when everything the user has to merge is ready; one per part only when CRs above a release cannot start without that merge.
2. A CR that cannot become ready in `final`: "Demander ce qui est prêt". Once no CR is working and none can start, one ask for what is mergeable, naming what is left out and why.
3. `continuous-stack`, one ready CR before the first stack: "Tout de suite". Asked as a one-PR stack ask once it is based on the default branch.

- Open question 1 (`final`, PRs above a release not yet mergeable), 2026-12-08: "Pas de 2e demande". The single ask names them as to merge after the release is published; the next report says when they can be merged. This CHANGES the specification.

## Spec-critic fixes for the writer (apply each, or say why not)

2. Say what the shape line's `alone asks` reads in `final` before the first stack (held until the
   stack's one ask), and add it to the tests (`stack_shape.py:39-48`, `topics/merge-series-stack.md:7`).
3. Name `scenario/run_scenario.py`, `scenario/README.md` and `tests/test_stack_shape.py` (they assert
   `alone asks: refused`) under "What changes"; reword "today's cases of `due` keep their output" to
   "except one ready CR before the first stack".
4. "This change adds no refusal" is not true: reword to "no new rail on an ask or a merge" and list the
   exits `order delivery` inherits and `judge --record`'s in `final`, or print a plain line instead (the
   user's standing word: guide the agent, do not constrain it).
6. State that this CR closes the inbox item `ready-crs-sit-in-draft-with-no-ask-parti`, and whether
   the shrunk-stack case (`the-last-cr-of-a-shrunk-stack-keeps-its-`) is covered with a test or left to
   that item.
7. Add CR-590's no-PR CR to the not-affected asks, and note the shared files (`orders_apply.py`,
   `order-verbs.md`).

## Answers to the spec critic's questions (2026-12-08)

- (1) A partial stack ask reaching the Chief of Staff in `final`: "Une ligne d'info". The Chief of Staff
  does not ask the user to merge; one information line in the next report, and it tells the Foreman the
  delivery is `final`.
- (5) Delivery of the closing cost eval: "Continu, le défaut". The eval uses the default; the first run
  after the merge is noted as not comparable with run 8 on asks and merges.
- (8) One CR or two: "Deux CRs". The one-PR ask first (this CR: decision 6, the short form counting as
  named, the `status` flag, the `alone asks` wording, the cards `stack`, `stack-outside`, `stack-asks`,
  `merge-stack-ready`); then `final` on top of it, in its own CR (the `delivery` field,
  `open --delivery`, `order delivery`, the `final` predicate, decision 7, the `status` delivery line,
  `stack-final`), which depends on this one.

## Scope of this CR

Only the `final` half of the split above. It depends on CR `continuous-stack` (`depends.json` once both are in the batch); its specification takes the one-PR ask as already there.
