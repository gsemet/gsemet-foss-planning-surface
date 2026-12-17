# CR-117 coder, round 3 part A (fix of the round-2 blocking item)

Nothing committed. Worktree `okf-schema.worktrees/batch-02-CR-117`, HEAD `f87e521` plus uncommitted changes (stage 2 and this fix).

## Checklist

- Host rule on a bare element (`h1{color:red}`, `p`, `div{padding}`, `span`, `li`, `td{border}`) reaches the report: done (fixed)
  - `viewer.css`: one rule per element, inside the wrapper, in the confined `:where(.okfreq-report <tag>):not(x-o x-o x-o x-o x-o x-o)` form, placed before the class rules (same weight, so a class rule of the report or of a host wins).
  - HTML elements: a, b, strong, em, i, small, span, code, pre, blockquote, div, section, nav, details, summary, figure, p, ul, ol, li, h1-h4, table, thead, tbody, tfoot, tr, td, th, button. Each sets colour, font-family/size/weight/style, line-height, letter-spacing, text-transform, text-decoration, text-align, margin, padding, border, background and display, to the value the browser gave it (inherit for inherited text properties, UA defaults for margin/display/bold/italic/list style).
  - SVG: `svg` (box and text properties), `text` and `tspan` (fill, stroke, font parts, letter-spacing, text-transform, text-decoration, opacity), `g`, `path`, `circle`, `rect` (opacity, visibility).
  - Map line paint that came only from attributes is now also in the class rules, with the attribute values: `.metro .ln` fill none, stroke-width 7, round caps; `.ln.alt` and `.stem` stroke-width 2 and dash `3 3`. Reason: a host `path{stroke-width:1}` beat a presentation attribute.
- Test in `tests/test_okfreq_html_stylesheet.py`: done (`test_every_element_of_the_bodies_has_its_own_values_set_against_a_host_rule`): collects every tag in the chunks of `rich_project` plus the search results (h3, a, small, p) and checks the sheet has a rule for the bare tag inside the wrapper setting the property list for that kind of element.
- Look of the report and of `--html-site` pages unchanged: done as far as the CSS goes (values equal to the defaults; class rules come after and win); no browser here, so not looked at (see open).

## Open

- Not seen in a browser (none in this environment): the Verifier should view a page with host rules `p,div,span,li,td,h1,a{color:red;padding:1rem;border:1px solid red}` and check nothing changes, and compare a site page before/after.
- Limits: `path`, `circle`, `rect` keep paint set by attributes for the variants that differ per instance (pill dash `4 3`, `.tone` dash arrays, `stroke-linecap`/`stroke-width` of `.hit`, `.back`); a host rule on these bare shape elements can still change that paint. `transform` and geometry are left alone on purpose (a CSS rule would override the attributes). `title` and `desc` are not drawn. `input`, `label`, `kbd`, `header`, `footer`, `main` are only in the site frame (outside the wrapper) and are not covered by element rules.
- `unscoped` unclassed SVG `text` now has fill `--okfreq-ink` instead of black (none exists in the bodies: every text carries a class).

## Gates

- `.venv/Scripts/ruff.exe format src tests` : pass (90 files left unchanged)
- `.venv/Scripts/ruff.exe check src tests` : pass (after shortening one docstring)
- `.venv/Scripts/ty.exe check src` : pass
- `.venv/Scripts/mypy.exe src` : pass (no issues in 37 files)
- `.venv/Scripts/pytest.exe tests --no-cov -n 4 -q` : 2165 passed, 17 skipped (run before the last docstring edit)
- `.venv/Scripts/pytest.exe tests/test_okfreq_html_stylesheet.py --no-cov -q` : 11 passed, 1 skipped (after it; the skip is the round-3 doc equality check, part B)
- `just preflight` not run (reserved).
