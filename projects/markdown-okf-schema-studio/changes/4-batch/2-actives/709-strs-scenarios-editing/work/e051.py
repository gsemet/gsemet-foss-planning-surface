p = "test/core/paste/htmlToMarkdown.test.ts"
s = open(p, encoding="utf-8", newline="").read()
S = "  // @tests_req SwRS-MDOKFSTUDIO-EDIT-%s\n"

def mark(prefix, ids):
    global s
    at = s.index("  {\n    name: \"" + prefix) if ("  {\n    name: \"" + prefix) in s else s.index("  { name: \"" + prefix)
    assert s.count("name: \"" + prefix) == 1, prefix
    s = s[:at] + "".join(S % i for i in ids) + s[at:]

mark("Google Docs:", ["113#S1", "113#S3"])
mark("Word: comments", ["113#S4"])
mark("web page: link, inline code", ["113#S2", "113#S6", "114#S2"])
mark("web page: code block", ["113#S5"])
mark("web page: simple table", ["113#S7"])
mark("web page: a table with a colspan", ["113#S7"])
mark("VS Code copy: several", ["113#S5"])
mark("VS Code copy of a document", ["113#S5"])
mark("VS Code copy: one line", ["113#S5"])
mark("ordered list, task item", ["113#S3"])
mark("unsafe link and data image", ["114#S1", "114#S3"])
mark("text that looks like Markdown", ["113#S8"])
mark("nothing readable", ["113#S9"])

extra = r'''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S1
  {
    name: "headings of every level; markers are left out inside a heading and an empty heading gives no line",
    html: '<h1>a</h1><h2><b>bold</b> <span style="font-style:italic">slanted</span></h2><h3>c</h3><h4>d</h4>'
      + "<h5>e</h5><h6>f</h6><h2> </h2><p>end</p>",
    markdown: "# a\n\n## bold slanted\n\n### c\n\n#### d\n\n##### e\n\n###### f\n\nend",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S2
  {
    name: "an image without alternative text is named image, a link without text is left out",
    html: '<p>a <img src="https://example.com/i.png"> <a href="https://example.com/"> </a>b</p>'
      + '<p><a href="my file.md">there</a></p>',
    markdown: "a [image](https://example.com/i.png) b\n\n[there](<my%20file.md>)",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S3
  {
    name: "an unchecked task box, and an unordered list inside an ordered one",
    html: '<ul><li><input type="checkbox"> Open</li></ul><ol><li>One<ul><li>Sub</li></ul></li></ol>',
    markdown: "- [ ] Open\n\n1. One\n   - Sub",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S4
  {
    name: "Word numbered and lettered paragraphs are numbered lines, each level indented by three blanks",
    html: '<p style="mso-list:l0 level1 lfo1"><span>1.&nbsp;</span>one</p>'
      + '<p style="mso-list:l0 level2 lfo1"><span>a)&nbsp;</span>two</p>'
      + '<p style="mso-list:l0 level3 lfo1"><span>•&nbsp;</span>three</p>',
    markdown: "1. one\n   1. two\n      - three",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S7
  {
    name: "the first row of a table of td cells is its header",
    html: "<table><tr><td>Head</td><td>Other</td></tr><tr><td>a</td><td>b</td></tr></table>",
    markdown: "| Head | Other |\n| --- | --- |\n| a | b |",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S7
  {
    name: "a table with a rowspan is not a table",
    html: '<table><tr><td rowspan="2">Tall</td><td>a</td></tr><tr><td>b</td></tr></table>',
    markdown: "Tall a\n\nb",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S7
  {
    name: "a table that holds a table is not a table",
    html: "<table><tr><td>Outer</td><td><table><tr><td>Inner</td></tr></table></td></tr><tr><td>c</td><td>d</td></tr></table>",
    markdown: "Outer Inner\n\nc d",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-114#S2
  {
    name: "no attribute but the few that are read changes the Markdown",
    html: '<h2 id="x" title="y" onclick="z()" data-k="v" lang="fr">Head</h2>'
      + '<p onmouseover="z()" title="t" aria-label="l">body <a href="https://example.com/" title="T" target="_blank" rel="r" onclick="z()">go</a>'
      + ' <img src="https://example.com/i.png" alt="i" title="T" width="10" onerror="z()"></p>',
    markdown: "## Head\n\nbody [go](https://example.com/) [i](https://example.com/i.png)",
  },
'''
end = "];\n\nfor (const { name, html, markdown } of CASES) {\n  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S8\n"
assert s.count(end) == 1
s = s.replace(end, extra + "];\n\nfor (const { name, html, markdown } of CASES) {\n")
open(p, "w", encoding="utf-8", newline="").write(s)

p = "test/core/paste/htmlToMarkdown.holes.test.ts"
s = open(p, encoding="utf-8", newline="").read()
M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-%s\n"
def swap(old, new, after):
    global s
    o = "".join(M % i for i in old) + after
    assert s.count(o) == 1, after
    s = s.replace(o, "".join(M % i for i in new) + after)
swap(["113#S9"], ["113#S1"], 'test("a span is bold')
swap(["113#S5", "113#S6"], ["113#S5"], 'test("a block is code only')
swap(["114#S1"], ["114#S3"], 'test("a link or image target is trimmed')
swap(["113#S8", "113#S9"], ["113#S2"], 'test("a target with a space')
s += '''
// @tests_req SwRS-MDOKFSTUDIO-EDIT-114#S3
test("web, mail and phone addresses, fragments and relative paths stay links, any other scheme keeps only the text", () => {
  for (const url of ["http://a.b/", "HTTPS://a.b/", "mailto:a@b.c", "tel:+331", "#part", "/root.md", "./here.md",
    "../up.md", "dir/name:v2.md", "page.md?v=a:b", "page.md#a:b"]) {
    assert.equal(linked(url), "[t](" + url + ")", url);
    assert.equal(pictured(url), "[i](" + url + ")", url);
  }
  for (const url of ["ftp://a.b/", "vscode://x", "file:///etc", "javascript:alert(1)", "data:text/html,x", "c:\\\\x.md"]) {
    assert.equal(linked(url), "t", url);
    assert.equal(pictured(url), "i", url);
  }
});
'''
open(p, "w", encoding="utf-8", newline="").write(s)
