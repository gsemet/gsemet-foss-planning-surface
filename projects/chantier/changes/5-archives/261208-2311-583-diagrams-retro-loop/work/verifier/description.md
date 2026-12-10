# CR-583: pass on the posted description of PR 588

Head: bdb88ec354d9c5fc229fbe56ac7fe7b9b62d72aa
Base: main 076a3dce82584ff32c58405b0deac0ebbf5fdd13

The posted title and body alone are judged here. The code's judgment stays in `../verify.md`.
All claims below judged at bdb88ec. `<work>` is the work folder, `<d>` is `<work>/scratch/verifier-description`.
`ls-remote origin`: branch = bdb88ec354d9..., `main` = 076a3dce8258...; `status --porcelain` of the worktree empty.

## Posted text

- `gh pr view 588 --repo gsemet/chantier --json body -q .body` saved as `<d>/posted-body.md`;
  `git diff --no-index --ignore-space-at-eol --ignore-blank-lines <work>/pr-body.md <d>/posted-body.md` -> exit 0.
  `headRefOid` bdb88ec354d9..., `baseRefName` main, draft, open.

## Rendering and images: PASS

`python -I <work>/verifier/description_pass.py <d>/posted-body.md <body_html> <d>/images <work>/verifier/evidence/renders-bdb88ec`
(`<body_html>`: the forge's rendered body, deleted after the run, it held signed image links):

- 13 images, 13 distinct URLs, names equal to the 13 renders; each fetched `200 image/png`, `same=True`
  (byte for byte equal to `renders-bdb88ec/<name>.png`).
- HTML: 10 `h2`, 2 tables (20 rows), 13 `img`, 1 `details` with its summary, 6 checkboxes, all checked.
  Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps above the fold; Changes, Human
  decisions, Impacts, Test plan, Internal references inside it.
- All 13 downloaded images opened: no username, no home folder, only made-up paths (`.agents/changes/`,
  `<repo>.worktrees/`); no PNG text or EXIF chunk. Each caption names something its image shows.
- Mermaid block present; its source was read (quoted labels, five nodes), its client-side drawing not seen.
- No `STALE` and no `UNVERIFIED` mark.

## Claims against the diff, the proof and CI: PASS

- 13 drawings changed, two not (`batch-modes`, `batch-pace`), ten texts files, nothing else:
  `python -I <work>/verifier/description_claims.py <worktree> 076a3dc bdb88ec` ->
  `changed svg: 13, texts: 10, other: 0`.
- Long descriptions: the same run -> `desc changed=True` for 12, `False` for `planning-modes` only.
- Summary, "none showed the retro critic", T3 Code and the Foreman's model missing:
  `git grep -n "T3" 076a3dc -- 'docs/*.svg' 'docs/*-texts.md'` and
  `git grep -niE "retro.critic|Sonnet" 076a3dc -- ...` -> both exit 1.
- "overlapping texts moved apart" (the two new mentions), the overflowing text, the dashed line and the
  gridlines are all defects of the base, gone at the head: `python -I <work>/verifier/overlaps.py <base svg>
  <worktree>/docs ...` (arguments reversed, so `NEW` means on the base only), output in
  `description-base-findings.log`: `cr-lifecycle` the `close --yes` note across a box edge; `surface-server`
  `"fetch · push"` across a box edge; `planning-modes` 2 lines through text; `cr-folder-lifecycle` 1 text
  over an edge; `release-driver` 16 lines through text. Head: `overlaps-bdb88ec.log`, none of these.
  `git diff -U0` shows the notes moved down (`y` 1408 to 1415), "events" and "fetch"/"push" moved (`x` 958
  to 967). Base renders opened: both defects of `cr-lifecycle` and `surface-server` are visible.
- `batch-flow-server`, arrow one way: the arrow `821,654-821,702` lost its `marker-start`. The two
  batch-flow overviews add the texts of the retro critic and the Debugger only (`batch-flow-server` also
  rewrites its header line, as its row says).
- Server's jobs "four" to "six": base render and head image read.
- README: `grep` of its image lines, each alt text read against the drawing: none made false; not in the diff.
- Sources named in the audit table: `git cat-file -e 076a3dc:<path>` -> all present.
- Base table: `git show 076a3dc:skills/chantier/references/retro-critic.md` ("Default: drop", check against
  the sources); `topics/retro-route.md` (only kept points, no recommendation); `config/chantier.defaults.yml`
  has `foreman` entries and "One model per plugin role on each host".
- Human decisions: `02-answers.md` diagrams-Q1 (A) and diagrams-Q3 (B).
- Test plan, CI: `gh pr checks 588` -> five `pass`; `gh api .../commits/bdb88ec.../check-runs` -> five
  `success`, each `head_sha` bdb88ec354d9... (`just check` ubuntu, macos, windows; `just scenario`,
  `just eval-dry-run` ubuntu).
- Test plan, local gate: `<work>/scratch/just-check-r3.log` -> `3850 passed, 39 skipped`; its tie to bdb88ec
  is `verify.md` M5 (the log holds no SHA), carried.
- Review box: `log CR-583` -> "r3 inspector approved at a00ef33a...", "r3 approved at a00ef33a, committed as
  bdb88ec3". "Verified at bdb88ec": `verdict result=VERIFIED head=bdb88ec...` in the same log.
- Known gaps: one bullet, true (one model per role on the base). `before-after.md` lists no pair that was
  asked and not captured; no failed claim was accepted unfixed.
- Role names outside Internal references are the product's own terms in the drawings, none as doer of the work.

## Notes (not failures)

- Known gaps does not itself name `model-lists-per-role`; Internal references does. The specification asks
  for the name in Known gaps (already noted in `verify.md`).
- The long gate has no pass at bdb88ec; the description does not claim one (its CI line names the ubuntu
  `just scenario` job). Whether CR-583 owes the local Windows run is the stack's position (`AGENTS.md`).
- No background task was started.

VERIFIED
