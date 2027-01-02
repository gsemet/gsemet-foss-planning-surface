"""Verifier's check of the verdict's wording against the investigation's own SVG pairs.

For each failed source and its drawn twin, light and dark: remove the plantuml-src
processing instruction and, separately, the words inside <text>; say what still differs.
Reads the SVG files only.  python -I twins.py <svg folder>
"""
import re
import sys

PI = re.compile(r"<\?plantuml-src [^?]*\?>")
TEXT = re.compile(r"(<text\b[^>]*>)(.*?)(</text>)", re.S)

folder = sys.argv[1]
for kind in ("banner", "unsupported", "json", "yaml", "ebnf"):
    for mode in ("light", "dark"):
        base = open(f"{folder}/base_{kind}.{mode}.svg", encoding="utf-8").read()
        twin = open(f"{folder}/twin_{kind}.{mode}.svg", encoding="utf-8").read()
        same_without_pi = PI.sub("", base) == PI.sub("", twin)
        same_without_pi_and_words = TEXT.sub(r"\1\3", PI.sub("", base)) == TEXT.sub(r"\1\3", PI.sub("", twin))
        print(f"{kind} {mode}: equal but for the instruction={same_without_pi}; "
              f"equal but for the instruction and the words of texts={same_without_pi_and_words}; "
              f"instructions={len(PI.findall(base))}/{len(PI.findall(twin))}")
