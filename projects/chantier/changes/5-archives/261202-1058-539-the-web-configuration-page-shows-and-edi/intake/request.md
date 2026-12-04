# The web Configuration page shows and edits the fallback list

The web Configuration page shows and edits the fallback list

Part (c) of the `chantier-configure` CR (split on the spec-critic's finding, 2026-12-01). The owner's words (2026-12-01): the Configuration page of the web UI also shows and edits the fallbacks (ordered list) and the context size, so the `/chantier:configure` command and the page write the same file (« Y mettre les nouveaux réglages »).

What is asked: the Models tab of the Configuration page gets an editable fallback list per host (the key `hosts.<host>.fallback` comes from the part (a) CR), written by the existing configuration op. The context size appears only once a context setting exists (it is not added here). The web client's `DESIGN.md` is read first and kept true; the page's i18n and its tests follow; a change to what the board draws carries its screenshot rule. See `1-inbox/chantier-configure/work/spec-v1-before-split.md` for the first specification's text of this part.
