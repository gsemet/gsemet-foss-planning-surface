# Focus moves that may be taken back after a height change

Split from `page-own-scrolls-taken-back` on the owner's word (2026-12-23): `focus()` calls in 12 files of the page may move it, and that scroll may be taken back as the other deliberate scrolls are. None was seen to fail. Start with a run that shows which ones move the page. Files and reasoning: the specification of `page-own-scrolls-taken-back` before this split.
