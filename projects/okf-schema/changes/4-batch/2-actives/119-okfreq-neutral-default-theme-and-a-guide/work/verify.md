# Verify CR-119 (normal pass)

Result: NOT VERIFIED (code, docs, skill, tests and screenshots all meet the specification; the PR description does not)
Head: 62e47577334b7efd80c9e2dc48c71fb33b98e3b6
Failed: Evidence 7 / PR description: no change summary of the surfaces with reasons for the unaffected ones (scaffold, examples, packaging); stale `pending` boxes and an `**UNVERIFIED:**` visual result now proven here
Failed: PR description: "Related Issues: None." is an empty section
Evidence 1 (preflight): CI at 62e4757: preflight 3.12, 3.13, cross-platform macos and windows pass; publish and tag skipping; Driver gate log 20261217-231239.log passed at the full SHA. Not re-run (CI-owned).
Evidence 2, 3, 4, 5, 6: verified below, each at 62e4757.
open: the PR description (see "Description" and `Wording:` lines)
Wording: 5, in this file

## Evidence 2 and 6 (tests), judged at 62e4757
Command: `uv run --python 3.13 -- pytest tests/test_okfreq_html_report.py tests/test_okfreq_html_stylesheet.py tests/test_skill_resources.py tests/test_okfreq_embeddable_example.py -q -p no:cacheprovider`
Output: `162 passed in 353.21s` (the coverage-threshold line is the subset's total, not a test failure). Run because the CR adds these tests (way out: the CR adds the check). The worktree stayed clean afterwards.

## Evidence 3 (old warm values), judged at 62e4757
Command: `git grep -n -i -e 2b2a27 -e a14e32 -e b05a3c -e 78716c -e 938d89 -e bb806b`
Output: only `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-016.md:194` (names them as the earlier defaults), `tests/test_okfreq_html_report.py:1895-1900` (the no-cream list) and a hash inside `uv.lock:1046`. Nothing in CHANGELOG.md, the tiers log, the stylesheets, the frame, `html_model.py`, `html_single.py`, `html_pages.py` or the docs. Scaffold (`src/okf_schema/data`) and `examples/` hold no `--okfreq-*` colour (git grep empty).

## Evidence 4 (docs), judged at 62e4757
Command: `uv run --python 3.13 -- sphinx-build -W -b html docs/source docs/_build/html` (what `just docs` runs after the changelog step)
Output: `build succeeded.`, no warning (a warning would fail `-W`). `docs/_build/html/how-to/okfreq-embed-report.html` exists; `how-to/index.html` lists it (2 references to `okfreq-embed-report`). Links to the reference page resolve (build with -W).

## Evidence 5 (screenshots), judged at 62e4757 vs the detached base 48d40f0 (base worktree removed afterwards)
Images in `<CR folder>/evidence/`. Each opened once and checked for the username and home folder: none visible (pages show the project root only as relative paths; the Read the Docs view shows "okf-schema 0.19.0 documentation"; file URLs are not in the frame).
- head-home.png, base-home.png: head text black, links dark grey, map boxes of the "How it works" diagram grey instead of terracotta; layout unchanged. PASS.
- head-uc.png, base-uc.png (use case with a map): path 1 is dark grey (`#555`) instead of terracotta, paths 2 (purple) and 3 (gold) unchanged, text black. Distinct from the dashed optional-step grey (`#8c8c8c` vs `#555555`, checked by the new test); this map has no dashed step. PASS.
- Focus (Tab) on head, computed outline `rgb(51, 51, 51) 2px solid` and `:focus-visible` true each time: History (head-focus-history.png), header link "Areas" (head-focus-header.png), a body link (head-focus-body.png), the footer commit link (head-focus-footer.png). Base for comparison: outline `rgb(124, 58, 237)` (scope purple) on History and the body link (base-focus-history.png, base-focus-body.png). PASS.
- Read the Docs view (local docs build), `rtd-light.png`, `rtd-dark.png`, `rtd-dark-focus.png`: body ink follows Furo (light `rgb(0,0,0)`, dark `rgb(207,208,208)`); focus ring on "Areas" in dark is Furo's brand blue `rgb(61,148,255)`, not the scope colour; dark path 1 is light neutral grey, path 2 and 3 lightened, apart neutral by the dark-block test. PASS.
- Scratch host page (`work/scratch/host.html`, outside the repository code, loads the chunks' `viewer.css`, `search-index.js`, `viewer.js`; sets only the guide's cream variables with `--okfreq-focus: #d6336c`, no `.okfreq-report` class rule): `host-cream.png` shows the cream look; `host-focus.png` shows a pink ring (computed `rgb(214, 51, 108) 2px solid`) on the Play button, the host's focus colour. PASS.

## Evidence 7 (change summary) and Description
The PR body at 62e4757 (as posted) has no summary of the surfaces with reasons: scaffold guidance, `examples/` (no checked-in warm value; `test_okfreq_embeddable_example.py` passes) and packaging are not mentioned; "Known gaps" still says the screenshots are not attached and the visual result is **UNVERIFIED**, which these images now prove; two boxes read `pending`. Claims in the body that I proved: all colour values, the focus wiring, the frame rings, the new guide, the cross-links (README, reference pages, tutorial), requirements 016/017/019 changed, tests on contrast and documented values equal to the stylesheet (162 passed). README cross-link and the CHANGELOG diff are in the diff.
Report (not a failure): the CHANGELOG has one generated line (`- **okfreq**: neutral default report look, focus ring follows --okfreq-focus`) instead of the three lines of the specification; the guide has no line of its own. Deliberate (cz builds it from commit subjects).

Wording: Checklist: "- [ ] I have run `just preflight` and all checks pass: pending (long gate at the pushed head: 62e4757 passed locally; CI not yet read)" -> "- [x] I have run `just preflight` and all checks pass"
Wording: Checklist: "- [ ] My changes generate no new warnings: pending (docs build warnings checked by the verifier)" -> "- [x] My changes generate no new warnings"
Wording: Known gaps: "Screenshots of the report, keyboard focus and the Read the Docs view are not yet attached. **UNVERIFIED:** the visual result." -> "" (the images are in the CR's `evidence/` folder; attach them to the PR)
Wording: Related Issues: "None." -> "" (remove the empty section)
Wording: Description: "" -> a bullet naming the surfaces not changed and why: scaffold guidance (`src/okf_schema/data/` holds no report colour), examples (no checked-in file holds a warm value; the checked-in manifest test passes), packaging (no new shipped file; `references/embedding.md` already shipped and routed from `SKILL.md`)

Background tasks: the headless browser runs were each ended by their own script; none left running.
