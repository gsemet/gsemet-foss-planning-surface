Short name: `image-comments`

# Answers

1. visuals-Q1: **Code.** The commented content is not altered. The comment sits on the whole block and metadata points the thread(s) more precisely. The user: "Il faut trouver comment le faire sans altérer le code donc il faudrait mettre le commentaire sur tout le bloc mais des metadata qui donnent les metadata pour pointer plus précisément le ou les thread".
2. visuals-Q2: **Diagram.** The same, the target found by id, text or position in the source. The user: "Pareil il faut que l’on recherche par id ou texte ou position dans le code".
3. visuals-Q3: **Image.** The same, the metadata pointing one or several frames precisely. The user: "Pareil le commentaire est autour avec les metadonne pour pointer le ou les cadres précisément".
4. visuals-Q4: **Split.** Three CRs: code, then image, then diagram.
5. visuals-Q5: **Code granularity.** The exact passage, to the character.
6. visuals-Q6: **Lost target.** The thread stays on the whole block with a "target not found" mention, and the user can move or resize the target afterwards. The user: "Mention et l’utilisateur peut déplacer ou redimensionnemer s’il veut après".
7. visuals-Q7: **Destination.** The three change requests join batch-14.

Destination: running batch batch-14.
Spec critic: yes (what the user sees, a stored format, several areas).
- Owner (2026-12-10): precise targets cover images, and SVG inline or external ("Image et svg inline ou extérieur et code uniquement").

## Questions of the specification (2026-12-10)

- image-comments-Q1: **Draw directly on the image**; coordinates are stored in the image's native coordinates, so zoom and page margins do not shift them. SVG is dropped if it proves too complex. The user: "Directement sur l'image. Attention au zoom et marge de la page qui peut impacter il faudra convertir en coordonnée native de l'image. Pour svg je ne sais pas si c'est trop complexe on sort".
- image-comments-Q4: **Overlay only**, the image is never changed. The user: "Pardon ? Non on ne change pas l’image on rajoute un overlay avec les coordonnés proprement géré par dessus". Read by the Chief of Staff: a file replaced under the same address keeps its frames; "Target not found" only when the image is gone or its address changed.
- image-comments-Q8: **Two change requests**, create then move, stacked in batch-14.
- image-comments-Q11: **StRS-MDOKFSTUDIO-REVIEW-003 approved** with "selects text or draws frames on an image" and the rationale line.
- Settled by the Chief of Staff: several frames can be drawn while the Comment box is open (Q2). A plain click on an image inside a link still follows the link. SVG shown as an image file with a native size is in; inline `<svg>` and a picture with no native size are out (Q5). The other image kinds as proposed; a broken image takes no frame. Limits as proposed (Q6). Same review-skill scope as CR-588 (Q10). Stacked on CR-589 (Q9).
- Scope of this change request: creating and showing frames, "Target not found". Moving, resizing, removing a frame, and drawing frames on an existing whole-image thread go to `move-the-frames-of-an-image-comment` (Q3, Q7).
- Settled by the Chief of Staff: the four open questions of the specification are taken as proposed (frames cut to a smaller picture; a drag on a frame with the popover closed draws a new one; the S1 step option is covered, listed under approved requirements changed in the PR; two decimals).

## Spec critic (2026-12-10)

- image-comments-Q12: **Inline SVG is in this change** (an `svg` fence and a raw `<svg>` block take frames, in the picture's own units) (chosen: "Dans cette CR"). This replaces the inline SVG exclusion settled before.
- Settled by the Chief of Staff: (F1) a frame wholly outside a smaller picture: the thread shows the whole-image outline, like a thread without frames; (F3) for a thread with frames nothing else between its markers is marked, as CR-588 does for code; (F4) where the markers must widen to the whole block, frames can still be drawn and the host works out the image's rank from the image the page points at; add evidence creating on the second of two images with the same address in a widened block; (F5) frames can be drawn in edit mode too, a click keeps what edit mode does today.
- Apply as written: F1 (write the settled points as behaviour, remove the "question N" pointers, one evidence line each); F6: state the `{image}` placement as a rule this change adds (SwRS-226) or cite the test proving today's; F7: `src` escaped as the other attributes (`escapeAttribute`, `>` included), add `>` and `-->` to the evidence; F8: zoom 70 % and 200 %; F9: state the native-size rule by what the page measures, with the two SVG cases and the zoom and width cases in a real Chromium page test; F10: the stack above CR-589 is: this change, then `move-the-frames-of-an-image-comment`, then `move-a-text-comment-edges`; correct this header and note it for the other item; F11: add a check that "Copy as Markdown" and the export give the same output with and without a frame thread.
- Settled by the Chief of Staff: the two last questions are taken as proposed (`picture="svg"` for an inline SVG, found by rank; units from the top-left of the viewBox).
