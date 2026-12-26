# Answers

Short name: `guideline-form`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

Decided by the Chief of Staff from the request and Studio's audit (section G of its audit report), told to the user, who had no question to answer:
- Edit the maintained copy `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` only; refresh the installed copy with `okfreq init --force`.
- Generic text only: no rule or name that belongs to Studio. A project guideline may specialise each rule.
- Form of a requirement, per tier: title (present tense, short, no imperative, no final period), statement (one EARS sentence, one SHALL, one named subject), user need (StRS only), where the rationale lives in each tier, no implementation detail in title or statement unless it is the requirement itself.
- A scope is a product capability, not a test group nor a process.
- A standard the product relies on: the library is presumed conformant, only additions and deviations are specified, known deviations are listed, examples of the standard are linked as evidence.
- Existing requirements do not become wrong: this is guidance for new and edited ones.
- This CR lands before `wording-checks` (whose rules mirror this text) and `conformance-view` (whose fields it will name); it does not describe features that do not exist yet.

Destination: running batch batch-03.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval:
Q1 the two corrections are confirmed, and the imperative or noun titles in the commands people copy (README, how-to, tutorial, `operations.md`, `okfreq new` help) are changed in this CR too.
Q2 yes: one sentence, such requirements go in an `apart: true` scope, never in a product scope.
Q3 the standard and its version are named in the scope's `description`, and the test that runs the examples is linked from the project guideline (`conformance-view` later gives the standard its own field).
Q4 confirmed: the reason is in the parent StRS, the choice of a behaviour in `tiers/log.md`; no rationale section in the SwRS.
No question is left: update the specification to say so.
Spec critic: none (guidance text).

Specification approved by the user (2026-12-26): "Les deux". The user merges the PRs.
