# Hostile tests of `test/core/render/linearScans.test.ts` run against the base build (limit 1000 ms)

```text
✖ 12,000 distinct math spans in one paragraph are placed within a second (4835.3188ms)
✖ 40,000 unclosed div tags in one HTML block are searched for an admonition within a second (4609.4311ms)
✖ 100,000 spaces in a string of a front matter object are shown within a second (5230.7177ms)
✖ a data cell of 100,000 digits and a letter is read within a second, as text (7457.3851ms)
✖ a toctree entry holding 100,000 spaces is listed within a second (5266.8731ms)
✖ a first heading holding 60,000 spaces is read within a second (6143.2061ms)
✖ a first heading of 100,000 opening brackets is read within a second (4833.4211ms)
✖ a tag name followed by 100,000 spaces and no > is read within a second, as no context tag (5184.3686ms)
✖ the tag lines of 60,000 unclosed tags are read within a second (4680.2422ms)
✖ <details> and 100,000 spaces are read within a second (6783.5649ms)
✖ an unclosed <details> block with 450,000 spaces is read within a second (5277.2298ms)
✖ 20,000 <details> never closed wrap nothing, within a second (4544.2138ms)
✖ 20,000 <kbd> never closed wrap nothing, within a second (4019.8346ms)
✖ 20,000 <span style="color:red"> never closed wrap nothing, within a second (5004.8844ms)
✖ a comment thread beside 20,000 <details> never closed is read within a second (5351.8096ms)
✖ a glob of 14 wildcards is matched against a name of 30 letters within a second (5125.5616ms)
✖ a glob whose class starts with ] lists nothing within a second (3951.1975ms)
ℹ tests 17
ℹ suites 0
ℹ pass 0
ℹ fail 17
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 88486.0124
```

The `<div ` time assertion of `disallowedHtml.test.ts` (row 8e8f504f, limit 3 s) passes on base, as expected.
