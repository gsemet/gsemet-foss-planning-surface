"""C1, C10 and C11 again with markers on each SwRS, so that the base's W006 has nothing to say."""

import h

new = h.new


def marked(project, tier, *args, **kwargs):
    path = new(project, tier, *args, **kwargs)
    if tier == "swrs":
        rid = h.ident(path)
        for folder, name, tag in (("src", "m.py", "@implements_req"), ("tests", "test_m.py", "@tests_req")):
            (project / folder).mkdir(exist_ok=True)
            with (project / folder / name).open("a", encoding="utf-8") as out:
                out.write(f"# {tag} {rid}\ndef f_{len(rid)}():\n    pass\n")
    return path


h.new = marked
for fn in (h.c1, h.c10, h.c11):
    fn()
h.say("\nFAILS:", len(h.FAILS))
for item in h.FAILS:
    h.say(" -", item)
