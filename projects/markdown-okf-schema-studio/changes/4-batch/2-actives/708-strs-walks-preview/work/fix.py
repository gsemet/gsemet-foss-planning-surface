p='work/pr-body.md'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,(a,s.count(a)); s=s.replace(a,b,n)
r('"a lone raw <img> block is a mapped block with a source line"','"a lone raw &lt;img&gt; block is a mapped block with a source line"')
r("and every claim above verified at `5d1c302`","")
r("- [x] CI green at `5d1c302`\n","- [x] CI green at `5d1c302`\n") if False else None
s=s.replace("CI green at `5d1c302`, \n","CI green at `5d1c302`\n")
r('`test/core/render/mystFeatures.test.ts` "a one-line block carries','`test/core/render/renderReq.renderingCore.requirements.test.ts` "a one-line block carries')
r("of the allow-list are kept and a removed container","of the allow-list are kept, the nine others are text and a removed container")
r("four new Chromium page tests in `test:breakout`","eight Chromium page tests in four new files in `test:breakout`")
r("- Four new Chromium page tests run in `test:breakout`; the walks themselves run by `test:walks`.",
  "- Eight Chromium page tests in four new files run in `test:breakout`; the walks themselves run by `test:walks`.\n- The real-window walk of the reduced-motion path sets the preference by emulation.\n- The related requirement on failed renders gets the same correction, title included.")
r("- Where a preview requirement contradicted the product and the product behaviour was reasonable,","- A failed render: the requirement text is corrected (page kept, marked stale, with the reason); the product does not gain a list of diagnostics.\n- Where a preview requirement contradicted the product,")
r("This change adds, for each of the 28 paths of the 18 preview use cases, a test that walks it from start to end in a simulated host and one in real VS Code","This change gives each of the 28 paths of the 18 preview use cases a test that walks it from start to end in a simulated host and one in real VS Code (27 new of each)")
r("from a heavy run where the slowest group took 142 s and 98 s.","from a heavy run at `9ddaf84` where the slowest job took 142 s and its test step 98 s.\n- Requirements: a new acceptance criterion on link clicks in the preview, and corrected verification notes of three theme requirements.\n- Documentation: `CONTRIBUTING.md`, `docs/how-we-test.md` and the CI and requirements guidelines follow the new groups and limits.")
r("no longer also handed to the webview's own opener.","no longer also handed to the webview's own opener, so in edit mode a plain click on it only edits its block.")
r("### Each walk fails when its path is broken\n\n","### Each walk fails when its path is broken\n\nRun on Windows on an earlier state of the branch; seven of these breaks were run again at `5d1c302`.\n\n")
r("### Time of each walk (Windows, local)","### Time of each walk (Windows, local, on an earlier state of the branch)")
s=s.replace("007 S4 (not in the 92)","007 S4 (its earlier test did not check it)")
s=s.replace('"assert.equal(harness.messages.at(-1)?.type, "previewThemeModeChanged");"','"cycles preview theme modes and restores the saved selection"')
s=s.replace(" (round 3)","").replace(" since round 3","")
open(p,'w',encoding='utf-8',newline='\n').write(s)
