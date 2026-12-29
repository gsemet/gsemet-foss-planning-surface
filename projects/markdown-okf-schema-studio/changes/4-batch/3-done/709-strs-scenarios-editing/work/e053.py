P = "test/core/paste/htmlToMarkdown.test.ts"
EDITS = [
    (P, '  // @tests_req SwRS-MDOKFSTUDIO-EDIT-114#S2\n  {\n    name: "no attribute',
     '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S6
  { name: "an empty quote gives no line", html: "<blockquote></blockquote><p>x</p>", markdown: "x" },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-113#S8
  {
    name: "angle brackets, an underscore at a word edge and a quote or list marker at a line start are escaped",
    html: "<p>&lt;tag&gt; _edge_ in_side</p><p>&gt; quoted</p><p>- item</p><p>+ plus</p><p>3) three</p>",
    markdown: "\\\\<tag> \\\\_edge\\\\_ in_side\\n\\n\\\\> quoted\\n\\n\\\\- item\\n\\n\\\\+ plus\\n\\n3\\\\) three",
  },
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-114#S2
  {
    name: "no attribute'''),
]
