"""Verifier's check of CR-591: nothing but the way `server.json` is read changed in the scenario.

Usage: python scenario_ast.py <base run_scenario.py> <head run_scenario.py>

It rewrites each `X.read_text(encoding="utf-8")` that the head replaced as `read_text(X)`, only for
the names that hold `server.json`, drops the new `read_text` imports and `surface_entry`'s
docstring, and compares the two syntax trees. It also counts the `check(...)` calls and compares
each call's first argument (the check's text), and lists every plain read of `server.json` left.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

SERVER_NAMES = {"server_json", "key_file"}


class Normalise(ast.NodeTransformer):
    def __init__(self) -> None:
        self.replaced = 0
        self.function = ""

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        outer, self.function = self.function, node.name
        if node.name == "surface_entry":
            node.body = node.body[1:]  # its docstring
        self.generic_visit(node)
        self.function = outer
        return node

    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.AST | None:
        if node.module == "chantier.core.files" and [a.name for a in node.names] == ["read_text"]:
            return None
        return node

    def visit_Call(self, node: ast.Call) -> ast.AST:
        self.generic_visit(node)
        f = node.func
        if isinstance(f, ast.Attribute) and f.attr == "read_text":
            target = ast.unparse(f.value)
            if (target in SERVER_NAMES or "server.json" in target
                    or (self.function == "writer_up" and target == "file")):
                self.replaced += 1
                return ast.Call(ast.Name("read_text", ast.Load()), [f.value], [])
        return node


def checks(tree: ast.AST) -> list[str]:
    found = [n for n in ast.walk(tree)
             if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "check"]
    return [ast.unparse(n.args[0]) for n in sorted(found, key=lambda n: (n.lineno, n.col_offset))]


def main() -> None:
    base_text, head_text = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:3])
    base, head = ast.parse(base_text), ast.parse(head_text)
    texts_base, texts_head = checks(base), checks(head)
    print(f"check() calls: base {len(texts_base)}, head {len(texts_head)}")
    print(f"check texts identical, in order: {texts_base == texts_head}")
    one, two = Normalise(), Normalise()
    left, right = ast.dump(one.visit(base)), ast.dump(two.visit(head))
    print(f"plain server.json reads rewritten in base: {one.replaced}; left in head: {two.replaced}")
    print(f"syntax trees identical once the reads are normalised: {left == right}")


if __name__ == "__main__":
    main()
