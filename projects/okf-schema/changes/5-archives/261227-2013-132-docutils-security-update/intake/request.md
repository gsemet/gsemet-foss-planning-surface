# Update docutils to 0.23.1 or later

Two open Dependabot alerts on uv.lock (one high, TeX injection in the LaTeX writer; one medium, XSS through unescaped image alt text), both fixed in docutils 0.23.1. docutils comes only with the documentation tools (Sphinx, myst-parser), not with the installed package.