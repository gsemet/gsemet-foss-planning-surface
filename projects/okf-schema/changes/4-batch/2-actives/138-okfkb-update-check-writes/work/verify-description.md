# CR-138 description pass: VERIFIED

Head: 58d483c3353a811aa1180527cdd85974afc6d475

open: none

## Posted text

SHA 58d483c. `gh pr view 124 --json title,body,headRefOid,baseRefOid`: head = the SHA above. `diff` of the posted body and `work/pr-body.md` (CR removed): one trailing empty line, added by `gh -q`. `git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: the two fixes, the accented-text sentence and a "Requirements / Docs / Unaffected" paragraph; the other sections are unchanged. Plain Markdown, no image, no fold.

## Failed item 1, public API: fixed

SHA 58d483c. The body now says "`index_bundle` gains `check` and `diff` (default `False`), and `IndexUpdate` gains a `diff` field." `git diff origin/main...HEAD -- src/okf_schema/api.py`: `index_bundle(bundle_path, check: bool = False, diff: bool = False)`. `_internal/models.py:216` `IndexUpdate` documents the `diff` attribute (changed in this diff, 6 lines).

## Failed item 2, base SHA: fixed

SHA 58d483c. The body now says "compared with `main` at 43f2217". `git merge-base origin/main HEAD`, `git rev-parse origin/main` and the pull request's `baseRefOid` all give 43f221779cc28768155541f95b814434650b59ca. The comparison itself is item 7, proven in the earlier pass (run at 927125b, carried to 58d483c).

## Added paragraph

SHA 58d483c. `git diff --stat origin/main...HEAD` (22 files): `SwRS-OKFSCHEMA-OKFKB-004.md`, `SwRS-OKFSCHEMA-OKFREQ-014.md`, `reference/kb-commands.md`, `api.md`, `okfreq-cli.md`, `skills/okfkb/`, `skills/okfreq/` changed; no `README.md`, `src/okf_schema/data/`, `examples/`, packaging or CI file in the list.

## Carried

Other facts and boxes: carried from 58d483c: the earlier description pass proved them and their text is unchanged.

## Wording (does not change the verdict)

Wording: Description: "SwRS-OKFSCHEMA-OKFKB-004 (new scenario)" -> "SwRS-OKFSCHEMA-OKFKB-004 (new scenarios S6 and S7)"
