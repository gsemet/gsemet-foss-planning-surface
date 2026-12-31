"""C32: every string literal of the CLI's package that holds `chief`, docstrings left out. Read only.

usage: python -I literals.py <checkout>
"""

import ast
import pathlib
import sys

root = pathlib.Path(sys.argv[1]) / "skills/chantier/scripts/cli/src/chantier"
count = 0
for path in sorted(root.rglob("*.py")):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    docs = {
        id(n.body[0].value)
        for n in ast.walk(tree)
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
        and n.body
        and isinstance(n.body[0], ast.Expr)
        and isinstance(n.body[0].value, ast.Constant)
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if "chief" in node.value.lower() and id(node) not in docs:
                count += 1
                print(f"{path.relative_to(root).as_posix()}:{node.lineno}: {node.value[:90]!r}")
print(f"literals with chief: {count}")
