import runpy, sys, os
ns = runpy.run_path(os.path.join(os.path.dirname(__file__), "edit9lib.py"))
sub, m, M = ns["sub"], ns["m"], ns["M"]

f = "test/page/modules/plantumlDiagram.test.ts"
sub(f, m("010#S1", "010#S3") + 'test("a local include is asked', m("010#S1") + 'test("a local include is asked')
sub(f, 'test("a refused include shows the host', m("010#S3") + 'test("a refused include shows the host')
sub(f, m("014#S3") + 'test("includes nested deeper', m("014#S2") + 'test("includes nested deeper')
sub(f, 'test("an include cycle is stopped', m("014#S3") + 'test("an include cycle is stopped')
sub(f, 'test("a diagram includes at most 64 files', m("014#S2") + 'test("a diagram includes at most 64 files')
sub("test/session/diagReq.plantuml.requirements.test.ts",
    m("012#S6", "012#S8") + 'test("the include watch is emptied', m("012#S8") + 'test("the include watch is emptied')
