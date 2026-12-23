Short name: `local-check`

Split from `normal-cr-in-40-minutes-to-green-ci`; the owner's answers there (cycle-40-Q1, Q3 and Q4, 2026-12-23) hold here. Measures: `evidence/measures.md`.

1. cycle-40-Q3: **Local gate before the push.** A. The repaired `just check`, once before the push; the green pull request CI at the same commit counts as `just preflight`. The owner agrees to the change of section 4 of the constitution this needs.
2. cycle-40-Q4: **Agent cycle.** B. Nothing moves to chantier; only this project's files change.
3. local-check-Q1: **Grilled enough?** A. Specify, for the running batch, on the restatement of 2026-12-23, which said: `just check` ends with the node of scoop and of fnm; a hung test is stopped and named, with its Chromium processes; the release adds the pull request number to the changelog lines, as it does the SHA (the Griller's proposal, shown to the owner as such); `log.md` is put in form during the rebase, before the push.
   Destination: running batch batch-16.

Spec critic: yes. It changes the constitution, the completion gate and the release step that writes the changelog.

## After the spec critic (2026-12-23), for the writer's next run

Record fixes:

- Question 2 of the specification: add that GitHub links no pull request for 2 of the 12 lines of `## Unreleased` (`ee6c3ad6` of #764, `81e1786b` of #768) and for 17 of the last 70 commits of `origin/main` (counts of the critic).
- Section 4: state the second defect. The commit `git blame` gives for a line may belong to a later pull request: `CHANGELOG.md` line 15 at `ea6babe6` (CR-663, `PR #781`) blames to `1a2297ed`, which GitHub links to #787 (checked by the Griller).
- "Out of scope": name the files shared with `normal-cr-in-40-minutes-to-green-ci` (`ci.guidelines.md`, `CONTRIBUTING.md`, `AGENTS.md`, `justfile`); the second to ship rebases on the first. Evidence 1 says "the jobs that run `unit`" instead of naming them.
- `projects/markdown-okf-schema-studio/project.md` of the planning surface also says "Completion gate: `just preflight`". It is outside the repository: the Chief of Staff updates it once this change is merged; the specification says so.

Decided by the Griller, technical, no owner's answer (the owner is told and may change them):

- Time limit of a test file: 20 minutes, one constant, above the longest own timeout of a test in the four suites (15 minutes in `cfmSpec.browser.test.ts`). It closes question 1.
- A hung test means the Node suites only, not the Python tests of `release-tests`. It closes question 4.
- After a rebase, only the step that puts `requirements/tiers/log.md` in form runs, not the whole `just requirements-update`, whose lint takes minutes. The specification says which command. This is what local-check-Q1 says ("`log.md` is put in form").

Still open, for the owner: the guard against a wrong or missing pull request number (with questions 2 and 3), whether the version pull request keeps its local `just preflight`, and whether the forge's rebase action stays allowed for a branch that changes the log. Keep them as questions.

Changed by the Griller (2026-12-23), after the writer's question 5: the time limit of a test file is 30 minutes, not 20. With the web host bundle built, `test/host-web/editEqualityInChromium.test.ts` took 852 to 994 s in four local runs of batch-16, and its own timeout is 60 minutes. The proof that the limit stops no sound file stays. It closes question 5.

## Owner's answers after the critic (2026-12-23)

4. local-check-Q2: **Guard for the pull request number.** A. The release script writes what GitHub gives, prints for each line the number and the title of its pull request, and lists apart the lines with none. Whoever runs the release compares them and corrects or adds numbers by hand in the version commit; the lines of a stack released with its version pull request on top are handled the same way. The release is never blocked for a reference.
5. local-check-Q3: **Local `just preflight` of the version pull request.** B. It keeps it: the release texts keep their current gate. The general rule does not apply to the version pull request, and the texts say so.
6. local-check-Q4: **The forge's rebase action.** A. Not for a branch that changes `requirements/tiers/log.md`, which is rebased locally; allowed for the others.

No question is left: the writer moves these answers, and the 30-minute limit, to Decisions and removes the questions.
