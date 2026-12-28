# Temporary faults in the new search, to show the comparison test fails on each; restores the file.
import pathlib, subprocess
p = pathlib.Path("src/page/features/blankRunHosts.ts")
original = p.read_bytes()
mutations = {
    "holder ignores the order of the two lists": (b"(!otherHolds || quote.place < other.place)", b"true"),
    "holder found by each block's own end, not the reach": (b"reach: endLine > reach ? endLine : reach", b"reach: endLine"),
    "tie below takes the last block of the line": (b"blocks[firstIndex(blocks, (block) => block.line > run.endLine)]?.element;",
        b"blocks.findLast((block) => block.line === blocks.find((other) => other.line > run.endLine)?.line)?.element;"),
}
try:
    for name, (old, new) in mutations.items():
        assert original.count(old) == 1, name
        p.write_bytes(original.replace(old, new))
        subprocess.run("npx tsc -p .", shell=True, capture_output=True)
        result = subprocess.run("node --test out/test/page/blankRunSearch.test.js", shell=True, capture_output=True)
        print(name, "-> caught" if result.returncode else "-> NOT CAUGHT")
finally:
    p.write_bytes(original)
    subprocess.run("npx tsc -p .", shell=True, capture_output=True)
