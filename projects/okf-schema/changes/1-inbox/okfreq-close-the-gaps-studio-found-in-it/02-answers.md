# Answers

## Decisions (2026-12-17)

- The user, relayed by the Chief of Staff (translated): 0.20.0 contains "EVERYTHING": Studio's 10 trial requests, the complete manifest figures and per-requirement file lists. Destination: running batch batch-02, after the neutral theme and guide CR, before the diagrams CR.
- studio-share-Q27 (split) is settled by the Chief of Staff's split: theme and guide; this contract CR; diagrams. Request 10 (links without `index.html`) is in this CR, not in the backlog.
- studio-share-Q30 (destination): running batch batch-02.
- Corrections before 0.20.0 keep manifest format 1 (studio-share-Q25).

## Studio's requests (trial on 734 pages, agent data relayed by the Chief of Staff)

1. Percentages with two decimals, plus the fully traceable percent in the manifest (open: studio-share-Q28).
2. A retired requirement links to its file (open: studio-share-Q29).
3. A class for the hint under Paths (`html_pages.py` near line 779, today `p.hint`).
4. A changeable search hint (`viewer.js:38` and `:49` hold fixed English text).
5. A class for the scope identifier in the eyebrow (`html_pages.py` near line 734).
6. The map's drawing styled by classes (`viewer.css` lines 170-193; line 75 is a bare `path` rule).
7. Map rounding: `html_metro.py` formats coordinates with `:.0f` (round half to even); Studio expects 220 not 221, and `91` not `91.0`.
8. No underline on the map's text: `viewer.css` line 79 `:where(.okfreq-report a)` also reaches `a.tr`.
9. A test of the "format 2" message.
10. Links without `index.html` (optional).

Recheck on main 48d40f0: 1, 2, 3, 4, 5, 7 and 8 still open; 6, 9 and 10 not rechecked. Nothing else blocks 0.20.0 on Studio's side.

## Figures Studio reads for its home page (agent data)

`totals.combined_coverage_percent`, `scopes[id].combined_coverage_percent`, stakeholder test coverage, annotation exemption, known issues, retired counts (req_lifecycle), the per-area table; paths total, tested and accepted; scenarios total and tested. A scenario comes from a requirement's `scenarios` frontmatter joined with `requirements-trace.json` `scenario_markers[]` ({id, fragment, file, marker "tests"|"accepts"}); a path or scenario is tested when testedIn is not empty. For the example SwRS Studio reads title, description, derives_from, depends_on, `scenarios[0]`, `implemented_in_files` and `tested_in_files`, then opens the files and cuts the marker lines itself: no snippets in the manifest.

## Later trial (main 48d40f0, agent data)

- `h2 small` count now uses `--okfreq-soft` (CR-118) where Studio shows `--okfreq-faint`; Studio asks for a documented variable (open: studio-share-Q34).
- Search box: a visible focus ring on `#q` and the native clear button differ from Studio (open: studio-share-Q35).

## Answers (2026-12-17, the user in this session)

- studio-share-Q28: B. Two decimals in the manifest only (97.92); the pages keep one decimal (97.9 %). A host that wants two decimals on its pages formats them from the manifest.
- studio-share-Q29: A. A retired requirement shows its file path, plus a GitHub link at the commit when one exists, like the code and test links.
- studio-share-Q34: A. The count next to a heading gets its own variable, `--okfreq-count`, defaulting to the secondary text colour and documented in the guide and the skill; Studio sets it to its paler colour.
- studio-share-Q35: A. The search box keeps its visible focus ring (keyboard users) and the native clear button; the ring's colour is a variable, and the guide shows how a host hides the clear button.
