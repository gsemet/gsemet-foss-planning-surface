import re
def rd(p): return open(p, encoding='utf-8').read()
s = rd('work/pr-body.md')
s = s.replace("text corrections of one use case and one scenario requirement.",
 "text corrections of one use case and three scenario requirements.")
c4 = rd('evidence/c4-walk-breaks.md'); c4 = c4[c4.index('| Path'):].strip()
c5 = rd('evidence/c5-simulated-inputs.md'); c5 = c5[c5.index('## Search'):].strip().replace('(decision walks-preview-Q3)', '(a state set before the walk)').replace('## ', '#### ')
c17 = rd('evidence/c17-window-additions.md'); c17 = c17[c17.index('## Window'):].strip().replace('## ', '#### ')
c11 = rd('evidence/c11-scenario-tests.md'); c11 = c11[c11.index('| Scenario'):].strip().replace('## ', '#### ')
c3 = rd('evidence/c3-walks.md'); c3 = c3[c3.index('| Path'):].strip()
def fold(title, text): return f"### {title}\n\n{text}\n\n"
extra = ("## Evidence\n\n"
 "Heavy run with real VS Code at `5d1c302`: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52219585823 "
 "(green on its second attempt; on the first, one earlier workspace walk timed out waiting for the text editor to get the keyboard). "
 "Acceptance job times: rendering-core 133 s, layout-width 74 s, theme-zoom 72 s, toolbar-navigation 107 s, trust-security 145 s.\n\n"
 "The `visual-3` job, which runs the walks, took 282 s on `main` before any walk, and 317 s (pull request run) and 328 s (heavy run) at `5d1c302`.\n\n"
 + fold("Each walk fails when its path is broken", c4)
 + fold("What the walks and acceptances simulate", c5)
 + fold("Additions to the simulated window and the walk bench", c17)
 + fold("Time of each walk (Windows, local)", c3)
 + fold("Preview scenarios that had no test", c11))
i = s.index("## Test plan"); s = s[:i] + extra + s[i:]
a = s.index("## Test plan"); b = s.index("</details>") if "</details>" in s[a:] else s.index("## Internal references")
s = s[:a] + """## Test plan

- [x] New or changed tests (they fail on the previous code): the two product fix tests fail without their fix, and sampled walks fail on a broken path, checked at `5d1c302`
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `9ddaf84`, and on the content of `5d1c302` before it was committed (second run; one comment-thread timing test failed once under full load and passes alone)
- [x] Review: approved, committed as `5d1c302`
- [x] CI green at `5d1c302`, and every claim above verified at `5d1c302`

""" + s[s.index("## Internal references"):]
# fold everything after the known gaps
k = s.index("## Changes"); j = s.index("## Blast radius")
changes = s[k:s.index("## Impacts")]
if "<details>" not in s:
    s = s.replace(changes, "")
    s = s.replace("## Internal references", "</details>\n\n## Internal references")
    h = s.index("## Human decisions")
    g = s.index("## Known gaps")
    e = s.index("## Evidence")
    human, gaps = s[h:g], s[g:e]
    s = s[:h] + gaps + "<details>\n<summary>Details</summary>\n\n" + changes + human + s[e:]
open('work/pr-body.md', 'w', encoding='utf-8', newline='\n').write(s)
