"""C8 edge: two existing optional options of `note` moved into a new required exclusive group."""

exec(open(__file__.replace("c8g.py", "c8.py"), encoding="utf-8").read().split("if sys.argv")[0])


def group(required: bool) -> list[str]:
    root = shape._parser()
    top = next(a for a in root._actions if isinstance(a, argparse._SubParsersAction))
    p = top.choices["note"]
    g = p.add_mutually_exclusive_group(required=required)
    g._group_actions += [a for a in p._actions if {"--lease", "--draft"} & set(a.option_strings)]
    try:
        p.parse_args(["CR-1", "text"])
        refused = "no"
    except SystemExit:
        refused = "yes"
    print("old form `note CR-1 text` refused:", refused)
    return shape.differences(table, shape._walk("", root))


print("required group ->", group(True))
