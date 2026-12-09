# Missing comment thread highlight

Source: owner's request with two screenshots (2026-12-09). In Studio the comment range is not highlighted for:
- a heading after a number: `### D01. <!-- COMMENT:t:start -->One daemon per user, thin clients around it<!-- COMMENT:t:end -->`;
- text inside a bold-lead paragraph: `**Rejected.** A <!-- start -->self-contained CLI<!-- end --> per call: ...`.
The threads exist in the Markdown; only the highlight is missing in the rendered view.
Related: `636-comment-on-a-title-captures-the-prev` (marker placement on headings).
