# Show "ready to close" instead of "NOT FINISHED" on the Costs receipt of a paused batch whose CRs have all ended

On the web board's Costs receipt, a paused batch whose CRs have all ended (merged, done, cancelled or abandoned; `isOpen` false for each) and that has at least one CR shows a green "READY TO CLOSE" stamp (fr "PRÊT À CLORE"), in the green of "done", with the shape, place and size of the current stamp. Any other batch that is not closed (running, a CR still open, or no CR at all) keeps the red "NOT FINISHED"; a closed batch shows no stamp. The receipt's state pill is unchanged.

Touches: `js/views/costs-receipt.js` (stamp), `css/views/costs-stamp.css`, `js/i18n/en-costs.js` and `fr-costs.js`, `DESIGN.md` ("Protected features" line, the user's word of 2026-12-15 to change it). "Copy as image" carries the new stamp (`costs-image.js` loads the same CSS). The web client's `DESIGN.md` is read first and kept true.

Destination: the running batch (batch-36).
