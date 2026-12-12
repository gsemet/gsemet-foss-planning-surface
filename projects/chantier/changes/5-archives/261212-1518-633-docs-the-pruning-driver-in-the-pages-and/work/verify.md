Head: 1bee9da0357bde81575372d249b5a40f79132676

Judged at 1bee9da0357bde81575372d249b5a40f79132676.

1. Both SVGs parse as XML; each <desc> equals line 3 (intro paragraph) of its *-texts.md and contains "Pruning driver".
   Command: python -I -c (minidom parse, desc == texts line 3)
   Output: how-chantier-works parse ok; desc==line3: True; has Pruning driver: True / cr-lifecycle parse ok; desc==line3: True; has Pruning driver: True
2. SVG shapes/other text unchanged: `git diff origin/main...HEAD -U0 -- docs/<svg> | grep -c '^[-+] '` gives 2 for each (one removed, one added line: the desc line only).
3. Spec clauses: how-chantier-works desc gains "the Pruning driver (mutation testing) runs the same workers on a pruning CR, a campaign that removes useless tests, and opens a PR as the CR driver does" after the CR-driver sentence; cr-lifecycle texts gain the one pruning-CR sentence (word diff).
4. grep finds the four page edits (agents-and-models.md lines 226, 304, 329; CONTRIBUTING.md line 66). Table row = config/chantier.defaults.yml: pruning-driver claude-sonnet-5-5 effort medium; T3 claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra effort medium; Copilot claude-sonnet-5.5. Effort paragraph change valid (effort medium set).
5. `git diff --stat origin/main...HEAD`: only CONTRIBUTING.md, docs/agents-and-models.md, docs/cr-lifecycle-texts.md, docs/cr-lifecycle.svg, docs/how-chantier-works-texts.md, docs/how-chantier-works.svg.
6. test_doc_pages.py at head: 31 passed.
7. pr-body.md: true against the diff; Review box matches the record (r3 approved at d5da937f, committed as 1bee9da0); CI and Verified boxes unchecked, fine.

Wording: Test plan: "Local gates at `1bee9da`: None: the PR's CI is the pre-push gate" -> "Local gates at `1bee9da`: not run; the PR's CI is the pre-push gate"

VERIFIED
