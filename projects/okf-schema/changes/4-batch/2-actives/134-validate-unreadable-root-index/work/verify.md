# CR-134 verification

Result: VERIFIED (full pass, C1-C14, C7b and C7c)
Head: 57f7d86eeca7115d0fbe01101389b151244fdb62
open: none
Before: 393404e834b816cf58457d974e9167d508fc55a2. Transcripts: `verifier/evidence/` (`before-after.md`).

## Claims

Every claim is judged at `57f7d86eeca7115d0fbe01101389b151244fdb62`, by the installed commands on
scratch bundles; "base" is 393404e. Commands run from the folder of the bundle `kb`.

C1 VERIFIED at 57f7d86 (`C1-C2.txt`, 85 checks, 0 failed, with C2). `okf-schema validate --path kb [--strict]` on each cause (invalid YAML, duplicate key, list, text, number, date 2026-13-45, never closed, BOM, also with an unknown version): base `Bundle is conformant (0 errors, 0 warnings).`; head exactly one `[W25]` on the root `index.md` with cause and fix, e.g. `it is a list, not a mapping ... Fix: write 'key: value' lines`; exit 0, `--strict` 1, no traceback. Empty block, comment block and leading `---` rule: no finding. The W25 example of `validation-codes.md` gives W25 alone (`C1-edges-and-doc-examples.txt`).

C2 VERIFIED at 57f7d86 (`C1-C2.txt`). `okf-schema validate-md --schemas-dir kb/_schema --bundle-root kb --input ...`: W25 once, also with the index among the inputs; never with W24. Control: `okf_version: "9.9"` gives W24 alone.

C3 VERIFIED at 57f7d86 (`C3.txt`, 16 checks). Date 2026-13-45 in the root index: base `ValueError: month must be in 1..12` traceback for `validate`, `lint`, `lint --check`, `lint --diff`, `okfkb validate`, `okfkb update`; head no traceback, `[W25] ... a value cannot be read: month must be in 1..12 ... Fix: correct the value.` `index` and `list` pass at both.

C4 VERIFIED at 57f7d86 (`C4.txt`, 75 checks). `validate` and `validate-md` on closing `----`, closing and opening `--- `, root index closed by `----`: base conformant where it was silent; head `[W26] File 'kb\a.md' line 6 is '----' and closes the frontmatter ... Fix: write '---' alone on that line.` Right line numbers; W19 beside it when `type` is below `----`; CRLF `---` none.

C5 VERIFIED at 57f7d86 (`C5.txt`, 47 checks). Empty, prose and list-with-no-heading indexes, root and subfolder: base conformant, head `[W27] ... has no section of links`. A heading with a link below it, and a folder with no concept at any depth: none. After `okf-schema index --path kb` a prose index keeps W27; a heading above the list ends it.

C6 VERIFIED at 57f7d86 (`C6.txt`, 20 checks). Log with prose, `# July 6` or `### July 6`: base conformant, head `[W28] ... has entries and no date heading`. Empty, title alone, `### 2026-07-06`, underlined date: none. `## July 6`: W5 and no W28.

C7 VERIFIED at 57f7d86 (`C7.txt`, 48 checks). Each command of the table: `validate` and `validate-md` exit 0, 1 with `--strict`; `lint`, `lint --check`, `lint --diff`, `okfkb validate`, `okfkb update` exit 0. `lint --check` still exits 1 on W5 and W18; `okfkb validate` exits 1 once W1 is added, same failure line as base. Success line unchanged with no finding and with W19 alone; with a new code, `Validation passed (0 errors, 0 failing warnings, <n> warning(s) that do not fail).`

C7b VERIFIED at 57f7d86 (`C7b.txt`, 23 checks). Each new code with no error: last line of `validate` is `No errors, but the bundle does not follow OKF 0.3 (1 warning(s)).`; base said `Bundle is conformant`. Clean, W19, W1, W5 and W24 lines identical to base; with E3, the failure line.

C7c VERIFIED at 57f7d86 (`C7c.txt`, 35 checks). `okfreq init`, two `new strs`, then `okfreq validate`, `lint --check`, `lint`: no W27. `okf-schema validate --path .agents/requirements/tiers` gives W27 before `okfreq lint` and none after. W25, W26 and W28 are printed by the three, exit codes equal to base; base tracebacks on the bad date, head none.

C8 VERIFIED at 57f7d86 (`C8.txt`, 6 checks). `okf-schema lint --path kb` prints the four codes with `validate`'s text; sha256 of `index.md`, `sub/index.md`, `log.md` the same before and after; the `----` line and what follows unchanged.

C9 VERIFIED at 57f7d86 (`C9-C10.txt`, 15 checks, with C10). `okf-schema init`, `init --pattern kb`, `okfkb init`, `okfreq init`, then `validate --strict` / `okfkb validate` / `okfreq validate`: none of W25-W28.

C10 VERIFIED at 57f7d86 (`C9-C10.txt`). `validate` on `requirements/tiers`, the two knowledge base examples and `examples/okfreq-examples/requirements/tiers`: none of W25-W28.

C11 VERIFIED at 57f7d86 (`git diff 393404e 57f7d86 -- docs src skills requirements README.md`, `C11-C12.txt`, `C14-targeted.txt`). The six leftovers are corrected: `checks many of the rules of OKF 0.3, not all of them`; KB gaps intro links the OKF-schema gaps; four cases out of Known gaps, two gaps added with markers and checks; W4 row (W4 given for a subfolder with a concept or a `log.md`, not for an annex or the root); the `--strict` sentence names `lint --check` and `okfkb validate` in the three places; `okfkb validate knowledge/` exits 0 and `--strict` answers `No such option`. `git grep` finds no `OKF-compliant`, no `okfkb validate --strict` and no `W0`-`W24` heading left in shipped files. `tests/test_public_specs.py` passes (findings table, one group per code, examples, gap checks).

C12 VERIFIED at 57f7d86 (`C11-C12.txt`, 15 checks). The page lists three cases and none of the four former ones. `okf-schema validate --path kb --strict` on each (link in prose; entries above the first date; `# July 6`, `### July 6`, underlined with `---` or `===`, indented, unordered `###` dates beside a date heading): `Bundle is conformant (0 errors, 0 warnings).`, exit 0.

C13 VERIFIED at 57f7d86 (`C13.txt`). 23 bundles x `validate`, `validate --strict`, `okfkb validate`, `lint --check`: with W25-W28 lines removed, findings and exit codes identical to base. Existing tests and fixtures changed by index entries, one log date heading, one `index` call and cases added for the new codes; no assertion removed.

C14 VERIFIED at 57f7d86. Long gate log `work/gates/20261228-003813.log`, first line `gate CR-134 branch chantier/batch-04/cr-134-validate-warn-about-four-breaks-of-okf-0 head 57f7d86eeca7115d0fbe01101389b151244fdb62`: `3133 passed, 19 skipped`, coverage 96.36%, `0 indexes would change`, `0 files would change`, `result: pass`; `$CHANTIER handoff CR-134` shows `[x] long gate passed`. `gh pr view 119` at that head: preflight (3.12), preflight (3.13), cross-platform (windows-latest) SUCCESS; macos CANCELLED, `The job was not acquired by Runner of type hosted even after multiple attempts`, so it never ran. Also run in a detached worktree, as the CR changes what they cover and the Driver asked (`C14-targeted.txt`): `pytest tests/test_public_specs.py tests/test_okf03_*.py` `534 passed`; `okfreq lint requirements --check --check-links --project-root .` `0 indexes would change`; `okfreq update-coverage requirements --check` `0 files would change`.

## Remarks, no claim failed

- A root index block that is only `~` or `null` gives no W25 (base and head alike). YAML reads it as the empty block that the specification exempts.
- `skills-evals/results/iteration-30.06.26-22.06/init-structure-trap/without_skill/workspace`, a recorded eval output, gets W27; it is not in C10's list.
- The first `verdict` call was refused (exit 2): `error: CR-134: the worktree has uncommitted work: a verdict binds to a head, commit first`. The entry was ` M CHANGELOG.md`, line endings only (same blob as `HEAD`). The coordinator cleaned the worktree, and the verdict was then recorded at this head.
