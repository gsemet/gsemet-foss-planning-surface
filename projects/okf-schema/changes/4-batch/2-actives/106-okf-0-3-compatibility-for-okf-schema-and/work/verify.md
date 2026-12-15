Head: 69ac145d6d6826f996516c8cdefe63d8c60a01b3

# CR-106 verification

Every claim below is judged at `69ac145` (the PR head, worktree clean). Logs are in
`work/verifier/evidence/`, scripts in `work/verifier/`, the pairs before (`867ad5b`, 0.19.0) and
after (`69ac145`) in `work/verifier/evidence/before-after.md`. All logs are scrubbed of the home
folder, the login and the git user name. No image was captured.

Deviation: `git worktree add --detach 867ad5b` fails on Windows (`Filename too long`). The base
wheel was built from `git archive 867ad5b pyproject.toml README.md src skills` instead of a checkout
(same tool code; no `docs/`, `requirements/` or `examples/` in it). Where a check needs those
(the repository's own requirements), it was run in the worktree with the head build.

How the head was run: `uv build` in the worktree at `69ac145`, the wheel installed with `uv pip` in
a new Python 3.13 environment (the sdist was built too), then the specification's "Scenario for the
Driver" in disposable folders under the scratch folder. Scratch, environments and junctions were
deleted at the end.

## Gate, CI, hand-off (cited, not re-run)

- Long gate: `work/gates/20261215-141101.log`, first line
  `gate CR-106 branch chantier/batch-02/cr-106-target-okf-0-3-in-okf-schema-okfkb-and-o head 69ac145d6d6826f996516c8cdefe63d8c60a01b3`,
  last line `result: pass at 69ac145d6d6826f996516c8cdefe63d8c60a01b3` (just preflight). PASS, cited.
- `$CHANTIER handoff CR-106`: head `69ac145`, rounds 3 of 3, `[x] long gate passed`, notes
  "r3 inspector approved at 867ad5b18906a69be8bba83344fee90d72b4e545" and
  "r3 approved at 867ad5b, committed as 69ac145", "CI: gh pr checks 78 at 69ac145: preflight
  3.10-3.13, cross-platform windows/macos pass; tag-release skipped (release job)". `[ ] verdict`
  is this file's job.
- Forge: PR https://github.com/gsemet/okf-schema/pull/78, draft, head `69ac145d6d6826f996516c8cdefe63d8c60a01b3`;
  `gh pr view 78` status checks all SUCCESS, `tag-release` SKIPPED. Cited, not run by me.
  The "approved at 867ad5b" is the base the inspector reviewed the uncommitted tree on; the
  committed content was not re-reviewed by a person at 69ac145 (the Driver note says so).

## Claims

### C1. New bundles declare `okf_version: "0.3"` (PASS)
`head-step1.log`: `okf-schema init`, `okfkb init`, `okfreq init` all write `okf_version: "0.3"`
(okfreq quotes it `'0.3'`); `validate` of each: 0 errors, 0 warnings, exit 0; `okfkb new-finding`,
`update`, `validate` exit 0. `base-step1.log` writes `"0.2"`.

### C2. A file with no frontmatter or no `type` is a note (W19), not an error; nested lists and nested `log.md` accepted (PASS)
`head-step1.log`: an annex with no frontmatter: `okfkb validate` prints W19, `0 errors, 0 failing
warnings, 1 not-a-concept notice(s)`, exit 0; `okf-schema validate --strict` exit 1.
`head-step2.log` (0.2 bundle, `notes.md` with no frontmatter and a nested `a/log.md`): exit 0, one
W19, nothing for `log.md`. `base-step2.log`: exit 1. `head-step11.log`: `validate-md --input plain.md`:
W19, "Validation passed: 1 warning(s)", exit 0.

### C3. Declared version never an error; unknown version gives one W24 (PASS)
`head-step2.log`: `"v0.2"` one W24, exit 0, `--strict` exit 1 (base exit 1). `head-step10.log`, the
version matrix of the specification (concept in `a/`, `sources[].resource: data/x.md`, 8 version
forms by 3 places of the file = 24 cases): `"0.1"`, `"0.2"`, none: no W13 when the file is at the
bundle root, one W13 when it is nowhere; `"0.3"`, `0.3` (not quoted), `"1.0"`, `"v0.2"`, `"0.2.1"`:
one W13 `write the path from the bundle root as '/data/x.md'` when the file is at the bundle root;
no W13 when it is in the directory of the concept; `"0.3"` and `0.3` give no W24; `"1.0"`,
`"v0.2"`, `"0.2.1"` each give exactly one W24 with the text "known versions: "0.1", "0.2", "0.3".
The OKF 0.3 rules were applied."; every case exits 0.

### C4. E8, W20, W21, W22, W13, dot names, `validate-md` (PASS)
`head-step11.log`: a duplicate source id gives E8 (`validate` exit 1); an entry with no `resource`
W20; a `verified` entry with no `by` W21; a `generated` with no `by` W22; W13 for a missing
`/b/x.md`; `.hidden/a.md` (no frontmatter) and `.hidden/b.md` are never mentioned. `validate-md`
gives E8, W20 and W21 for the same files and W19 for a plain file. W22 shows in `validate` but not in
`validate-md`: the bundle there declares 0.3, `validate-md` has no bundle version, which is the
matrix rule (W22 only for 0.3 and unknown versions). Consistent.

### C5. A link that leaves the bundle is refused, exit 2, nothing written (PASS)
`head-step2.log`: junction, directory symlink, nested junction, symlinked `.md` file, symlinked
non-Markdown file, junction `_schema/`, symlink `_schema/`. For `validate`, `validate --strict`,
`list`, `index`, `backlinks`, `lint`, `lint --check`, `lint --diff`, `stats`, `okfkb validate`,
`okfkb update` every line is
`Error: Concept path is outside the bundle: lnk (bundle: <scratch>\r\head\s2\b). Copy the content into the bundle, or remove the link.`
with `[exit 2]` (58 exits of 2 in the log) and, after each directory-link case,
`UNCHANGED: bundle and outside files byte-identical, git status same`. `show` stays exit 0, as
specified. A symlink to a file inside the bundle works (exit 0).
`base-step2.log`: the same commands exit 0 or 1, follow the link and change `outside/ext.md`,
`outside/sub/deep.md`, create `outside/index.md`, and rewrite bundle files (`git status after:` lists
them). Strong before/after.

### C6. Trust tier counts only current events; stale rules (PASS)
`head-step3.log`: `human-reviewed`; after `generated.at` is set later than the event: `unverified`
(base: still `human-reviewed`); `stale_after: tomorrow`: `trust: unverified`, `stale: malformed`,
`list` shows `[STALE?]`, W16 "the concept is not considered fresh" (base prints nothing, W16
"staleness is not checked"); date only `2026-01-01` gives `stale: true`, `2999-01-01` fresh.

### C7. Supersession choice, W23 (PASS)
`head-step4b.log`, `head-step4c.log`: three items in `superseded_by`: `okf-schema lint` prints E4
(not a string) and W23 case 1 with one block per item (title, description, state,
`superseded_by: /findings/<id>.md`, `replaced_by: [others]`), proposes none, states the rule of choice;
W23 case 2 ("status is '' not 'deprecated'") also appears. I applied the block of item [1] by hand
with `status: deprecated`; `lint` then says "All files are already linted"; `okfkb update` prints
"Superseded links rewritten: 1" and the sheep finding's body link points to the chosen file;
`okfkb validate` and `okf-schema validate` exit 0. `base-step4b.log`: "All files are already linted",
no mention.

### C8. Formatter rewrites only the changed keys, keeps nested lists and line endings (PASS)
`head-step5a.log`: `examples/ai-llm-knowledge-base` (declares 0.1) plus one link: the diff holds
only `links:` in one file, `backlinks:` in another and the appended body line. Base
(`base-step5a.log`): whole files rewritten (about 57 insertions, 55 deletions, line endings).
`head-step5b.log`: one generated field made stale: `update-coverage` diff is exactly
`+- src/okf_schema/cli.py` (1 file); base rewrites two files (213 and 226 lines).
`head-step9.log`: odd spacing, a comment, a folded text, an unquoted date, `tags: [[a, b], c]`,
`x-custom:  [ 1,2 ,3 ]`, `unknown_key: {a: 1,   b: 2}`, a CRLF file. `git diff --stat`: 4 files, 8
insertions, 0 deletions; page.md gets `+links: [other.md]` and `+backlinks: [crlf.md]` and nothing
else; the CRLF file gets `+links: [page.md]^M` and `+backlinks: []^M` and keeps its `^M`. A second
`lint` and `lint --no-links` change nothing. `base-step9.log`: 38 insertions, 27 deletions;
`tags` flattened to a block list, `x-custom: [1, 2, 3]`, `title: "Odd   spacing"     # keep` spacing
rewritten, `x:  [1,2]` rewritten.

### C9. `okfreq supersede OLD NEW...` writes both fields; JSON report `format_version` 3 (PASS)
`head-step6b.log`, `head-step8.log`: `okfreq supersede SwRS-default-001 002 003 004 --yes` prints
"Main replacement (superseded_by): SwRS-default-002" and "Other replacements (replaced_by):
SwRS-default-003, SwRS-default-004". Frontmatter: `req_lifecycle: superseded`, `status: deprecated`,
`superseded_by: /swrs/SwRS-default-002.md`, `replaced_by:` 003, 004. Reordered call: 004 is the main
one. A call with one replacement leaves no `replaced_by`. After `update-coverage`, `okfreq lint` and
`okfreq validate` give 0 errors, 0 warnings; `okf-schema validate --path tiers` shows no W23 and no
W13. `okfreq generate-report`: `format_version: 3`, entry `{'id': 'SwRS-default-001',
'superseded_by': 'SwRS-default-002', 'replaced_by': ['SwRS-default-003', 'SwRS-default-004']}`.
Before (`base-step8.log`): `format_version: 2`, `superseded_by` a list of the three.

### C10. okfreq refuses a link out of `tiers/` with exit 2 (PASS)
`head-step6.log`, `head-step6b.log`: a junction under `tiers/` that points to a folder holding only
a `.txt`: `okfreq validate` (also `--json`), `lint`, `lint --check`, `lint --diff` print the
"Concept path is outside the bundle: lnk" error, exit 2, no traceback; `git status` shows only the
junction. A symlink: exit 2. An annex with no frontmatter under `tiers/`: `validate`, `lint`,
`trace`, `update-coverage` exit 1 with a message naming the file and both ways out (as the PR says:
stays an error on purpose). `superseded_by: SwRS-default-002` (an ID): one error, exit 1, naming the
ID-not-a-path problem; with the junction as well, 2 errors, exit 2. Base: junction, symlink and ID
cases exit 0 with no error.

### C11. No new errors on the repository's own bundles (PASS)
`head-step7.log`, `base-step7.log`: `okf-schema validate` on requirements/tiers, the ai-llm and
okfkb-hw examples and okfreq-examples: the same counts before and after (0 errors).
`head-step7b.log` (in the worktree, head build): `okfreq validate requirements --prose --check-links
--project-root .`: 36 requirements, 0 errors, 0 warnings; `okfreq lint requirements --check`: 0
changes; `okfreq update-coverage requirements --check`: 0 files would change; `okfreq trace
requirements --json` exit 0; `git status` of the worktree clean afterwards. (In the git-archive copy
`--prose --check-links` gives 58 errors for head and base alike, caused by the missing `docs/`; not a
CR fault.)

### C12. Finance worked example, Appendix A (PASS)
`head-finance.log`, built from the shipped `okf-v0.3.md` with the clock fixed in a `-I` Python
run: at 2026-06-15T00:00:00Z, 2026-09-01T12:00:00Z and 2026-12-30T23:59:59Z income-statement and
revenue are `human-reviewed` fresh, profit `machine-confirmed` stale; at 2026-06-14T23:59:59Z profit
is fresh; at 2026-12-31T00:00:00Z all three are stale. At the real clock (2026-12-15) the CLI gives
`human-reviewed`, `human-reviewed`, `machine-confirmed` plus `stale: true`, `list` marks `[STALE]` on
profit only, `validate` exit 0.

### C13. Checks on shipped files (PASS)
Head wheel: `okf_schema/skills/okf-schema/references/` holds `okf-v0.3.md`,
`migrate-to-okf-0.3.md`, `okf-v0.2.md`, `okf-v0.1.md` (the base wheel only the last two).
`skills/okf-schema/SKILL.md` links `[OKF v0.3](references/okf-v0.3.md)` and `[Migrate to OKF
0.3](references/migrate-to-okf-0.3.md)`. A search of the extracted wheel for `0.2` finds only
older-bundle and compatibility mentions and the known-version list in `validator.py`; none names
0.2 as the target. A search for `E2`, `E5`, `E6`, `E7`, `E9`, `I2` finds only "retired" statements
and migration-guide mentions. In the worktree: `AGENTS.md` line 5 "targets **OKF 0.3** and still
reads 0.2 and 0.1 bundles"; `README.md` line 17 "targets **OKF 0.3**". The diff holds no path under
`.agents/changes/` and no `delivery.md` (`git diff 867ad5b..69ac145 --name-only | grep`, empty).

### C14. Deliverables of the PR body against the diff (PASS, with the exceptions in C16)
`git diff 867ad5b..69ac145 --stat`: 109 files, 8289 insertions, 1605 deletions, touching
`src/okf_schema/` (validator, `_internal/`, api, cli, formatter, projection, okfkb, okfreq), the
five shipped KB schemas and two guidelines under `src/okf_schema/data/`, `docs/source/` (14 files,
including `project-feature-coverage.md`, `validation-codes.md`, `okf-schema-vs-spec.md`), `skills/`
(two new references and nine edited files), `examples/` (15 files), `requirements/` (including
`tiers/log.md`), `tests/` (19 files), `README.md`, `AGENTS.md`. The retired codes in
`validator.py` ("E2, E5, E6, E7 and E9 are retired") match the PR. `BundleBoundaryError(FileNotFoundError)`
is in `_internal/utils.py`; `write_text_keeping_newlines` in `_internal/yaml.py` keeps CRLF
(proved at run time in C8). `CHANGELOG.md` is not in the diff; it is generated at release (commitizen
`chore: version` commits), so I count it unaffected.

### C15. PR description as posted (NOT VERIFIED)
`gh pr view 78 --repo gsemet/okf-schema` body is identical to `work/pr-body.md` (compared apart
from line endings). It renders (headings, task list, `<details>`); the PR is a draft. Faults:

- **Known gaps** carries `**UNVERIFIED:** the end-to-end scenario with the package built from the
  head and installed in a fresh environment.` The rule is that no UNVERIFIED claim may stay. The
  scenario is now run and proven here (C1 to C13), so the line is to be replaced by that proof or
  dropped.
- **Autonomous decisions**: "the example schemas were synchronised with the shipped ones (four were
  behind)" is not what the diff shows. At the base, `git rev-parse 867ad5b:examples/okfkb-hw-knowledge-base/_schema/<f>`
  equals `867ad5b:src/okf_schema/data/kb/_schema/<f>` for 9 of 10 schemas; only `Base.schema.yaml`
  differed (it lacked the `x-okf-link` lines). This change rewrites five shipped schemas (Base,
  Experiment, Finding, Playbook, Principle) and the examples follow them. At the head all ten are equal.
  The fact "four were behind" is not proven and is contradicted.
- Review box: "approved at `69ac145` (committed as 69ac145)" is checked; the Driver's note says
  "approved at 867ad5b, committed as 69ac145", so the note exists; the posted text is wrong about
  the SHA (Wording).

The rest of the body is proven by C1 to C14. I cannot prove: that a human reviewed the committed
content at 69ac145 (only the Driver note says the working tree reviewed at 867ad5b was committed);
the `tag-release` job (skipped by design); a base run of the finance example (not needed).

## Wording

Wording: Known gaps: "- **UNVERIFIED:** the end-to-end scenario with the package built from the head and installed in a fresh environment." -> "- Verified at `69ac145` by the verifier: the end-to-end scenario with the package built from the head and installed in a fresh environment (work/verify.md)." (or drop the line)
Wording: Autonomous decisions: "the example schemas were synchronised with the shipped ones (four were behind)" -> "the example schemas were synchronised with the shipped ones (only `Base` was behind at the base; this change rewrote four more shipped schemas, so the examples follow)"
Wording: Checklist: "(at the working tree reviewed; the SHA is given in the test plan)" -> "(at `69ac145`)"
Wording: Test plan: "- [x] Review: approved at `69ac145` (committed as 69ac145)" -> "- [x] Review: approved on the working tree over `867ad5b`, committed as `69ac145`"
Wording: Test plan: "- [ ] Evidence: pending the verifier at `69ac145`" -> "- [x] Evidence: work/verify.md at `69ac145` (once the verdict is recorded)"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [ ] Verified at `69ac145`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `69ac145`" (preflight 3.10-3.13, windows, macos: SUCCESS; tag-release skipped)

Verification state of the remaining observations (not faults): `okfreq supersede --help` carries
`versionchanged:: 0.20.0` while the package version reads 0.19.0 (a next-version marker).

NOT VERIFIED

## Description pass 2 (supersedes C15 above), judged at 69ac145d6d6826f996516c8cdefe63d8c60a01b3

The three C15 faults (UNVERIFIED line, "four were behind", SHA placeholders and the Review SHA) are fixed in the posted body. The body as posted now matches C1 to C14; details and one new proof (changed tests fail on the base source) in `work/verify-description.md`. One Wording line there. C1 to C14 PASS and C15 PASS at this head.

VERIFIED
