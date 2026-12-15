# Rewrite requirement texts, part 4: workspace, embed, delivery, checks

Rewrite the in-force requirements of the scopes below so they follow the requirements guidelines delivered by the restructure CR (restructure-requirements-pure-gfm-scope-): titles in one third-person form; descriptions as one EARS sentence with a single SHALL (60 words at most) and the system name chosen by the owner as subject; user needs in the third person ("A writer needs ... so that ..."), nothing in the first person; refusals, boundaries and failures as scenarios, not extra SHALLs; SwRS that carry several behaviours split (new IDs by `okfreq new`, markers moved with the code and tests); implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes; every scenario carries a kind; no use case diagram in a SwRS; no "Rationale" section in a SwRS (moved to the StRS or to the verification notes).

Constraint: markers (@implements_req / @tests_req / @accepts_req) move with any split or renumbering; verification by `okfreq trace` counts before and after; approved StRS follow the owner's agreement recorded in the restructure CR. The wording checks stay advisory warnings in this CR unless stated below.

Why four CRs: the owner asked (2026-12-15) to cut the rewrite of about 100 StRS and 560 SwRS into several reviewable CRs, all in the running batch batch-01, one after the other in a stack. Parts: 1 syntax scopes (gfm, markdown-extensions, myst, diagrams); 2 frontmatter, preview, tables, trust; 3 editing, review; 4 workspace, embed, delivery and the switch of the wording checks to blocking.

This CR: part 4 of 4. Scopes: workspace, embed, delivery. Also: the wording checks one-shall and description-length of just requirements-lint become blocking (the other checks stay advisory), and every in-force requirement of every scope passes them.

Depends on: part 3 of the rewrite.

