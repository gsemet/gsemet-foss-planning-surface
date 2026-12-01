"""Run the CR's test function against prepared copies of the topic that each lack one term."""
import importlib.util, sys, pathlib
test_file, out_dir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sys.path.insert(0, str(test_file.parent))
spec = importlib.util.spec_from_file_location("t", test_file)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("server.stop", "board/api/protocol.py", '"server.stop":'),
         ("--stop-idle", "declare/serve.py", '"--stop-idle"'),
         ("X-Chantier-Board-Key", "board/key.py", 'HEADER = "x-chantier-board-key"')]
shipped = m.SCRATCH_TEXT
for term, src, where in cases:
    copy = shipped.replace(term, "REMOVED")
    p = out_dir / f"verifier-scratch-without-{term.strip('-')}.md"
    p.write_text(copy, encoding="utf-8")
    m.SCRATCH_TEXT = p.read_text(encoding="utf-8")
    try:
        m.test_the_verifiers_board_stop_names_what_the_code_reads(term, src, where)
        print(f"{term}: copy without it -> PASSED (test does not catch it)")
    except AssertionError:
        print(f"{term}: copy without it -> AssertionError (test fails, as it should)")
    m.SCRATCH_TEXT = shipped
    m.test_the_verifiers_board_stop_names_what_the_code_reads(term, src, where)
    print(f"{term}: shipped text -> passed")
