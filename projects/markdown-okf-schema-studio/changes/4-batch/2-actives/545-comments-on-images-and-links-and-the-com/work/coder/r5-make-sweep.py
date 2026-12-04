# Writes r5-sweep.cjs: the round 4 alignment sweep, judging e315377 against the worktree.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
text = io.open(os.path.join(HERE, "r4-sweep.cjs"), "r", encoding="utf-8", newline="").read()
pairs = [
    ('require("C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base/out/src/core/mapping/rawCopyAlignment.js")',
     'require(path.join(root, "out/r5-e315/out/src/core/mapping/rawCopyAlignment.js"))'),
    ("(async () => {\n  const mode", "module.exports = { round4, deepQuotes, generated };\nif (require.main === module) (async () => {\n  const mode"),
    ('console.log("differences", diffs.length, count);',
     'console.log("differences", diffs.length, count);\n  console.log("e315 aligned and the worktree differs:", diffs.filter((d) => d.a).length);'),
    ("`r4-sweep-${", "`r5-sweep-${"),
]
for old, new in pairs:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
text = text.replace("// Sweeps base (f2fb635) against worktree alignment", "// Round 5: sweeps e315377 (\"base\" below) against worktree alignment")
io.open(os.path.join(HERE, "r5-sweep.cjs"), "w", encoding="utf-8", newline="").write(text)
