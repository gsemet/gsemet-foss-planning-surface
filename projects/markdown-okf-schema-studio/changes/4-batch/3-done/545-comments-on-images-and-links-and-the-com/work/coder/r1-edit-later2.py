import io
path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/comments/inFilePlacement.ts"
text = io.open(path, encoding="utf-8", newline="").read()

def sub(old, new):
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)

sub('''    const addressed = [startOffset, endOffset]
      .some((offset) => offset !== undefined && WEB_ADDRESS.test(regionAt(scan, offset)?.text ?? ""));
    const indented = laterParagraphs(scan, plain().parse(source, {}));
    const page = {
      urls: addressed || indented.lines.size > 0 ? await shownUrls(source) : new Set<string>(),
      defines: definedReferences(source),
    };
''', '''    const indented = laterParagraphs(scan, plain().parse(source, {}));
    const addressed = [startOffset, endOffset]
      .some((offset) => offset !== undefined && WEB_ADDRESS.test(regionAt(indented.scan, offset)?.text ?? ""));
    const page = { urls: addressed ? await shownUrls(source) : new Set<string>(), defines: definedReferences(source) };
''')
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("ok")
