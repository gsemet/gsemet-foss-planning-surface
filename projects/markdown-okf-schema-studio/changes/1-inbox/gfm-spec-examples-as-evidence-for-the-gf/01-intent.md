# GFM spec examples as evidence for the gfm requirements

Prove GFM compatibility of the `gfm` scope with a small, fixed set of examples taken from the GFM spec (tables, strikethrough, extended autolinks, task list items, tagfilter), rendered by the Studio and compared with the spec's expected HTML, with the known deviations documented (no e-mail autolinks; tagfilter replaced by the stricter sanitizer).

Why: the `gfm` scope holds only what is GFM / GitHub-compatible, but today GFM conformance rests on trust in the parser (myst-parser) and there is no spec-based test. The restructure CR (`restructure-requirements-pure-gfm-scope`) writes the note "the library is presumed conformant, known deviations: ..."; this CR adds the evidence, linked to the `gfm` StRS and SwRS through `@tests_req` markers.

Depends on: `restructure-requirements-pure-gfm-scope` (the new `gfm` scope and its IDs).
