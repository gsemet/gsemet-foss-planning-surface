import sys
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    data = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in data
    text = data.replace("\r\n", "\n")
    found = text.count(old)
    if found != count:
        sys.exit(f"{path}: expected {count} of {old[:80]!r}, found {found}")
    text = text.replace(old, new)
    p.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))

sub("test/page/modules/mermaidError.test.ts", '''test("K3: an invalid diagram rendered several times''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-004#S4
test("K3: an invalid diagram rendered several times''')
sub("test/page/modules/editActions.test.ts", '''const ALIGN_TABLE = ''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-005#S2
test("T26: mermaid in an empty document starts at its first line, first label selected", () => {
  const out = applyTo("mermaid", "", [0, 0])!;
  assert.ok(out.value.startsWith("```mermaid\\n"), JSON.stringify(out.value));
  assert.equal(out.value.slice(...out.selection), "Start");
});

const ALIGN_TABLE = ''')
