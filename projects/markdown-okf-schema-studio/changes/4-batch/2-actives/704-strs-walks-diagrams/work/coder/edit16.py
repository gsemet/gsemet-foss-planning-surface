import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edit9lib.py"))
sub = ns["sub"]
D = "requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-"

sub(D + "036.md", "; a click in a real VS Code window is not run by a test of its own\n",
    "; a click in a real VS Code window (reading mode, then edit mode, on a Mermaid diagram read from a file) is walked by the acceptance of path S3 of StRS-MDOKFSTUDIO-DIAG-007 (test/integration/acceptance/diagrams.acceptance.ts)\n")

p = D + "012.md"
sub(p, "posts previewPlantUmlIncludesChanged once and renders nothing); the deferral while editing has no session test.\n",
    "posts previewPlantUmlIncludesChanged once and renders nothing; an include that changes while a block editor is open is told once the editor closes: editor-open scenario).\n")
sub(p, "- Known issue: the deferral of the message while an editor is open has no session test.\n", "")

sub(D + "003.md", """(a later theme is drawn only after the running pass ends)
""", """(a later theme is drawn only after the running pass ends)
- Method: test/page/modules/vegaPreview.test.ts `a theme change during a chart drawing is drawn after it, and the earlier drawing is kept` (a chart and a theme change while it is drawn)
""")

sub("requirements/tiers/log.md", """## 2026-12-27

""", """## 2026-12-27

### Use case walks of the diagrams area, tested and accepted: SwRS-MDOKFSTUDIO-DIAG scenarios all marked, markers corrected

Reason: CR-704. The use cases of the diagrams area had no walk of their paths, and 31 scenarios of the area had no test marker. No approved requirement changes; one row of a proposed requirement is reworded.

- StRS-MDOKFSTUDIO-DIAG-001 to DIAG-008: walks test and accept their paths.
- SwRS-MDOKFSTUDIO-DIAG-003 S5 (proposed): the row on a chart replaced while it is drawn described a state that cannot happen, since drawings run one at a time; it now says the newer drawing starts after the running one ends.
- SwRS-MDOKFSTUDIO-DIAG-001 S6, DIAG-002 S5, DIAG-003 S5, DIAG-004 S4, DIAG-005 S2, DIAG-006 S2 and S5, DIAG-007 S1 and S2, DIAG-008 S5 and S6, DIAG-009 S1, DIAG-010 S2 and S5, DIAG-012 S2 and S5, DIAG-013 S1, S3, S4 and S6, DIAG-015 S4 and S5, DIAG-016 S4 to S6, DIAG-017 S1 and S6, DIAG-018 S7, DIAG-019 S5, DIAG-028 S3, DIAG-047 S1: the scenarios that no test marked now have one.
- SwRS-MDOKFSTUDIO-DIAG-001, 003, 007, 008, 009, 010, 012, 014, 016, 017, 018, 019, 022, 026, 028, 032, 035, 046 and 047: markers that named another scenario are moved or removed.
- SwRS-MDOKFSTUDIO-DIAG-012 and DIAG-036 (proposed): the verification notes name the session test of a message held while an editor is open, whose known issue is removed, and the click walked in a real window.
- Verification: test/walks/diagrams.test.ts, test/integration/acceptance/diagrams.acceptance.ts, test/integration/acceptance/diagrams.vsix.acceptance.ts and test/integration/realInput/liveChart.ts.

""")
