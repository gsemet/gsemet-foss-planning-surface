# CR-136 verification: VERIFIED

Head: 0223a196196ab1d926ce67d63a5361fba54610e8
Base: 727a8bf7279c914ba8100b63242fa5dc6ace7e32
Result: C1 to C13 proven
open: none

## How it was judged

Real `okfreq` commands, base source against head source, on disposable projects under
`work/scratch/verifier/` (Windows, Python 3.12). The probes named below are in
`work/scratch/verifier/probe/`, run as
`uv run --no-project --python 3.12 --with ruamel.yaml --with jsonschema --with click --with pyjson5 --with pygments python <probe>.py`.
Before and after pairs: `verifier/evidence/before-after.md`. Gate log `gates/20261228-103104.log`,
first line `gate CR-136 ... head 0223a196196ab1d926ce67d63a5361fba54610e8`, last line
`result: pass at 0223a19...`; `handoff CR-136` marks the long gate passed. PR 122 checks at this head
(`gh pr view 122`): preflight 3.12, preflight 3.13, cross-platform windows SUCCESS; macos never got
a runner. I ran no test suite and no gate.

## Claims

C1 proven at 0223a19. `c1.py`: absolute outside `source_dirs` and `test_dirs` folders, `move` and `purge`, preview and `--yes`: each warning printed once (after `Markers:`, before `Cited elsewhere`), no missing-folder warning, neither the path nor the warning in any written file. Without outside folders, exit, report and files equal the base. Pair `c1-outside-folder`.

C2 proven at 0223a19. `c234.py`, `id_pattern` with `(?i)`, `(?im)`, `(?si)`: lowercase and uppercase `@tests_req` markers get the new ID; `#S1`/`#S2`, CRLF and tab bytes kept; `move --yes` exit 0, `Trace check: OK`; lowercase mentions in `docs/export.md:3` and a requirement body listed and unchanged. Base: 1 marker, nothing listed. A hand `trace-compare` shows the respelled markers as gained, as documented. Pair `c2-move-other-case`.

C3 proven at 0223a19. `c234.py`: the marker and mention naming the case twin exactly are neither rewritten nor listed. Five faults injected before the trace check (respelled marker lost, left unchanged, other requirement's marker lost, marker gained, fragment lost): each exit 1, `Nothing was changed.`, project unchanged. Default pattern: reports and files equal the base.

C4 proven at 0223a19. `c234.py`: `purge` preview and `--yes` with `(?i)` lists 4 citations in other cases (base 1), same exit code and same files as the base, the case twin not listed. Default pattern: exit, report and files equal. An exact marker still blocks on both sides, same refusal. Pair `c4-purge-other-case`.

C5 proven at 0223a19. `c5.py`, `c5_flawed.py`, `c5_bulk.py`: 54 combinations of `follows`, `known_deviation` and lifecycle, 0 mismatch between the `W008` lines of the preview and `--yes` and what `validate` newly gives after the move (same text, path shown relative); none when the target follows, the source followed nothing, the requirement is retired or has no deviation. A bulk move of 3: 3 lines, equal to `validate`. Pair `c5-w008`.

C6 proven at 0223a19. `c6.py`, judged by markdown-it: 30 places, a link to the moved file and a relative link of it, LF, CRLF, CR: 52 rewritten to an existing file, 6 listed with the right file and line (the three tab cases), 0 neither (base: 2 rewritten, 56 neither). `c11.py`: indented after another definition is listed. `fuzz_js.py`: 2 x 120,000 random bodies against commonmark.js 0.31.2 and markdown-it: no miss, no wrong span, no new rewrite of text. The places rewritten are named by the cases of `test_a_definition_in_an_unusual_place_is_computed_or_listed`. Pair `c6-definitions`.

C7 proven at 0223a19. `test_prose_that_looks_like_a_link_is_not_one` and `test_every_kind_of_link_of_a_moved_file_is_computed_again` PASSED for lf, crlf, cr_only in the CI Windows log, their text unchanged (see C12). `c6.py` text places: files and reports equal to the base, no `Link definitions` line.

C8 proven at 0223a19. `c8.py`: 18 list layouts x LF, CRLF, CR through `purge --yes`: every list loads with exactly the staying IDs, no new comma-only line (base leaves one in 6 of them), line endings kept, a comma already alone stays. `fuzz_lists.py`: 60,000 random flow lists: all load with the staying IDs, 0 new comma-only line (base 5,406), no difference from the base without a leading comma, no comment of a staying line lost. Pair `c8-leading-commas`.

C9 proven at 0223a19. `c9.py` (`_large(672)`, 1,336 requirements): preview, `--yes` and the refusal give equal exit, stdout, stderr and file hashes on base and head. One pair each, base to head: preview 53.9 s to 21.1 s, `--yes` 46.9 s to 39.0 s, refusal 24.2 s to 11.4 s (`verifier/c9-timing.log`). `pr-body.md` gives the profile finding and the preview and `--yes` medians; the finding matches `work/scratch/profile-base.txt` (file listing per moved requirement) and `profile-after.txt` (YAML parsing). `test_many_retired_requirements_read_each_file_as_often_as_one` PASSED in CI, Windows and Linux.

C10 proven at 0223a19. `test_a_read_only_moved_requirement` PASSED in CI cross-platform windows (refused, `Nothing was changed.`) and preflight ubuntu 3.12 and 3.13 (moved). `docs/source/reference/okfreq-cli.md`, "Limits", states the Windows limit.

C11 proven at 0223a19. `git diff 727a8bf 0223a19 -- docs skills`: `okfreq-cli.md`, `okfreq-configuration.md` and `operations.md` describe the scan warning, `W008`, `Link definitions to check by hand` and the other-case rewrites and listings; the old "not read" limit is replaced by the three listed cases; their order in the report matches `c11.py`. Note, not a claim: "a Markdown link is written inside its path" is listed only when the whole path would itself change (`c11c.py`); `[e]: [x](moved.md)` has its inner link rewritten and is not listed (`c11b.py`), and it pointed nowhere before.

C12 proven at 0223a19. `git diff 727a8bf 0223a19 -- tests`: only additions, but one import line widened; no expected text of an existing test changed. CI: Windows 3485 passed, 23 skipped; Linux 3.12 and 3.13 3418 passed, 90 skipped each.

C13 proven at 0223a19. `just preflight` passed in CI on Linux and Windows and in the Windows gate (3488 passed, 20 skipped; `0 indexes would change`, `0 requirement OKF projections would change`, `0 files would change`). `SwRS-OKFSCHEMA-OKFREQ-022` and `-025` are amended, list their source and test files, carry `@implements_req` and `@tests_req` markers, and have a `tiers/log.md` entry. The coverage map rows are updated, with the lost "and" before "each failure point" back.
