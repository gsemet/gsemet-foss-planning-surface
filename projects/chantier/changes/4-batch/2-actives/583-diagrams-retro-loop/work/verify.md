# CR-583 verification

Head: bdb88ec354d9c5fc229fbe56ac7fe7b9b62d72aa

Base: origin/main 076a3dce82584ff32c58405b0deac0ebbf5fdd13 (unchanged since the previous judgment). PR 588.
Previous judgment: NOT VERIFIED at a00ef33a (F1 overlaps, F2 "two overflowing texts"). Move a00ef33a..bdb88ec:
one commit, 11 files under `docs/` (7 SVGs, 4 texts files). The failed points and what the move touched are
judged again at bdb88ec; the rest is carried and says so.
`<wt>` is the CR's worktree, `<work>` this work folder, `<base-svg>` is `<work>/scratch/verifier-base-svg`
(the base's drawings: each of its 15 files compared equal to `git show 076a3dc:docs/<name>.svg`).

## Failed points, judged again

### F1. The renders show no clipped or overlapping text: PASS (bdb88ec)

Command: `python -I <work>/verifier/overlaps.py <wt>/docs <base-svg> <pages> <profile> <13 changed names>`,
output in `<work>/verifier/overlaps-bdb88ec.log`:

```
batch-flow: 0 at head, 0 on base          cr-lifecycle-simple: 0, 0
batch-flow-server: 0, 0                   how-chantier-works: 0, 0
batch-lifecycle: 0, 0                     how-chantier-works-simple-direct: 0, 0
cr-folder-lifecycle: 0, 1                 how-chantier-works-simple-foreman: 0, 0
cr-lifecycle: 1, 2  ("👤 your go")        planning-modes: 0, 2
cr-lifecycle-line: 0, 0                   release-driver: 0, 16
                                          surface-server: 0, 1
```

The one finding left, "👤 your go", is a box that straddles a band's edge, its text clear: no defect.
Renders opened: the `close --yes` note of `cr-lifecycle` lies under the "your word" box and inside the pause
panel; in `surface-server`, "fetch" and "push" stand off the server box's border.

### F2. PR body, `cr-folder-lifecycle` row: PASS (bdb88ec)

The posted row reads "QA findings apart from kept retro points; one overflowing text fixed".
`git diff -U0 076a3dc...bdb88ec -- docs/cr-folder-lifecycle.svg`: the only text that overflowed on the base
(the `5-archives/` subtitle, `cr-folder-lifecycle: 0 at head, 1 on base`) is shortened and its
`batches/batch-NN.json, .md` part moved into the archive box. `evidence/audit.md` now says one text too.

## Claims the move touched

### M1. Renders: 13 changed drawings parse, render, no username or home folder (bdb88ec)

Command: `python -I <work>/render.py <wt>/docs <work>/verifier/evidence/renders-bdb88ec <profile> <13 names>`
-> 13 lines "XML ok, <w>x<h>, rendered", no viewBox mismatch. All 13 PNGs opened (the 7 the move changed
among them): no username, no home folder, no local path but made-up ones (`.agents/changes/`,
`<repo>.worktrees/`), no clipped or overlapping text. `cmp` against `<CR folder>/evidence/renders/`: 13 same.
`git grep -niE "<user>|C:[\\/]+Users|/home/|/Users/" bdb88ec -- 'docs/*.svg' 'docs/*-texts.md'` -> exit 1, none.

### M2. `<desc>` and texts say what is drawn (bdb88ec)

Command: inline `python -I` comparing each moved SVG's `<text>` strings and `<desc>`, a00ef33a against bdb88ec:

```
cr-folder-lifecycle removed [] added [] desc same
cr-lifecycle-line removed ['pushed head'] added ['head', 'pushed'] desc same
cr-lifecycle-simple removed ['a chantier point: a GitHub issue,'] added ['a chantier point instead: ...', 'a project point → the intake'] desc changed
cr-lifecycle removed [] added [] desc same
how-chantier-works removed [] added ['(either mode)', 'the steering session'] desc changed
release-driver removed [] added [] desc same
surface-server removed ['fetch · push'] added ['fetch', 'push'] desc same
15 drawings parse at bdb88ec
```

`git diff a00ef33a..bdb88ec`: the texts files of `cr-lifecycle-line`, `cr-lifecycle-simple`,
`how-chantier-works` and `surface-server` carry the same strings; both changed `<desc>` equal their texts
file's opening paragraph. The two new wordings agree with `references/topics/retro-route.md` (a `project`
point is filed in `1-inbox`, a `chantier` point goes the issue route, the steering session offers).
The moves in `cr-folder-lifecycle`, `cr-lifecycle`, `release-driver` are layout only.

### M3. Diff scope (bdb88ec)

`git diff --name-only origin/main...bdb88ec`: 13 `docs/*.svg`, 10 `docs/*-texts.md`, 0 other paths
(`--shortstat`: 23 files, 585+, 184-). `git diff --check` exit 0. `README.md` not in it.
`git rev-parse HEAD` = `git ls-remote origin <branch>` = bdb88ec354d9c5fc229fbe56ac7fe7b9b62d72aa;
`status --porcelain` empty; `ls-remote origin refs/heads/main` = 076a3dc.

### M4. No model list or fallback drawn (bdb88ec)

`git grep -niE "list of models|ordered list|model list|first choice|first preferred|fallback|Gemini|OpenAI|coming soon|coming:" bdb88ec -- 'docs/*.svg' 'docs/*-texts.md'` -> exit 1.
Model names (`Sonnet|Opus|Haiku|GPT-|claude-...`): only "Sonnet" in `how-chantier-works` and
`how-chantier-works-simple-foreman` (SVG and texts).

### M5. Tests and gates (bdb88ec)

- `just test skills/chantier/scripts/cli/tests/test_doc_pages.py`, run by me in `<wt>` -> `30 passed in 80.32s`;
  `status --porcelain` empty afterwards.
- `just check`, not run by me: `<work>/scratch/just-check-r3.log`, first line
  `uvx ruff@0.17.5 format --check skills scripts`, tail `3850 passed, 39 skipped in 535.99s (0:08:55)` then
  `release-notes: ... ok`. The log holds no SHA. It ran on the committed content: it was last written at
  22:59:21 after a 536 s test run, every file of the move was last modified by 22:48:38, the commit is at
  23:02:04 and the worktree is clean.
- Long gate: no pass at bdb88ec (`handoff CR-583`: "[ ] long gate passed"); `status`: "long gate owed: none";
  documentation only; not run. If CR-583 ends as the top of its part of the stack, `AGENTS.md` asks the local
  Windows `scenario` there. No eval dry run owed.
- CI not read here (the Driver's).

### M6. PR description (bdb88ec)

`gh pr view 588 --repo gsemet/chantier --json body` saved to `<work>/scratch/verifier-pr-body.md`;
`git diff --no-index --ignore-space-at-eol --ignore-blank-lines <work>/pr-body.md <saved>` -> exit 0.
Posted: head bdb88ec, base `main`, draft, open. Audit table: 15 rows, 13 changed and 2 not (M3), base
`076a3dc`; base-rule rows match M4; the one Known gap holds (the two earlier layout gaps are fixed, F1 and
M2); Review box "approved at bdb88ec" backed by the notes "r3 inspector approved at a00ef33a..." and "r3
approved at a00ef33a, committed as bdb88ec3" (`log CR-583`); the local gates line matches M5; no `STALE`
mark; Evidence, Verified and CI boxes unchecked.

## Carried

### C1. Gaps A to E are drawn, in the drawings and their descriptions

carried from a00ef33: the move changes no drawn statement but the two wordings judged in M2, and the base is
the same. Judged then by `git diff 076a3dce...a00ef33a -- docs` and
`git grep -nE "retro critic|kept retro|Debugger|Demo explorer|Conflict resolver|T3 Code|Sonnet 5\.5|board's Griller|chantier login"`:
A in `cr-lifecycle`, `cr-lifecycle-simple`, `release-driver`, `batch-lifecycle`, `cr-folder-lifecycle`; B in
`how-chantier-works`, both simple drawings, `batch-flow`, `batch-flow-server` (mark 🔬, spec critic 🧐); C in
`how-chantier-works`; D in `surface-server`; E (the Foreman's model) in `how-chantier-works` and the simple
foreman one. Sources: `references/retro-critic.md`, `topics/retro-critic.md`, `topics/retro-route.md`,
`docs/hosts.md`, `topics/demo.md`, `config/chantier.defaults.yml`.

### C2. Legends that list roles name the added retro critic

carried from a00ef33: no legend line changed in the move; seen again in the head's renders (M1).

## Notes (not failures)

- The PR's audit table does not mention this round's smaller layout fixes (the `close --yes` note of
  `cr-lifecycle`, "fetch" and "push" of `surface-server`, and the label moves); `evidence/audit.md` does.
- Known gaps does not itself name the change `model-lists-per-role`; the name is under Internal references.
  The specification asks for it in Known gaps.
- Images are not attached to the PR yet: `<work>/verifier/evidence/renders-bdb88ec/`.
- No background task was started.

VERIFIED
