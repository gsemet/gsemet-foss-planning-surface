"""Build the seed knowledge base: valid concepts, one with a warning, then `okfkb update`."""

from lib import HERE, put, run

kb = HERE / "seed" / "kb"
for old in (kb / "findings").glob("*.md"):
    old.unlink()


def concept(title, body):
    return (
        "---\n"
        "type: Concept\n"
        f"title: {title}\n"
        f"description: About {title.lower()}\n"
        "kb_status: active\n"
        "tags: [probe]\n"
        "---\n\n"
        f"# {title}\n\n{body}\n"
    )


put(kb / "concepts/target.md", concept("Target", "A stable idea."))
put(kb / "concepts/good.md", concept("Good", "See [broken](broken.md)."))
put(kb / "concepts/warned.md", concept("Warned", "A [missing page](nowhere.md)."))
put(kb / "concepts/broken.md", concept("Broken", "Links to [target](target.md) needle."))
put(kb / "concepts/sub/index.md", "# Contents\n\n- [Deep](deep.md)\n")
put(kb / "concepts/sub/deep.md", concept("Deep", "Deeper."))
for command in (("okfkb", "update", "kb"), ("okfkb", "update", "kb"), ("okfkb", "validate", "kb")):
    code, out, err = run("head", HERE / "seed", *command)
    print(command, code)
    print(out, err)
for name in ("concepts/broken.md", "concepts/target.md", "concepts/index.md", "index.md"):
    print("=== " + name)
    print((kb / name).read_text(encoding="utf-8"))
