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
- Scope here: only the second change request of image-comments-Q8 (moving, resizing, removing frames; frames on an existing whole-image thread).
- image-comments-Q12 (from CR-590): **Inline SVG is in** (an `svg` fence and a raw `<svg>` block take frames); this replaces the earlier exclusion.
- Settled by the Chief of Staff: eight grips per frame, drag the frame to move it, a remove control; the last frame has no remove control (as removing a target is out of scope for code); StRS-MDOKFSTUDIO-REVIEW-003 unchanged here; adding frames to a framed thread (up to 20) and replacing a not-found target are in.

## Spec critic (2026-12-10), settled by the Chief of Staff

- F2: only a thread with no target whose markers wrap that one picture and nothing else (picture alone, `{figure}`, `{image}`, `svg` block) can get frames; the host refuses the others (as CR-589 for code).
- F3: on a picture the open thread can take frames on, a press never closes the popover and a drag adds a frame; elsewhere it is a press outside as today and draws nothing in that gesture.
- F4: untouched frames are written exactly as stored; the host checks only the changed or new frame against the sent native size; a frame not drawn still counts.
- F5: a frame shown smaller than 8 by 8 CSS pixels can be moved and removed; a resize can only grow it until 8 by 8.
- Apply as written: F1: delete every "see question N", write each settled point as behaviour where it applies, name `picture="svg"` as CR-590's answers settle it.
- Settled by the Chief of Staff: a picture already holding 20 frames cannot take more, so a press on it outside the frames closes the popover (as the specification writes F3).
