import io, sys

def sub(path, old, new, count=1):
    with io.open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    crlf = "\r\n" in text
    body = text.replace("\r\n", "\n")
    if body.count(old) != count:
        sys.exit("%s: expected %d of %r, found %d" % (path, count, old[:90], body.count(old)))
    body = body.replace(old, new)
    if crlf:
        body = body.replace("\n", "\r\n")
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(body)

SES = "test/session/diagReq.plantuml.requirements.test.ts"
sub(SES, """test("JAR results reach a ready page as a content patch, and otherwise as the whole page", async () => {
  const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "diag-req-apply-")));
  try {
    const rendered = await renderDocument(root, path.join(root, "doc.md"), "```plantuml\\n@startuml\\nA -> B\\n@enduml\\n```\\n");
    const picture""", """test("JAR results reach a ready page as a content patch, and otherwise as the whole page", () => {
    // A page with the content container a patch replaces, as the preview builds it.
    const ready = '<!doctype html><html><head></head><body><main id="sphinx-myst-preview-content">'
      + '<div class="myst-diagram myst-plantuml-diagram" data-diagram-kind="plantuml">A</div></main></body></html>';
    const picture""")
sub(SES, "fixture.preview.webview.html = options.html ?? rendered.html;", "fixture.preview.webview.html = options.html ?? ready;")
sub(SES, """    assert.deepEqual(outcome({ html: "<html><body><p>x</p></body></html>" }), { patches: 0, pages: 0 }, "nothing changes and nothing to say");
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
  }
});""", """    assert.deepEqual(outcome({ html: "<html><body><p>x</p></body></html>" }), { patches: 0, pages: 0 }, "nothing changes and nothing to say");
});""")

with io.open(SES, encoding="utf-8", newline="") as f:
    text = f.read()
crlf = "\r\n" in text
body = text.replace("\r\n", "\n")
start = body.index('test("JAR results reach a ready page')
end = body.index("\n});\n", start)
head, block, tail = body[:start], body[start:end], body[end:]
lines = block.split("\n")
lines = [lines[0]] + [line[2:] if line.startswith("    ") else line for line in lines[1:]]
body = head + "\n".join(lines) + tail
with io.open(SES, "w", encoding="utf-8", newline="") as f:
    f.write(body.replace("\n", "\r\n") if crlf else body)
