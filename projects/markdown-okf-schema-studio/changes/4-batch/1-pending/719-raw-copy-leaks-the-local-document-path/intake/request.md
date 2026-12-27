# Raw copy leaks the local document path

# A raw copy must not put the document's local path on the clipboard

Found by the editing walks (CR-705), pre-existing: the clipboard HTML of a raw copy carries the absolute path of the document, account name included, in `data-sphinx-source-file`, so it leaves with whatever the user pastes into. Fix before release 1.19.0 (the owner, 2026-12-27).
