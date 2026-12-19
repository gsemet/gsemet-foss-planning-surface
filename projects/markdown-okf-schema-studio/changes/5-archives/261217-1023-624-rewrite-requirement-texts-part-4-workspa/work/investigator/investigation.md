# Investigation CR-624 (read only; worktree base = CR-631 branch)

## State at the base (measured)
- Parts 1, 2, 3, 3b are already in the base: restructure done (13 scopes, `requirements/id-mapping-2026-12.csv`,
  `scripts/check_requirement_wording.py` with `--strict`, its test, guidelines). So spec question 1 is moot:
  the only warnings left outside the three scopes are in `editing`:
  SwRS-EDIT-020 (61 words), EDIT-138 (83 words) = description-length; EDIT-139, EDIT-140 title-length (advisory).
  The two description-length ones must be reworded here ("Reworded outside the three scopes"), else `--strict` fails.
- Scope sizes now: workspace 11 StRS + 56 SwRS files, embed 2 + 25, delivery 4 + 35 (counts of files, spec says 10/55, 1/24, 3/33: the extra are
  likely retired/other lifecycle; the script skips retired).
- Whole bundle: 709 checked, 149 warnings. Per scope (rule: count): delivery one-shall 18, description-length 13, title-length 7, implementation-detail 4;
  embed one-shall 20, description-length 1, title-length 14, title-imperative 1 (StRS-EMBED-001); workspace one-shall 21, description-length 22,
  title-length 21, implementation-detail 3. These are the "before" numbers (raw output: work/scratch/w.txt, run with the clone's `.venv`; the worktree has no
  `.venv` yet: `just dev` first, `uv run` in the worktree failed on `ruamel`).
- No approved StRS in workspace/embed/delivery (grep of `lifecycle: approved`); section 4 is "none", exception file stays empty. Approved StRS exist in
  other scopes (diagrams, editing, gfm...), but none fails the two blocking rules at the base.

## Files and entry points
- Texts: `requirements/tiers/{strs,swrs}/{workspace,embed,delivery}/*.md` (ids WORK-, EMBED-, DELIV-; old ids via the CSV).
- Script `scripts/check_requirement_wording.py` (108 lines): `main` parses `--strict` by hand (`args`), prints summary
  `requirement wording: N requirements checked, W warnings (advisory)` (line ~101), STRS rules `STRICT_RULES`. Needs: `--exceptions PATH` option,
  default `scripts/requirement-wording-exceptions.txt`, parse errors `<file>:<line>: <detail>` exit 1, summary with exception count and wording for blocking vs warn.
- New file `scripts/requirement-wording-exceptions.txt` (header comment only).
- `justfile` line 267 (`requirements-lint`): add `--strict`.
- Test `test/build/test_check_requirement_wording.py`: `test_the_shipped_bundle_runs_with_exit_0_and_a_summary` pins the summary regex ending `(advisory)`
  (must change with the new summary line); `test_the_known_imperative_titles_are_flagged` asserts EMBED-001 is flagged (will fail once reworded: move to prepared
  text; the 4 REVIEW titles already moved to prepared texts); `test_bundle_skips_retired_and_summarises` pins `... 2 warnings (advisory)`;
  `SPLIT_PARTS` test (shipped ids, stays). Add: justfile `--strict` case (fails at base), no-SHALL, 60 words, exception, malformed-line cases, shipped strict exit 0.
- Texts saying "warnings advisory/not blocking": `docs/how-we-test.md:390` (the "What is not enforced yet" bullet, to remove/replace) and the `requirements-lint`
  command list near it (`test/site/howWeTest.test.ts:127` reads the recipe commands: check that it still matches after `--strict` is added to the line);
  `requirements/guidelines/project.guidelines.md:280` ("advisory for now"; add exception-list sentence). `CONTRIBUTING.md`, `AGENTS.md`, `.agents/guidelines`: no hit for the wording checks
  (the "advisory" hits there are other topics: stress, npm audit).
- Markers: `scripts/check-marker-companions.mjs:68` `ACCEPTANCE_OUTSIDE_VSCODE` regex names DELIV-002, DELIV-003, TRUST-006, EMBED-001 (new ids): StRS-EMBED-001, DELIV-002/003 keep their ids,
  so no change unless a split touches them (StRS are never split). `scripts/marker-baseline.json` must not grow.
- `docs/security-evidence.md` cites TRUST-074, 075, 092..095, 098..101 by OLD ids? check which ids it uses now (search new ids from the CSV) when a SwRS is split; also `examples/embed-vite/`, `skills/`.

## Smallest change
1. Reword the three scopes in 3 commits (text + splits + markers), 2. editing EDIT-020/138 description shortened, 3. SwRS for the wording check via `okfreq new` (parent DELIV StRS of old CORE-007; spec Q2 picks it,
   proposal sound: the wording check is a check like SwRS-CORE-097/099), exception file + script option + tests, 4. `--strict` in justfile + docs + log entry + `just requirements-update`.
Order matters: script/test change and the justfile switch last.

## Risks
- Size: ~100 requirements to reword and about 25-30 splits possible (spec lists LIFE-181 with six SHALLs, BLOCK-287/289, LIFE-204, CORE-069/086 four). Each split moves
  markers in src/test; `marker-baseline.json`, the 3-id marker cap, `requirements-ids-check` (new ids only in these scopes).
- `scripts/check-marker-companions.mjs` and `test/**` mention old/new ids of split SwRS: search each original id repo-wide (not history files).
- `title-imperative` list of verbs: StRS-EMBED-001 is the only left, test pins it.
- Any other consumer of the summary line? grep found only the test (and `run-steps.sh` just lists steps). `test/build/test_check_runner.py` only lists recipe names.
- Windows: a `--strict` line is plain; no OS issue. Long run: preflight on Windows runs static+security only.

## Questions only the user can answer
None blocking. Spec questions: (1) is moot at this base (parts 2 and 3b merged); (2) parent CORE-007 (new id from the CSV): keep unless the owner says site.

## Evidence plan
Kind: documentation/requirements + script behaviour, nothing visible in the UI (no screenshots). Before/after by command output quoted in the PR:
`check_requirement_wording.py requirements` counts per rule (base: 149 total; scopes above) vs head (zero in the 3 scopes); `--strict` exit 0; `just requirements-lint` output showing `--strict`;
`okfreq trace requirements --json` before/after diff for markers; `git diff --name-only` classification; pytest of `test/build/test_check_requirement_wording.py` (new justfile case red at base, green at head);
grep checks of spec Evidence 2. Cannot be shown: product behaviour unchanged is only shown by diff scope (no `src/` change but marker/comment lines).
