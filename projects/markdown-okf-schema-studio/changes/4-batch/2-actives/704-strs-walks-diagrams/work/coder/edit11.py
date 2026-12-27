import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(__file__), "edit9lib.py"))
sub, m, M = ns["sub"], ns["m"], ns["M"]

f = "test/core/preview/contentPatch.test.ts"
sub(f, '// @tests_req SwRS-MDOKFSTUDIO-WORK-016#S1\ntest("T34: shell keys differ when Mermaid',
    '// @tests_req SwRS-MDOKFSTUDIO-WORK-016#S1\n' + m("028#S2") + 'test("T34: shell keys differ when Mermaid')
sub(f, 'test("CR 149: shell keys differ', m("028#S2") + 'test("CR 149: shell keys differ')
sub("test/session/diagReq.chart.requirements.test.ts", m("028#S1", "028#S2"), m("028#S1"))
f = "test/page/modules/vegaChart.test.ts"
sub(f, m("022#S2") + 'test("a YAML spec draws', m("022#S3") + 'test("a YAML spec draws')
sub(f, m("022#S2") + 'test("a Vega spec draws', m("022#S1") + 'test("a Vega spec draws')
sub("test/page/diagReq.svgClick.requirements.test.ts",
    m("026#S2") + 'test("in edit mode', m("026#S1", "026#S2") + 'test("in edit mode')
