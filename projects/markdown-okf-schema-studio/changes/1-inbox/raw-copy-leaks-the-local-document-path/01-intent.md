# Intent

## Why

The editing use case walks (CR-705) found that the HTML a raw copy puts on the clipboard carries the
absolute path of the document, account name included, in `data-sphinx-source-file`. The path leaves
with whatever the user pastes into. The bug is older than the walks. The owner asked on 2026-12-27
to fix it before release 1.19.0.

## What

No copy, drag or export of the preview carries a local path that Studio itself added: this attribute
or any other. Editing, source mapping and pasting back into Studio keep working.
