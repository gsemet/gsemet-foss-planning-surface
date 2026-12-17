# CR-117 description pass (PR 92 body as posted)

Head: 7074ac8a4b6750c7460b8b6b387678d8f29a3525

VERIFIED. Judged at 7074ac8: `gh pr view 92 --json body`, `git diff --stat origin/main..HEAD`, work/verify.md (second pass), driver log.
- Renders: sections, fold, list; no images.
- Deliverables match the diff (cli.py, html_manifest.py, site.css, viewer.css/js, embedding.md, examples dist files); `!important` only on the two named rules (viewer.css lines 319-320); `data-okfreq-slash` in viewer.js; MANIFEST_VERSION in html_manifest.py.
- Test plan boxes: gate pass and CI at 7074ac8 (verify.md); review note "approved at 707654a, committed as d89eb08" is in the driver log; browser checks in verify.md, `a:visited` stated as not checked.
- Known gaps: `a:visited` and SVG-shape limit stated.
open: none
Wording: Related Issues: "None." -> remove the section (or name a ticket with a verb)
Wording: Known gaps: add "The message shown when the manifest format number is 2 was not checked." (UNVERIFIED in verify.md)
