"""Same as c4_breaks.py for the new-preview break, with what the reopened page saw printed."""
import pathlib, runpy, sys
source = (pathlib.Path(__file__).parent / "c4_breaks.py").read_text(encoding="utf-8")
old = """'? (saved ? saved.editMode === true : localStorage.getItem("last-edit") === "true")'"""
new = """'? (console.log("DBG", JSON.stringify(saved ?? null), localStorage.getItem("last-edit")), saved ? saved.editMode === true : localStorage.getItem("last-edit") === "true")'"""
assert source.count(old) == 1
source = source.replace(old, new).replace('r"Error|timed out|', 'r"DBG|Error|timed out|')
exec(compile(source, "c4_breaks_dbg", "exec"), {"__name__": "__main__"})
