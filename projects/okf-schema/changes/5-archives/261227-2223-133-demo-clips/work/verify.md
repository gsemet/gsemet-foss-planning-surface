# CR-133 verification: demo clips of okfreq, okf-schema and okfkb

Result: VERIFIED (C1 to C13 proved; C14 and C15 wait for the Chief of Staff)
Head: 1a84ec77a74fdf4ec44736ad90351ac3c24aafea
C14 UNVERIFIED (published URLs): can only be checked after the merge and the `latest` documentation build
C15 UNVERIFIED (clips shown to the user): Chief of Staff, before the merge; the "closes issue 77" half holds

Where: Windows 11 Home 10.0.26200, `UV_PYTHON=3.12`, uv 0.13.6, just 1.59.0, GNU sed 4.9.
`<clone>` is a detached local clone of the judged SHA in `work/scratch/v`, LFS pulled. Judged SHA of every claim below: 1a84ec77a74fdf4ec44736ad90351ac3c24aafea.

Accepted change after the specification: the `okf-schema` and `okfreq` clips type `sed -i`, not `perl -pi -e`; on macOS the tests skip those two clips.

C1 PASS: `just dev` then `just demo-clips` write the three GIFs and change nothing else.
- `just dev` in `<clone>`: exit 0, `git status` clean after it. Log `verifier/just-dev.log`.
- `just demo-clips`: exit 0. Output: `okf-schema.gif: 10.6 s, 144580 bytes`; `okfkb.gif: 14.7 s, 183823 bytes`; `okfreq.gif: 24.2 s, 323177 bytes`. Log `verifier/demo-clips.log`.
- `git status --porcelain --untracked-files=all`: only ` M docs/source/_static/demo/okfkb.gif` (its finding file name carries the date and time). The other two GIFs are byte-identical to the committed ones.
- `okf-demo-*` folders in the temporary folder: 0 before, 0 after.

C2 PASS: figures of the committed GIFs, read with Pillow.

| clip | size | frames | length | loop | bytes | last frame |
| --- | --- | --- | --- | --- | --- | --- |
| okfreq (23-27 s) | 960x640 | 245 | 24.18 s | 0 | 323177 | 4000 ms |
| okf-schema (8-12 s) | 960x640 | 90 | 10.60 s | 0 | 144580 | 1800 ms |
| okfkb (13-17 s) | 960x640 | 75 | 14.74 s | 0 | 183948 | 4000 ms |

All are 960 px wide, loop without end and weigh less than 3,000,000 bytes.

C3 PASS: each clip follows its story, step by step (every distinct frame watched).
- okf-schema: `validate` (E4 `maturity` 'stable', W7 block list, `1 error(s), 1 warning(s)`), `lint` (`Linted 1 file(s).`, E4 again, no W7), `sed -i` on the maturity value, `validate` (`Bundle is conformant (0 errors, 0 warnings).`).
- okfkb: `init kb` (file list, `Created knowledge base at kb.`), `new-finding` (`Created kb\findings\...retry-storms...md`), `search "cold cache"` (tier, confidence, state, title, path).
- okfreq: `new swrs`, two `sed -i` marker lines, `grep -A1` showing both markers, `trace` (`implemented: 1; tested: 1; accepted: 0; missing IDs: 0`), `generate-report` (`Generated: report\index.html`), report home page (3 s), requirement page with `src/export.py` and `tests/test_export.py` (4 s). It ends on the HTML report; no unfilled `<...>`.
- Contact sheets, one frame per step: `../evidence/okf-schema-contact-sheet.png`, `../evidence/okfkb-contact-sheet.png`, `../evidence/okfreq-contact-sheet.png` (they match the committed GIFs' frame numbers, durations and text).

C4 PASS: preparation and typed commands run by hand in disposable folders give the frames' output.
- Exit codes: okf-schema 1, 0, 0, 0; okfkb 0, 0, 0; okfreq 0 for its six commands. Log `verifier/replay.log`.
- Only differences: the disposable folder prefix is absent from the clip, and the finding file name carries the time of the run. The `\` in `kb\findings\...` and `report\index.html` is the tools' own relative output.

C5 PASS: no frame shows a user name, a home folder, a drive letter or an absolute path. Looked at all distinct frames of the three committed GIFs (90, 75 and 245), including the report pages and their address bar (relative path only).

C6 PASS: each refusal exits 1, names the clip and leaves the existing GIF byte for byte (same SHA-256 before and after), with no `okf-demo-*` folder left. Made with the shipped `render.py` on throwaway variants of `okfkb.yaml` in `<clone>`. Log `verifier/refusals.log`.
- Home folder, temporary folder and checkout, each with `/` and with `\`: `okfkb: the output of ... still holds the path of the home folder` (or `temporary folder`, `checkout`).
- Wrong exit code: ``command `okfkb init kb` exited with code 0, expected 3``.
- Too long: `the clip lasts 31.08 s, more than 2 s away from 15 s`. Too short: `lasts 3.08 s`.
- Too heavy: `the GIF weighs 6534022 bytes, over 3000000`.
- No Chromium: `Chromium is missing or cannot start, run `just dev``.

C7 PASS: the tests run the scripts' commands, pass on Linux and Windows CI with pointer GIFs, and fail on a broken command.
- Run here because the CR adds this check: in `<clone>`, one command broken in each script (`okf-schema lnt`, `okfkb serch`, `okfreq trac`), then `pytest tests/test_demo_clips.py --no-cov`: `6 failed, 38 passed`, each failure naming the broken command (exit 2, expected 0). Scripts restored. Log `verifier/broken-script-test.log`.
- CI at the head (run 52175874566, checkout `lfs: false`): preflight 3.12 pass, preflight 3.13 pass, windows pass, macos pass. The three story tests are PASSED in the 3.12 and Windows logs; totals `2984 passed, 90 skipped` (3.12), `3052 passed, 22 skipped` (Windows).
- Note: in CI `test_committed_gif_keeps_the_limits` checks the weight written in the LFS pointer, then skips length, loop and width (as designed). On macOS the okf-schema and okfreq story tests are skipped (accepted change).

C8 PASS: at 830 px wide the terminal text reads without zooming. Captures of the fullest screen of each clip: `verifier/evidence/okf-schema-830px-terminal.png`, `verifier/evidence/okfkb-830px-terminal.png`, `verifier/evidence/okfreq-830px-terminal.png`; report pages `verifier/evidence/okfreq-830px-report-1.png` and `-2.png`.
- Contrast computed from the renderer's colours: text 16.0:1, prompt 12.3:1, address bar 13.5:1; font size 17 px.
- The report page's titles and sentences read well; its smallest captions (tier counts, column heads) are small, and are not terminal text.

C9 PASS: README holds exactly three clip images, each in its tool's use case, before the quick start.
- 3 `.gif` image lines (lines 191, 221, 267), 0 `raw.githubusercontent` (also none in the tutorials).
- URLs `https://okf-schema.readthedocs.io/en/latest/_static/demo/{okf-schema,okfkb,okfreq}.gif`.
- After `just docs`, `docs/_build/html/_static/demo/` holds the three files with the committed SHA-256. `.readthedocs.yaml` already fetches LFS.

C10 PASS: the three tutorial pages show their clip in the built documentation.
- `just docs` in `<clone>` (`sphinx-build -W`): exit 0, `build succeeded.`, no warning. Log `verifier/just-docs.log`.
- Built `tutorials/getting-started.html`, `okfkb-workflow.html`, `okfreq-traceability.html` each hold an `<img>` of their clip in `../_images/`, width 100%, same SHA-256 as committed; in each source the image follows the introduction.
- `tests/test_tutorial_okfkb.py` and `tests/test_tutorial_okfreq.py`: PASSED in the CI 3.12 and Windows logs at the head.

C11 PASS: each alt text names its clip's steps (compared with the frames of C3), and is identical in README and tutorial (213, 186 and 260 characters).

C12 PASS: `uv build` in `<clone>`, exit 0. Wheel and sdist (87 files each): no `.gif`, no file of `scripts/demo_clips/`, no line naming Pillow in the metadata. Log `verifier/uv-build.log`.

C13 PASS: preflight is green and does not call `demo-clips`; the workflows do not name it; the GIFs are LFS files.
- Long gate, not rerun: first line of `gates/20261227-221814.log`: `gate CR-133 branch chantier/batch-04/cr-133-demo-clips-of-okfreq-okf-schema-and-okfk head 1a84ec77a74fdf4ec44736ad90351ac3c24aafea`; `handoff CR-133`: `[x] long gate passed`, `pass just preflight at 1a84ec7`. The log holds `3055 passed, 19 skipped` and `build succeeded`.
- In that log the renderer is only formatted and linted; 0 run of it. No mention of `demo-clips` or `demo_clips` under `.github/`.
- `git lfs ls-files`: `8850c1f422 okf-schema.gif`, `2d2e0331f2 okfkb.gif`, `0a7c7ff5bc okfreq.gif`.

C14 UNVERIFIED: after the merge only (status of the three URLs, README on GitHub, PyPI page after the release). Chief of Staff.

C15 UNVERIFIED: `gh pr view 117 --json closingIssuesReferences` gives `[77]`, so the PR closes issue 77. Showing the three clips to the user before the merge is the Chief of Staff's.

## The look

No user name and no home folder in any image opened:
- my five captures in `verifier/evidence/`;
- the six images of the CR's `../evidence/` folder (three contact sheets, three 830 px captures);
- all distinct frames of the three committed GIFs.

The PR's description carries no image; its only comment image is the coverage service's badge.

## Left behind

The CR worktree is clean at the judged SHA, with no `__pycache__` under `scripts/`. No background task was started. Home paths were replaced by `<home>` in my logs.
