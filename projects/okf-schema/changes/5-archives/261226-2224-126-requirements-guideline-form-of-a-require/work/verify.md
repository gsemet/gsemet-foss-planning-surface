# CR-126 verification, first full pass

Result: VERIFIED (C1 to C11)
Head: de93a04a0551191caa001067c5f4bd84eb8bf3bb
open: none

## Sources of proof

- Flows: `work/verifier/flow.py` (output in `work/verifier/flow-all.log`), with wheels built from `git archive` of the head and of the base `d9831ec`, run with `uvx --python 3.12` in throwaway repositories under `work/scratch/verify` (removed after the pass). "Before" for C6 is `okf-schema==0.21.0` from the package index (`okf-schema --version` printed `okf-schema, version 0.21.0`).
- Long gate, not rerun: `work/gates/20261226-210058.log`, first line `gate CR-126 branch chantier/batch-03/cr-126-requirements-guideline-form-of-a-require head de93a04a0551191caa001067c5f4bd84eb8bf3bb`, last line `result: pass at de93a04a0551191caa001067c5f4bd84eb8bf3bb`; `handoff CR-126` shows the long gate box checked.
- Forge: `gh pr checks 103 --repo gsemet/okf-schema` prints `no checks reported on the '...cr-126...' branch` (exit 1); `gh pr view` gives head `de93a04a...`, base `chantier/batch-03/cr-124-...`, draft. No CI proof exists for this stacked PR.
- One test was run by me, as the CR adds it (C2).
- Images: none captured, none looked at.

## Claims (judged at de93a04)

C1: PASS. `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`: the headings read `... Granularity | Scopes | Form of a requirement | Standards the product relies on | Identities ...` (also in the installed copy, C5). Each rule, quoted:
- decision 3, title: "**Title:** short, not an imperative ("Export the rows"), no final period." with the table row "Present tense, says what someone obtains" / "Present tense, says what the software does";
- decision 3, statement: "**Statement:** one sentence in an EARS form (always true, `When`, `While`, `Where`, or `If … then`), with exactly one `SHALL` and one named subject. Use the same name for the same subject everywhere.";
- decision 3, user need: table row "The need behind the statement, in the stakeholder's words, without a solution | None" (SwRS);
- decision 3, rationale per tier: row "Rationale | `### Rationale and constraints` | No section of its own: see below";
- decision 3, implementation detail: "no function, class, file or internal message name and no internal value in the title or the statement. ... It stays when it is the requirement itself";
- decision 4: "A scope is a capability of the product, named as its users would name it. It is not a test group or suite, nor a process.";
- decision 5: "presume that it conforms. Do not restate the standard as requirements." / "Specify only what the product adds to the standard and where it deviates from it." / "List the known deviations. Each is written in the requirement that describes the behaviour, and names the standard, its version, the section or example concerned, and what the product does instead." / "a test that runs an example of the standard carries the `@tests_req` marker of the requirement that specifies the addition or the deviation.";
- decision 6: "These rules guide the requirements written or edited from now on. An older requirement stays valid and is not rewritten only for its form.";
- decision 11: "puts them in a scope marked `apart: true`, never in a product scope.";
- decision 12: "Name the standard and its version in the `description` of the scope that relies on it, in `config.yml`." / "The project guideline links the test that runs the examples of the standard.";
- decision 13: "**Rationale of a SwRS:** its reason is the user need and the rationale of the StRS it derives from. Why a behaviour was chosen or changed goes in the `tiers/log.md` entry that names the SwRS. Do not add a rationale section to a SwRS."
The table's statement that `okfreq new` writes `description` under `### Normative behavior` holds for both tiers (C5 output).

C2: PASS. `pytest tests/test_skill_resources.py::test_packaged_guideline_teaches_scopes_form_and_standards` in a copy of the head (package read: `<scratch>/h/src/okf_schema/__init__.py`): with the head guideline `1 passed`, exit 0; with the guideline of `5bfe42a` in its place `1 failed`, exit 1, `At index 1 diff: 'Identities' != 'Scopes'` (`test_skill_resources.py:463`). Its phrase list covers each new bullet and table row. Gate log line 4647: PASSED.

C3: PASS. In the lines added by `git diff -U0 d9831ec HEAD` to the shipped guideline, a case-blind search for `studio|follows|conformance view|wording|check|<n> words/characters|limit` gives three hits, all generic: "(names of subjects, limits, extra sections)", "a limit the user relies on", "also follows the "Known issue" rule" (the verb, not a `follows` entry). The examples use only "a reader", "the service", "the export". No numeric limit, scope or actor of a given product.

C4: PASS. `git diff --numstat d9831ec HEAD`: `62 0` for each of the three guideline copies (no line removed). Against `5bfe42a` it is `66 2`: the two replaced lines are the "Native OKF bundle" bullet changed by `cfd4270` (the junction fix below this CR in the stack), not by this CR. In "While editing" and "Tier-specific authoring formats" the only additions are three pointers ("The form of each is in "Form of a requirement".", "What a scope is: see "Scopes".", "For the title, statement, user need and rationale of each tier, see..."). Read whole: no existing rule is contradicted.

C5: PASS. Head wheel, empty folder, `okfreq init`: `Guideline installed: <scratch>\e\.agents\requirements\guidelines\requirements.guidelines.md`, exit 0, with the three sections; `base.schema.yaml` has `title: ... description: 'Short present-tense name of the requirement: no imperative, no final period.'` (base wheel: "Short, imperative summary of the requirement.").

C6: PASS. 0.21.0: `okfreq init requirements`, `new strs "Export report"`, `new swrs "Write CSV"` (both imperative), committed. Head `okfreq init requirements --force`: `Guideline replaced`, exit 0. SHA-256 of the 9 files before and after: none added or removed, changed only `requirements/guidelines/requirements.guidelines.md`; `config.yml`, the three schemas, `tiers/index.md`, `tiers/log.md` and both requirements identical; `git status --porcelain` shows that one file. `okfreq validate requirements`: `2 requirements, 0 errors, 0 warnings`, exit 0, identical with 0.21.0 before, head before the init and head after.

C7: PASS. Gate log line 4391: `test_repository_guideline_is_the_installed_shipped_text` PASSED. Also by hand: the repository copy and the example copy are the same blob `774743374d6a1fad5d7f7592ba3dd534375088c4`, which is the `git hash-object` of the file written by head `okfreq init` (C5) and by `init --force` over 0.21.0 (C6). It differs from the shipped text by the `@implements_req` marker line only. The example's `base.schema.yaml` equals the one head `init` writes.

C8: PASS. Head `okfreq install-skills <scratch>/s/k` installs `okfreq`, `okfreq-gardening`, `okfreq-setup`. `okfreq-setup/SKILL.md:45`: "| Scopes | The product's capabilities, named as its users would name them. Top-level feature folders can suggest them; test groups, suites and processes are not scopes. 6 to 20 scopes, `id_token` in upper case, at most 12 characters |"; "test groups or suites if they exist" is absent, and no other installed file proposes test groups as scopes. Gate log line 4635: setup skill test PASSED.

C9: PASS. The CR's own commit (`git diff d9831ec HEAD -- requirements/tiers`) touches only `SwRS-OKFSCHEMA-OKFREQ-002.md` (adds S5, its scenario entry and the generated `tested_in_files` line; nothing removed) and `log.md` (entry under `## 2026-12-26`). Against `5bfe42a`, `SwRS-OKFSCHEMA-CORE-010.md` and `-OKFREQ-014.md` also differ: both come from `cfd4270`, an earlier change of the stack, not from this CR. Gate log lines 11 to 16: `okfreq lint requirements --check --check-links --project-root .` gives `0 indexes would change`, `0 requirement OKF projections would change`; `okfreq update-coverage requirements --check` gives `0 files would change`.

C10: PASS, from the gate log at de93a04: ruff, ty and mypy pass, release notes `ok`, `2472 passed, 16 skipped`, examples refreshed, `sphinx-build -W` `build succeeded.` What did not run on this machine (Windows), with the reason the log gives: the 16 skips are all `Acceptance tests run the installed POSIX console scripts`; `requirements-use-case-diagram.svg is byte-exact on Linux only: do not commit the one written on this system.` (not in the diff, worktree clean). CI does not run on this PR, so the POSIX acceptance tests have no run at this head.

C11: PASS. The eight commands of the four files, extracted from the head and run in order: each exit 0, each writes `## <title>` as heading, none ends with a period: README.md:267 "A user exports a portable report"; how-to:49 the same, :58 "The export writes the selected rows as CSV"; tutorial:187 "A user exports portable reports", :190 "The export returns the selected rows as CSV", :440 "An empty selection returns an empty CSV string"; operations.md:14 "A user exports portable reports", :17 "The export returns CSV". The ninth: `okfreq new strs --help` and `okfreq new swrs --help` both print `okfreq new strs "A user reads the requirement coverage"`. All are third-person present, none imperative. The three tutorial body headings equal the three command titles, in order. No old title is left in those files or `cli.py`. Gate log line 4920: `test_traceability_tutorial_runs_from_existing_feature_to_updated_contract` PASSED (not skipped).

## Note, no effect on the verdict

- Specification section 5 says the how-to's baseline paragraph gains the new points "in two or three sentences"; it gains them in one sentence. All three points are there.
- Before and after, as text: `work/verifier/evidence/before-after.md`.
