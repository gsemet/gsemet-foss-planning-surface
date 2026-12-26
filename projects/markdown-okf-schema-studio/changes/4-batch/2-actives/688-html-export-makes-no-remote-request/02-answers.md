# Answers

Short name: `export-remote`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner: the change makes the exported file do what `SECURITY.md` already says.

Routine points (Griller):

1. The exported file carries its own Content Security Policy, which allows what the export embeds (its style sheets, its images and fonts as `data:`) and nothing remote. The export holds no script today; the policy allows none.
2. The last guard of the export removes a remote `url(` from every attribute that can hold one (`style` and the SVG presentation attributes), and a remote `href` on an SVG `image` or `use`. A local `url(#id)` stays: the gradients of a chart must still draw.
3. Links the reader clicks (`http`, `https`, `mailto`) stay as today.
4. The same hardening in the sanitizer of the preview (remote `href` and `url()` on SVG `image`, `use` and presentation attributes) is in, as defence in depth: no document reaches it today, so it changes no rendering. If it turns out to change one, that part is left out and reported.
5. Tests that fail on the old code: the Vega `cursor` chart of the request, and one case per attribute family. One test opens an exported file in Chromium with a remote reference planted and checks that no request leaves.
6. `SECURITY.md` keeps its sentence; the release notes get one line.

Spec critic: due (a security promise, the export and the sanitizer, what a reader of an exported file gets).

Griller (2026-12-25), on the first specification: reviewed against the six points, nothing dropped. The writer measured that a mark's colour leaks as the `cursor` does; both are in. Its two questions are routine points, settled here for the writer's next run:

7. The last guard of the export covers every place an address can sit, by the same rule (kept: `#id` and `data:`): also `src`, `srcset` and `poster` on media elements, `background`, `href` on `feImage`, and the SMIL animation values (`to`, `from`, `by`, `values`). The request asks that no attribute names a remote resource; point 2 named only the cases known then. One test case per place. The policy stays the first barrier; this one holds when the content is pasted into a page without it.
8. `docs/security-evidence.md` (the item on the exported file) names the policy and its test, and "Export to HTML" in `docs/user/toolbar.md` says that opening the file contacts no server: one sentence each.

Owner's answers (2026-12-25), after the critic:

9. export-remote-Q1: **A SMIL animation value that holds a remote address.** The owner chose "A. Retirer si c'est une adresse": the export drops it whatever element it animates, only when the value is an address (a scheme, or `//host`); numbers and colours stay (`to="1"`, `values="0;1"`). The existing assertion that keeps `<animate attributeName="href" to="https://example.com/">` (`test/core/export/htmlExport.test.ts:417`) and the "kept" row of scenario S4 of `SwRS-MDOKFSTUDIO-PREVIEW-067` change, with the reason in the pull request. This narrows point 7 for the SMIL values: "relative paths count as remote" does not apply to them. Options not taken: kept when the animated element is an `a`; left to the policy alone.
10. export-remote-Q2: **The hardening of the preview sanitizer.** The owner chose "B. Dans cette CR": part 3 stays in this change, as point 4 says, with its clause (left out and reported if it changes a rendering). Options not taken: a CR of its own (the critic's recommendation); dropped.

Spec critic (2026-12-25): 7 points, 5 fixes applied without the owner, 2 questions (Q1 and Q2 above). The fixes, for the writer's next run:

- Finding 3: points 7 and 8 are folded into part 2, test 2, C3, "Release notes and documentation" and the table of decisions; the two questions leave the specification.
- Finding 4: part 3 states its own kept values for the sanitizer, which are not those of part 2. Today the `marker-*` check (`isSafeSvgPresentationValue`, `svgSanitizer.ts`) keeps `url(#id)` only and refuses `data:` and any scheme; for `href` the sanitizer already removes a `data:` address and turns a relative one into `#`. Part 3 follows the sanitizer's existing rule (`#id` only) for `fill`, `stroke`, `clip-path` and `mask`, and says what "remote" means for `href` on `image` and `use` there.
- Finding 5: "its time stays proportional to the length of the value" gets a test and an evidence item, measured the way CR-682 (batch-16) sets for such limits (`within` of `test/shared/hostileInputs.ts`, processor time). CR-682 also edits `test/security/html-policy.test.ts`: the specification names it as a change that touches the same file.
- Finding 6: `data`, `action` and `formaction`, which the guard's own `URL_ATTRIBUTES` already lists, follow the same rule, one test case each.
- Finding 7: C1 and C4 name Chromium as the browser of the proof. The sentence of `docs/user/toolbar.md` says what the file carries (its own policy, no remote reference), not a result in every browser.

The critic does not run again: both answers are options it drafted.

Griller (2026-12-25), on the second specification: reviewed against points 1 to 10, the five fixes and both answers applied, nothing dropped, no question left. Kept from the writer: `srcset` is read as a browser reads it (a comma inside a `data:` URI does not end the address), since the existing `srcsetCandidates` would make the guard drop embedded images; a SMIL value is also dropped when the address is inside a `url(`, and keeps `data:`; the sanitizer reuses its own check, so the new module serves the export only. The proof C12 needs the processor-time `within` of CR-682 (`other-timing-tests-that-fail-under-load`, active in batch-16): `depends.json` says so. The specification is final.
