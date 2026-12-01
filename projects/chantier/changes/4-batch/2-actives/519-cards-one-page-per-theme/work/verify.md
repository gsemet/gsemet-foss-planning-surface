# CR-519 verification

Head: cb81bc15dbd8a1ca9af6cf0e46552e007802d556

Base: `0830cbb3dbacf3e8637998576202221e46d559df` (`git rev-parse fc52f44^` = the CR-518 branch tip);
`git ls-remote origin refs/heads/chantier/batch-33/cr-519-...` = `fc52f44a5e58...`; `gh pr view 508`
headRefOid = `fc52f44a5e58881a849908ceff7382be6776c56d`. All claims judged at `fc52f44`, in a
detached worktree of that SHA (`v519-head`), the before in a detached worktree of `0830cbb3`
(`v519-base`); both removed at the end. Evidence files: `work/verifier/evidence/`.

## 1. Proof script: every set joined byte for byte, only section 2's edits

Independence: `work/scratch/proof.py` imports nothing from `join_sets.py`; for each set it reads
the parts by `git show 0830cbb3:<part>`, rebuilds the file by section 1's rule (title minus
` (part k of n)`, bodies stripped and joined by one blank line, final LF), applies only the
SECTION2 table, and compares it byte for byte with both the index blob (`git show :<target>`) and
the file on disk (CRLF read as LF), and checks for no BOM.

Command (at fc52f44): `python <CR>/work/scratch/proof.py C:/.../v519-head 0830cbb3` -> exit 0,
48 `OK` lines (`proof-head.txt`), then:

```text
edits applied (section 2):
  forge-permissions: 'A stack, a merge by the steering session, GitLab and what the user hears: part 2.' -> ''
  main-checkout: 'The steps: part 2.' -> ''
  merge-gaps: "apply part 1's gap rule" -> 'apply the gap rule above'
  merge-gaps: 'say what part 1 says for that result' -> 'say what is said above for that result'
  mode-switch: '(the others: part 2)' -> ''
sets: 48, pages: 83
references/ bytes: base 594665, head 590573 (-4092)
PROOF PASSED (0 difference(s))
```

Mutation (at fc52f44, detached copy): first `the` in `topics/board.md` changed to `Xhe` on disk,
script rerun -> exit 1 (`proof-mutated.txt`):
`board: p1 -> topics/board.md DIFFERS (index True, file False)` ... `PROOF FAILED (1 difference(s))`.
File restored with `git checkout --` (status clean after).

Rest of the diff (the script covers only the joined pages): `git diff --name-status -M 0830cbb3
fc52f44` = 44 renames from `-pN` + 4 adds (`batch-plan-mode`, `direct-mode-switch`,
`forge-permissions`, `mode-switch`) + 39 deletes of `-pN` (48 themes, 83 parts), and 8 modified:
`docs/incidents.md`, `docs/protective-rules.md`, `evals/ticket-summary/RUNBOOK.md`,
`topics.json`, four tests. Each of the three docs equals the base file with
`s/(topics\/[a-z0-9-]+)-p[0-9]+\.md/\1.md/g` applied (`diff` silent: "same after normalising -pN"),
and `topics.json` at the head equals the base's with each `-pN` reading renamed and the set's
repeats dropped (Python compare: `True`). No other page under `references/` changes. Result: PASS.

## 2. No -pN file, no -pN reading

At fc52f44: `git ls-files skills/chantier/references | grep -E -- '-p[0-9]+\.md$'` -> no output
(grep exit 1). Base count of the same: 83. `re.findall(r"[\w/-]+-p\d+\.md", json.dumps(topics.json
at fc52f44))` -> `[]`. Result: PASS.

## 3. help prints one page per theme; topic count unchanged

`uv run --no-sync --project <wt> chantier --skill <wt>/skills/chantier help <t>`, exit 0 each:

- fc52f44 `help board`: `--- references/topics/board.md ---` (base: `--- references/topics/board-p1.md ---`).
- fc52f44 `help direct-mode-switch`: `--- references/topics/direct-mode-switch.md ---`,
  `--- references/topics/direct-mode-back.md ---` (base: `direct-mode-switch-p1.md` ... `-p4.md`,
  then `direct-mode-back.md`). `direct-mode-back.md` is a page of its own, not a part: no `-pN`
  name, last changed at `7714288e`, no diff between base and head; the PR's Known gaps says so.
- `help` first line, base and head: `topics: 192; help <topic> prints one, help --for <role> lists a role's`;
  the whole listing is identical (`diff -q help-list-v519-base.txt help-list-v519-head.txt` silent).

Result: PASS.

## 4. Tests

At fc52f44 (NO_COLOR unset): `python -m pytest -q test_help_topics.py test_cli_stop.py
test_launch_modes.py test_triage_moves.py` -> `46 passed in 7.12s`, exit 0;
`...::test_no_topic_page_is_cut_in_parts` -> `1 passed`.

At 0830cbb3 with fc52f44's `test_help_topics.py` copied in: exit 1 (`new-test-at-base.txt`):

```text
E       AssertionError: ['topics/allow-rules-more-p1.md', 'topics/batch-close-p1.md', 'topics/batch-close-stopped-p1.md', 'topics/batch-plan-cut-p1.md', 'topics/batch-plan-cut-p2.md', 'topics/batch-plan-mode-p1.md', ...]
FAILED skills/chantier/scripts/cli/tests/test_help_topics.py::test_no_topic_page_is_cut_in_parts
1 failed in 2.17s
```

The test checks both names (`-p\d+\.md$` under all of `references/`) and headings
(`^# .* \(part \d+ of \d+\)$`), as section 6 says. Result: PASS.

## 5. No page-size target

At fc52f44: `git grep -n -I -e '1,500' -e '1500 bytes' fc52f44 -- . ':!docs/proofs/' ':!evals/results/'`
-> no output (exit 1). Also `git grep -i -e 'page size' -e 'per page' -e '1500' fc52f44 -- skills
docs/*.md AGENTS.md CONTRIBUTING.md` -> no output. Result: PASS.

## 6. PR description

`gh pr view 508 --repo gsemet/chantier` at headRefOid fc52f44 (draft, base the CR-518 branch):
83 parts / 48 sets (matches 1 and the name-status count), "44 sets renamed ... 4 shown as add and
delete" (matches), 594,665 -> 590,573 bytes, 4,092 smaller (matches the script), 192 topics (matches
3), the four part-reference edits (match the script's applied edits; main-checkout's drop is the
steering session's answer), `direct-mode-epoch-p1`/`direct-mode-p2` had no marker at the base
(checked: `# Your number as Foreman, in direct mode`, `# Steering a batch yourself`, same headings at
the head), docs and tests listed match the 8 modified files, no 1,500-byte line found (matches 5).
Result: PASS.

Notes (not failures): the spec's Evidence asks for the proof script "quoted in the PR with its
output"; the body names `work/scratch/proof.py` and its output file instead of quoting them. The
Test plan boxes "Evidence", "Verified" and "CI green at fc52f44" are still unticked although CI is
green at fc52f44 (`gh pr checks 508`) and this verification passes.

## Gates

`just check` and the long gate not rerun by me. `gh pr checks 508 --repo gsemet/chantier` (head fc52f44):
`just check (macos-latest) pass`, `(ubuntu-latest) pass`, `(windows-latest) pass`,
`just eval-dry-run (ubuntu-latest) pass`, `just scenario (ubuntu-latest) pass`. Long
gate waived for this CR (O-11, stack; validated by CR-546).

## 7. Restack check at cb81bc1 (base dc8ab04, one conflict in docs/protective-rules.md)

Claims 1-6 above were judged at fc52f44 and are carried or re-run below. All judged at
cb81bc15dbd8a1ca9af6cf0e46552e007802d556 in the CR's worktree.

- Proof script, rerun against the new base (`python work/scratch/proof.py <worktree> dc8ab04`,
  exit 0, `verifier/evidence/proof-cb81bc1.txt`): 48 `OK` lines, the same five section-2 edits,
  `sets: 48, pages: 83`, `references/ bytes: base 595254, head 591162 (-4092)`,
  `PROOF PASSED (0 difference(s))`. Same -4092 as at fc52f44: the move changed neither side.
- No -pN file and no part marker: `git ls-files skills/chantier/references | grep -cE -- '-p[0-9]+\.md$'`
  -> `0` (base dc8ab04: `83`); `grep -rnE '\(part [0-9]+ of [0-9]+\)' skills/chantier/references`
  -> no output. `topics.json`: no `-pN` reading, and every `topics/*.md` it names exists (script: `pN refs: []`,
  `missing files: []`).
- protective-rules homes (the conflicted file): `git show dc8ab04:docs/protective-rules.md` with
  `s/(topics\/[a-z0-9-]+)-p[0-9]+\.md/.md/g` applied is identical to `docs/protective-rules.md`
  at cb81bc1 (`diff` silent: `SAME_AFTER_NORMALISING`), so the CR-518 side's text (e.g. the new R2 row)
  is kept and only the page names changed; no `-pN` name left in it; all 108 file homes it names resolve
  under `references/`, but `02-answers.md` and `03-change-spec.md`, which are CR files named in the
  text and equally present at dc8ab04. `docs/incidents.md` and `evals/ticket-summary/RUNBOOK.md`
  carry no conflict marker and no `-pN` name.
- help: `help board` -> `--- references/topics/board.md ---`; `help direct-mode-switch` ->
  `--- references/topics/direct-mode-switch.md ---` then `--- references/topics/direct-mode-back.md ---`;
  `help` first line `topics: 192; help <topic> prints one, ...` (same as at fc52f44).
- No page target: `git grep -n -I -e '1,500' -e '1500 bytes' -- . ':!docs/proofs/' ':!evals/results/'`
  -> no output (exit 1).
- `just check` at cb81bc1, NO_COLOR unset, from the worktree: exit 0, `3078 passed, 39 skipped in 266.29s`,
  `release-notes ... ok` (`verifier/evidence/just-check-cb81bc1.txt`); it holds
  `test_no_topic_page_is_cut_in_parts`.
- Long gate not run (waived, O-11, stack). Worktree clean at cb81bc1.

Result: PASS.

VERIFIED
