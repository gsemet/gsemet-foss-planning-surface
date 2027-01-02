"""retag.py <worktree>: stdin = python defining RETAG = [(file, text of the line after the marker block, [new ids])].
Replaces the block of `tests_req` marker lines directly above that line with one line per id (same prefix),
keeping other comment lines; ids are given in full after "SwRS-MDOKFSTUDIO-EDIT-" when they start with a digit."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1])
spec = {}
exec(sys.stdin.read(), spec)
bad = 0
for path, anchor, ids in spec["RETAG"]:
    file = root / path
    raw = file.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(newline)
    found = [i for i, line in enumerate(lines) if anchor in line]
    if len(found) != 1:
        print("NOT APPLIED", path, anchor, len(found))
        bad += 1
        continue
    end = found[0]
    start = end
    while start > 0 and re.match(r"\s*(//|\*|#|/\*\*)", lines[start - 1]):
        start -= 1
    block = lines[start:end]
    marks = [i for i, line in enumerate(block) if "@tests_req" in line]
    indent = re.match(r"\s*", lines[end]).group(0)
    prefix = block[marks[0]][: block[marks[0]].index("@tests_req")] if marks else indent + "// "
    full = ["SwRS-MDOKFSTUDIO-" + ("EDIT-" + i if i[0].isdigit() else i) for i in ids]
    new = [prefix + "@tests_req " + i for i in full]
    at = marks[0] if marks else len(block)
    rest = [line for line in block if "@tests_req" not in line]
    block = rest[:at] + new + rest[at:]
    lines[start:end] = block
    file.write_bytes(newline.join(lines).encode("utf-8"))
    old = [lines_.split("@tests_req ")[1].replace("SwRS-MDOKFSTUDIO-", "") for lines_ in (raw.split(newline)[start:end]) if "@tests_req" in lines_]
    print(path, "|", anchor[:60], "|", " ".join(old), "->", " ".join(i.replace("SwRS-MDOKFSTUDIO-", "") for i in full))
print(bad, "not applied")
