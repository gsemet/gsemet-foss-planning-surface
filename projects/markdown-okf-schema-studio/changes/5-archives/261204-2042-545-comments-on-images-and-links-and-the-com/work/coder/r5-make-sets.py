# Adds to r5-compare.cjs a second argument: the sets to run, so that each run stays short.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "r5-compare.cjs")
text = io.open(path, "r", encoding="utf-8", newline="").read()
pairs = [
    ("// Run from the worktree root: node --import ./scripts/register-myst-patches.mjs <this> [shards]",
     "// Run from the worktree root: node --import ./scripts/register-myst-patches.mjs <this> [shards [sets]]"),
    ("  const list = sources();\n", "  const wantedSets = new RegExp(`^(?:${process.env.R5_SETS || \".*\"})$`, \"u\");\n  const list = sources().filter((s) => wantedSets.test(s.set));\n"),
    ("path.join(OUT, \"differences.json\")", "path.join(OUT, `differences-${(process.env.R5_SETS || \"all\").replace(/[^\w-]+/gu, \"_\")}.json`)"),
    ("async function main(count) {\n", "async function main(count) {\n  if (process.argv[3]) process.env.R5_SETS = process.argv[3];\n"),
]
for old, new in pairs:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(text)
