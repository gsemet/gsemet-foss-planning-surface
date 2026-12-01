# Answers

Short name: `ldj`

Grilled by the Chief of Staff with the owner, 2026-12-01. The owner put this CR in batch-11
("local dev judge ... dans le batch en cours").

1. `ldj-Q1` (owner): "Yes, all 4 points". The agents' local rule becomes: (1) the tests of the
   touched files, then `just check` once before the push; (2) push after the first round, so CI
   judges while the review runs; (3) the reviewer reads the CI result and does not run the suites
   again; (4) a proof worth keeping is a test in the repository, with no long throwaway comparison
   unless the specification asks for it. The process guideline and its "Project bindings" (the
   "Visual evidence" and "Early heavy CI" rules) change to match, and the local headless visual run
   is no longer a gate.
2. `ldj-Q2` (owner): "Only if paths touched". On a pull request the visual jobs run only when it
   changes the page, the editor, the styles, the renderer or the visual tests (the paths are the
   specification's to list and prove). They always run on a push to `main`. A docs-only or CI-only
   pull request skips them, and the required checks must still pass on it.
3. `ldj-Q3` (owner): "Yes, measured". `just check` runs its independent steps at the same time,
   and pytest with pytest-xdist. The PR shows the time before and after on the same PC, and the
   output stays readable step by step (the failing step named, its log whole).
4. Related, in the same batch: `split-heavy-ci-jobs` (`ci-split`) splits the integration and
   stress jobs; `security-scan-ci-job` (CR-529) adds a CI job. All three edit
   `.github/workflows/ci.yml` or the justfile: the specification names the overlap.
5. Rulings of the Chief of Staff on the specification's open questions (2026-12-01):
   1. `viewer-graph` (1.7 min) stays on every PR.
   2. The parallel `just check` gets a new proposed SwRS in the CORE family.
   3. No throwaway draft PR. The skip case is proved by tests, then by the first docs-only PR
      after the merge, which the Chief of Staff watches.
   4. Yes: the before/after screenshots of a PR come from targeted runs or CI artifacts, not from
      a full local visual run. The guideline says so.
   Stack order: CR-529, then CR-530 (`ci-split`), then this CR.
