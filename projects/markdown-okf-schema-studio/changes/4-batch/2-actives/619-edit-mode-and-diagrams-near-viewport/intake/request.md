# Make edit mode and diagrams cost only what is near the viewport

Part C of the P1 change request make-every-edit-cost-follow-the-changed- (steps 6 and 7 of its request), split out by the Chief of Staff on 2026-12-15. It runs after part A, which keeps that folder.

Text of steps 6 and 7 in the original request (2026-12-12):

- Draw each diagram when it comes near the viewport, as links already do: complete-with-diagrams 11.1 s and the Comment box 420 ms at 2 MB.
- Edit mode: fold in the restyle of the backlog item edit-mode-restyle-after-a-live-update (304383 elements restyled, tableRowMove.refresh rebuilds every handle), and profile the 14 to 32 s toggle after three commits before changing it.

Inbox items folded in: open-a-block-and-toggle-edit-mode-under-, draw-diagrams-when-they-come-near-the-vi, find-why-leaving-edit-mode-can-take-14-t.