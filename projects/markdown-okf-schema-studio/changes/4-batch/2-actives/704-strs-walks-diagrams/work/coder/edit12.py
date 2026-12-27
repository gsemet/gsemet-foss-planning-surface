import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edit9lib.py"))
sub, M = ns["sub"], ns["M"]
p = "test/page/drawioPage.test.ts"
sub(p, f"  {M}032#S1\n", "")
sub(p, f"{M}032#S2\n", "")
p = "test/core/preview/diagramSourcePanelStyles.test.ts"
sub(p, f"{M}035#S1\n", "", 2)
