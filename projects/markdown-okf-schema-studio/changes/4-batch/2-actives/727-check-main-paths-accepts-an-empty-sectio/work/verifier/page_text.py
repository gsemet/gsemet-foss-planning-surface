import re
import sys
from html.parser import HTMLParser

BLOCK = {"p", "div", "li", "ol", "ul", "h1", "h2", "h3", "h4", "tr", "section", "details", "summary"}
VOID = {"br", "img", "hr", "meta", "link", "input", "source", "col", "wbr"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip, self.depth = [], 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in {"svg", "script", "style"}:
            self.skip += 1
        if tag in BLOCK:
            self.out.append("\n")
        if tag in {"ol", "ul"}:
            self.depth += 1
        if tag == "li":
            self.out.append("  " * self.depth + f"<li {dict(attrs).get('class', '')}> ")
        if tag in {"h1", "h2", "h3", "h4"}:
            self.out.append(f"<{tag}> ")

    def handle_endtag(self, tag):
        if tag in {"svg", "script", "style"}:
            self.skip -= 1
        if tag in {"ol", "ul"}:
            self.depth -= 1
        if tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data.replace("\n", " ") + " ")


parser = Text()
parser.feed(open(sys.argv[1], encoding="utf-8").read())
for line in "".join(parser.out).split("\n"):
    if line.strip():
        print(re.sub(r"(?<=\S)\s+", " ", line).rstrip())
