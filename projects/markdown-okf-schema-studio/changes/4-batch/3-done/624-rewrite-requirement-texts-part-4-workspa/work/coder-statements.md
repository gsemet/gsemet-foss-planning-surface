# CR-624 round 2: statements, old and new

Old: `git show <base>:<path>`; new: the worktree. Descriptions only; a requirement whose description did not change is left out.


## strs workspace

### StRS-MDOKFSTUDIO-WORK-001

- Old: When a writer or reader asks for a preview of a Markdown file, the Studio SHALL show its rendered preview in the editor group beside the text editor, or as a tab that stays on the file for the Open With choice, while leaving the built-in Markdown preview, its commands and its settings untouched.
- New: When a writer or reader asks for a preview of a Markdown file, Markdown OKF Studio SHALL show its rendered preview beside the text editor or as a tab on that file, leaving the built-in Markdown preview, its commands and its settings untouched.

### StRS-MDOKFSTUDIO-WORK-002

- Old: When a writer moves to another Markdown file, the Studio SHALL switch the side preview to that file and name it in the panel title, and, when a reader asks for a refresh, render the shown document again from its current text and keep the reading position.
- New: When a writer moves to another Markdown file or a reader asks for a refresh, Markdown OKF Studio SHALL show the active file in the side preview, name it in the panel title, and render it again from its current text at the reading position.

### StRS-MDOKFSTUDIO-WORK-003

- Old: When a writer changes a Markdown file, saved or not, or a file or a setting that an open preview depends on changes, the Studio SHALL update that preview in place with the typed text, changing only what changed, without saving the file or reopening the preview.
- New: When a writer changes a Markdown file, saved or not, or a file or setting that an open preview depends on changes, Markdown OKF Studio SHALL update that preview in place, changing only what changed, without saving the file or reopening the preview.

### StRS-MDOKFSTUDIO-WORK-004

- Old: While a preview waits for a render, shows a render that failed, recovers from one or has no usable source file, the Studio SHALL say so in the preview and, for a missing source, say why.
- New: While a preview waits for a render, shows a failed render, recovers from one or has no usable source file, Markdown OKF Studio SHALL say so in the preview and, for a missing source, say why.

### StRS-MDOKFSTUDIO-WORK-005

- Old: When a writer scrolls the text editor or a reader scrolls or clicks in the preview, the Studio SHALL bring the other pane to the same place in the document, as the scroll synchronization settings allow, and keep the preview on the same text when it updates, resizes or the text above it changes.
- New: When a writer scrolls the text editor or a reader scrolls or clicks in the preview, Markdown OKF Studio SHALL bring the other pane to the same place, as the settings allow, and keep the preview on the same text through updates.

### StRS-MDOKFSTUDIO-WORK-006

- Old: When VS Code restores its window or a reader returns to a document, the Studio SHALL bring the previews back on their documents at the reading state they had, give each document its own reading place and view choices, and keep the view choices the reader made for the workspace, leaving every file as it was.
- New: When VS Code restores its window or a reader returns to a document, Markdown OKF Studio SHALL bring the previews back on their documents at the reading state they had and keep the reader's view choices for the workspace.

### StRS-MDOKFSTUDIO-WORK-007

- Old: When a reader opens the Studio settings in the settings editor, the Studio SHALL list them in titled groups, each in a fixed order, with their defaults and descriptions.
- New: When a reader opens the Studio settings in the settings editor, Markdown OKF Studio SHALL list them in titled groups, each in a fixed order, with their defaults and descriptions.

### StRS-MDOKFSTUDIO-WORK-008

- Old: When a reader closes a preview or a document, removes a workspace folder or deactivates the extension, the Studio SHALL stop the work of the previews concerned, leave no watcher, Problems entry or late result behind, and keep a preview whose workspace folder was removed on its panel with restricted reads.
- New: When a reader closes a preview or a document, removes a workspace folder or deactivates the extension, Markdown OKF Studio SHALL stop the work of the previews concerned and leave no watcher, Problems entry or late result behind.

### StRS-MDOKFSTUDIO-WORK-009

- Old: When a jump moves a Markdown text editor to a line while the side preview follows the editor, the Studio SHALL mark that line in the side preview, and when the reader asks for the raw text of a Markdown file, the Studio SHALL open the text editor and never replace it by a Studio tab, the reader SHALL be able to open a Studio tab at a line from the text editor and by a link, Back or Next inside a Studio tab, while the reader who wants every Markdown file in Studio uses the editor association of VS Code.
- New: When a jump moves a Markdown text editor to a line while the side preview follows it, Markdown OKF Studio SHALL mark that line in the side preview, and open a Studio tab at a line or the raw text on request, never replacing a text tab by a Studio tab.

### StRS-MDOKFSTUDIO-WORK-010

- Old: When the writer splits a Studio tab of a Markdown document, the Studio SHALL show the raw text beside Studio, scroll and follow the Markdown document opened in either pane together while the anchor button is on, and keep each pane to its role.
- New: When a writer splits a Studio tab of a Markdown document, Markdown OKF Studio SHALL show the raw text beside Studio and, while the anchor button is on, scroll the panes together and follow the document opened in either.


## strs embed

### StRS-MDOKFSTUDIO-EMBED-001

- Old: When a web application creates a Studio in a container with a Markdown text and its own files, the Studio SHALL show and edit that text in a sandboxed frame, report every change it makes to the application, and take no text, mode or theme from anywhere but the application.
- New: When a web application creates a Studio in a container with a Markdown text and its own files, Markdown OKF Studio SHALL show and edit that text in a sandboxed frame, report every change to the application and take no text, mode or theme from elsewhere.


## strs delivery

### StRS-MDOKFSTUDIO-DELIV-001

- Old: Where the writer installs the Studio plugin in an agent host, the Studio SHALL ship a writing skill that lets the agent write Markdown the Studio renders without error.
- New: Where the writer installs the Studio plugin in an agent host, Markdown OKF Studio SHALL ship a writing skill that lets the agent write Markdown that the Studio renders without error.

### StRS-MDOKFSTUDIO-DELIV-002

- Old: When a maintainer tags a version, the Studio release process SHALL proceed only after the heavy CI run is green, with manifests that carry the package version and reviewed release notes.
- New: When a maintainer tags a version, Markdown OKF Studio SHALL proceed with the release only after the heavy CI run is green, with manifests that carry the package version and reviewed release notes.

### StRS-MDOKFSTUDIO-DELIV-003

- Old: The Studio SHALL publish a site on GitHub Pages where a reviewer browses use cases, behaviours, coverage, the e2e gallery and the videos without building anything.
- New: Markdown OKF Studio SHALL publish a site on GitHub Pages where a reviewer browses use cases, behaviours, coverage, the e2e gallery and the videos without building anything.


## swrs workspace

### SwRS-MDOKFSTUDIO-WORK-001

- Old: When VS Code loads the extension manifest, the extension SHALL declare VS Code 1.95 as its lowest supported version and as its only activation events the two Studio commands, the Studio Open With editor, the Studio preview panel serializer and the Markdown language, and start only its registrations and the restore of the editor association at activation, leaving the preview engine, the watchers and the diagnostics to the first Studio preview, and contribute no command whose identifier starts with markdown. and no language and no grammar, so that the built-in Markdown support is neither activated nor replaced, and declare that it supports the VS Code Agents window, so that VS Code enables it there without a user setting.
- New: When VS Code loads the extension manifest, Markdown OKF Studio SHALL declare as its only activation events its two commands, its Open With editor, its preview panel serializer and the Markdown language, and start only its registrations and the editor association restore at activation.

### SwRS-MDOKFSTUDIO-WORK-002

- Old: When a task the extension starts without waiting for it (a background write, a debounced refresh or a post to the page) is rejected, the extension SHALL report the failure to the logger of the host, the Markdown OKF-Schema Studio output channel in VS Code, instead of leaving an unhandled rejection or writing to the console.
- New: When a task that Markdown OKF Studio starts without waiting for it is rejected, Markdown OKF Studio SHALL report the failure to the logger of the host instead of leaving an unhandled rejection or writing to the console.

### SwRS-MDOKFSTUDIO-WORK-003

- Old: When a reader runs Open Preview to Side on a saved Markdown file, the extension SHALL show that file in the side preview that follows the active editor, by creating that preview beside the active editor when none is open and otherwise revealing it, and offer the command only for a resource whose extension is .md; the extension SHALL preview only a saved file with the extension .md, taken from the active editor (a text editor, a text diff, or the Studio Open With tab) or from a file URI the command receives, ignore an argument that is not a URI of the file scheme, and otherwise show the message Open a Markdown file to use Markdown OKF-Schema Studio. or the error Cannot open {path}: {reason} and open no preview.
- New: When a reader runs Open Preview to Side on a saved Markdown file, Markdown OKF Studio SHALL show that file in the side preview that follows the active editor, creating the preview beside the editor when none is open and otherwise revealing it.

### SwRS-MDOKFSTUDIO-WORK-004

- Old: When a preview renders a document in the VS Code host, the extension SHALL keep the text editor responsive during a long render, stop a render that a newer edit, a cancel or a closed preview supersedes, and still render when no background thread can start.
- New: When a preview renders a document in the VS Code host, Markdown OKF Studio SHALL keep the text editor responsive during a long render, and still render when no background thread can start.

### SwRS-MDOKFSTUDIO-WORK-005

- Old: When a reader opens a .md file with the optional Markdown OKF-Schema Studio editor through Open With, the extension SHALL resolve the editor at once and show that file in a tab that keeps showing it whatever editor becomes active, leave the other previews open, and show a page that names the refusal or the failure when the document is not a saved .md file or the preview cannot be created.
- New: When a reader opens a .md file with the Studio editor through Open With, Markdown OKF Studio SHALL show that file in a tab that keeps showing it whatever editor becomes active, and leave the other previews open.

### SwRS-MDOKFSTUDIO-WORK-006

- Old: When a preview panel is created, restored, switched to another document or finishes a render, the extension SHALL title the side preview Studio · {file name}, a fixed preview with the bare file name, and a panel with no known document Studio, using the title of the document the panel shows.
- New: When a preview panel is created, restored, switched to another document or finishes a render, Markdown OKF Studio SHALL title the panel with the file name of the document it shows, prefixed Studio for a side preview that follows the editor.

### SwRS-MDOKFSTUDIO-WORK-007

- Old: When another saved Markdown file becomes the active editor, or a text diff whose real file is another saved Markdown file becomes the active tab, the extension SHALL switch only the newest side preview that follows the editor to that file, show Preview pending with the message Following the active Markdown editor. until its render ends, apply only the last requested document when the editor changes during the switch, and leave the preview unchanged for any other editor change.
- New: When another saved Markdown file becomes the active editor, or a text diff of one becomes the active tab, Markdown OKF Studio SHALL switch only the newest side preview that follows the editor to that file, and leave it unchanged for any other editor change.

### SwRS-MDOKFSTUDIO-WORK-008

- Old: When a reader runs Refresh Preview, by the command or by the Refresh button, the extension SHALL render the document of the newest live preview again from its buffer, unsaved text included, doing nothing when the active text editor shows another document.
- New: When a reader runs Refresh Preview, by the command or the Refresh button, Markdown OKF Studio SHALL render the document of the newest live preview again from its buffer, unsaved text included, and do nothing when the active text editor shows another document.

### SwRS-MDOKFSTUDIO-WORK-009

- Old: When several previews are open, the extension SHALL give each its own session with its own document, render queue, file watchers and reading state, and, when VS Code restores several panels, let only the newest follow the active editor, the older ones becoming fixed previews titled with the bare file name.
- New: When several previews are open, Markdown OKF Studio SHALL give each its own session with its own document, render queue, file watchers and reading state.

### SwRS-MDOKFSTUDIO-WORK-010

- Old: When the text of a document changes, saved or not, the extension SHALL queue a render of the new text in every preview that shows that document, start it after a pause of 40 ms or of twice the last render time when that is longer (at most 1 s), or at once after a block edit is committed, let a running render finish first unless it has run more than 1 s and more than twice the wall-clock time of the last render when the newer render is due (then abort it), without writing to the shown file or to any build output folder of the workspace; a preview whose panel is hidden SHALL not render until the panel is shown, and previews of the same document, revision and render options SHALL share one render, except that the thread-only change of a comment action SHALL queue no render (SwRS-MDOKFSTUDIO-REVIEW-076).
- New: When the text of a document changes, saved or not, Markdown OKF Studio SHALL queue a render of the new text in every preview that shows that document, after a short pause, without writing to the shown file or to any build output folder of the workspace.

### SwRS-MDOKFSTUDIO-WORK-011

- Old: When a file that the shown render depends on is changed, created, deleted or renamed below the preview's root, or a markdownOkfSchemaStudio preview, plantuml or frontmatter setting changes, the extension SHALL render the shown document again or bring the page up to date, ignoring file events below build and tool folders of that root.
- New: When a file that the shown render depends on changes below the preview's root, or a Studio preview, PlantUML or frontmatter setting changes, Markdown OKF Studio SHALL render the shown document again or bring the page up to date, ignoring events below build and tool folders of that root.

### SwRS-MDOKFSTUDIO-WORK-012

- Old: When the preview shows a render state, the extension SHALL label the status Preview pending, Preview ready, Preview is stale, Preview unavailable, Preview source missing or Preview recovered, show a pending notice for a slow render and leave a page that is already shown unchanged while a render is pending, and ignore a pending notice whose visible field is not a boolean or whose label or message is not a string or is longer than 500 characters.
- New: When a preview shows a render state, Markdown OKF Studio SHALL label the status pending, ready, stale, unavailable, source missing or recovered, and show a pending notice for a slow render without changing a page that is already shown.

### SwRS-MDOKFSTUDIO-WORK-013

- Old: When the extension writes a status, it SHALL write an aside with role status and aria-live polite that holds the label in bold, the message in its own element and the diagnostics as a list, with every text as plain text and never as markup.
- New: When a status is written, Markdown OKF Studio SHALL write it as a polite live region that holds the label, the message and the diagnostics as plain text and never as markup.

### SwRS-MDOKFSTUDIO-WORK-014

- Old: When the source of a preview is not an existing Markdown file inside its root, the extension SHALL replace the page by the status Preview source missing with the reason of the case, and render the source again when its file is created.
- New: When the source of a preview is not an existing Markdown file inside its root, Markdown OKF Studio SHALL replace the page by the status Preview source missing with the reason, and render the source again when its file is created.

### SwRS-MDOKFSTUDIO-WORK-015

- Old: When a render finishes and the loaded page can take its content, the extension SHALL send only the new content of the page as a content patch, which the page applies in place and reports ready, instead of a new page document.
- New: When a render finishes and the loaded page can take its content, Markdown OKF Studio SHALL send only the new content as a content patch that the page applies in place, instead of a new page document.

### SwRS-MDOKFSTUDIO-WORK-016

- Old: When a render changes the page shell, for example a diagram engine or math appears or disappears, or cannot otherwise be applied to the loaded page as a content patch, the extension SHALL load a new page document instead of a content patch.
- New: When a render changes the page shell or cannot otherwise be applied to the loaded page as a content patch, Markdown OKF Studio SHALL load a new page document instead.

### SwRS-MDOKFSTUDIO-WORK-017

- Old: When the text of a previewed document changes by an undo, a redo or an edit that is neither the preview's own nor the writer typing, the extension SHALL make the blocks the change updated glow once for about 600 ms, with the text readable and nothing moved.
- New: When the text of a previewed document changes by an undo, a redo or an edit that is neither the preview's own nor the writer typing, Markdown OKF Studio SHALL make the updated blocks glow once, with the text readable and nothing moved.

### SwRS-MDOKFSTUDIO-WORK-018

- Old: When the text editor of a previewed document, or the side of a text diff that is that document's file, scrolls while the anchor mode is on, the extension SHALL record the editor's first visible line as the anchor of each preview of that document, owned by the editor, and scroll the preview so that this line sits at its reading line, without reporting that scroll back to the editor.
- New: When the text editor of a previewed document scrolls while the anchor mode is on, Markdown OKF Studio SHALL scroll each preview of that document so that the editor's first visible line sits at its reading line, without reporting that scroll back to the editor.

### SwRS-MDOKFSTUDIO-WORK-019

- Old: When the reader scrolls the preview to another source line or activates a rendered block outside edit mode, the extension SHALL reveal that source line in the visible text editor that shows the preview's file, as the settings allow, and leave every editor unmoved when no visible text editor shows that file or the report names another file.
- New: When the reader scrolls the preview to another source line or activates a rendered block outside edit mode, Markdown OKF Studio SHALL reveal that source line in the visible text editor that shows the file, as the settings allow, and leave every editor unmoved when none shows it.

### SwRS-MDOKFSTUDIO-WORK-020

- Old: When a preview is scrolled, rebuilt, re-laid out or edited, the extension SHALL define its scroll anchor as a source line (the editor's first visible line, and the preview's line at its reading line below the sticky heading band, with the very top of the page always being line 1) and keep that anchor through the update.
- New: When a preview is scrolled, rebuilt, re-laid out or edited, Markdown OKF Studio SHALL define its scroll anchor as a source line and keep that anchor through the update.

### SwRS-MDOKFSTUDIO-WORK-021

- Old: When the page reports its reading state while the reader scrolls, the extension SHALL write the state and post previewState at most once per 100 ms with the last state always reaching the host, record each valid report for the preview's document, and remember the reading state of at most the 200 most recent documents.
- New: When the page reports its reading state while the reader scrolls, Markdown OKF Studio SHALL write the state and post it at a bounded rate, the last state always reaching the host, and record each valid report for the preview's document.

### SwRS-MDOKFSTUDIO-WORK-022

- Old: When VS Code restores a Studio preview panel, the extension SHALL open in it the Markdown file its saved state names, with the saved reading position, open sections and Description column state, or show the status Preview source missing with the reason the panel cannot be restored.
- New: When VS Code restores a Studio preview panel, Markdown OKF Studio SHALL open in it the Markdown file its saved state names, at the saved reading place, or show the status Preview source missing with the reason it cannot be restored.

### SwRS-MDOKFSTUDIO-WORK-023

- Old: When a preview panel is closed, a document is closed, a workspace folder is removed or the extension is deactivated, the extension SHALL cancel the render queue and dispose the pending render stages, file watchers, subscriptions and Problems entries of the preview concerned, so that no late result reaches the panel, keeping every shared resource that another live preview still uses. A preview whose workspace folder is removed keeps its panel and shows its file with restricted reads.
- New: When a preview panel or a document closes, a workspace folder is removed or the extension deactivates, Markdown OKF Studio SHALL cancel the render queue and dispose the watchers, subscriptions and Problems entries of the preview concerned, keeping what another live preview still uses.

### SwRS-MDOKFSTUDIO-WORK-024

- Old: While the Studio runs, the extension SHALL open its side preview beside an open built-in Markdown preview and leave that preview, its commands, the native text diff and every markdown.preview setting and style setting of the built-in Markdown preview as they were.
- New: While the extension runs, Markdown OKF Studio SHALL open its side preview beside an open built-in Markdown preview and leave that preview, its commands, the native text diff and its settings as they were.

### SwRS-MDOKFSTUDIO-WORK-025

- Old: When a new side preview opens in an editor group that holds only that panel, the extension SHALL lock the group and, when that locked preview is closed, unlock the group it left empty, one tick later, only if no live preview occupies it.
- New: When a new side preview opens in an editor group that holds only that panel, Markdown OKF Studio SHALL lock the group and, when that preview closes, unlock the group it left empty only if no live preview occupies it.

### SwRS-MDOKFSTUDIO-WORK-026

- Old: The extension SHALL contribute exactly the settings of its settings registry, with their schema text and defaults generated into package.json, in the groups Preview, Editing, Frontmatter, Comments and PlantUML in that order, each setting with a unique order and a markdownDescription of at most 700 characters, reading a setting with nothing stored, and an absent or wrongly typed boot entry of the page, as its default.
- New: When the settings editor lists the Studio settings, Markdown OKF Studio SHALL contribute exactly the settings of its settings registry, in the groups Preview, Editing, Frontmatter, Comments and PlantUML in that order, each with a unique order and a description.

### SwRS-MDOKFSTUDIO-WORK-027

- Old: When the writer changes a view choice on the page, the extension SHALL keep it in the saved state of the panel, post it to the host with the identity of the page, and let the host validate it and store it for the workspace according to the table of view choices.
- New: When the writer changes a view choice on the page, Markdown OKF Studio SHALL keep it in the saved state of the panel, post it to the host with the identity of the page, and let the host validate it and store it for the workspace.

### SwRS-MDOKFSTUDIO-WORK-028

- Old: When a page opens, the extension SHALL start each view choice from the saved panel state, else the stored workspace value, else the default of that choice, except the theme mode, which starts from the stored workspace value before the saved panel state.
- New: When a page opens, Markdown OKF Studio SHALL start each view choice from the saved panel state, else the stored workspace value, else its default, except the theme mode, which starts from the stored workspace value first.

### SwRS-MDOKFSTUDIO-WORK-029

- Old: When a document opens in a panel, the extension SHALL start the page in preview mode, unless the saved state of that same document holds edit mode, and while the page is in preview mode the extension SHALL switch to edit mode when E is pressed alone outside any text field.
- New: When a document opens in a panel, Markdown OKF Studio SHALL start the page in preview mode, unless the saved state of that same document holds edit mode.

### SwRS-MDOKFSTUDIO-WORK-030

- Old: When the writer presses the VS Code save key binding with the focus in the side preview, the extension SHALL write the text typed in an open block or table-cell editor to the document and keep that editor open with its caret, write the value typed in an open frontmatter field of the properties table to the document and close that field, then save the document the preview shows.
- New: When the writer presses the VS Code save key with the focus in the side preview, Markdown OKF Studio SHALL write the text typed in an open editor of the preview to the document, then save the document the preview shows.

### SwRS-MDOKFSTUDIO-WORK-031

- Old: When a feature with an introduction first takes effect, the extension SHALL show its introduction notice once across sessions and workspaces, and when the reader runs Show Feature Introductions Again, the extension SHALL forget every shown introduction so that each shows once more.
- New: When a feature with an introduction first takes effect, Markdown OKF Studio SHALL show its introduction notice once across sessions and workspaces, until the reader runs Show Feature Introductions Again.

### SwRS-MDOKFSTUDIO-WORK-032

- Old: When the reader runs Open as Text on a Studio tab, the extension SHALL open the text editor of the same file in the same group, at the line shown at the top of the Studio page when it is known, close the Studio tab, and never replace that text editor by Studio, with or without the editor association of Markdown files.
- New: When the reader runs Open as Text on a Studio tab, Markdown OKF Studio SHALL open the text editor of the same file in the same group, at the line shown when it is known, close the Studio tab, and never replace that text editor by Studio.

### SwRS-MDOKFSTUDIO-WORK-033

- Old: When the host asks the page to reveal a source line, the page SHALL scroll silently so that the line sits at the reading line below the sticky heading band, unfold a folded heading section or a closed details block that holds it, and draw an arrow in the left margin and a light band at the exact line of a paragraph or of a code block itself, at the top of the enclosing block for any other block (a pipe table row, a tab item and the front matter have their own requirements), and at the nearest block for a line outside every block. When the request asks for the if-off-screen scroll, the page SHALL scroll only when the line is not already on screen below the sticky heading band, and SHALL always draw the marker.
- New: When the host asks the page to reveal a source line, the page SHALL scroll silently to that line, unfold any folded heading section or closed details block that holds it, and draw an arrow in the left margin and a light band at the line's place.

### SwRS-MDOKFSTUDIO-WORK-034

- Old: While a line marker is shown, the page SHALL keep it when the reader scrolls, draw it again at its source line after a re-render, a content patch or a layout change, and remove it when the reader presses the pointer in the page, when an edit starts, or move it when another line is requested.
- New: While a line marker is shown, the page SHALL keep it through scrolls and draw it again at its source line after a re-render, a content patch or a layout change, removing it on a pointer press in the page or an edit, and moving it when another line is requested.

### SwRS-MDOKFSTUDIO-WORK-035

- Old: In edit mode the page SHALL draw the line marker over neither the list item handles, the table row handles nor the block actions, and SHALL open no block editor on its own because of the marker.
- New: In edit mode, the page SHALL draw the line marker over no list item handle, table row handle or block action, and open no block editor because of the marker.

### SwRS-MDOKFSTUDIO-WORK-036

- Old: When a session (the side preview that follows the editor, or a Studio tab) holds a requested line, the session SHALL post the previewRevealLine message to its page once the page is ready and only once, SHALL post it at once when the page is already ready, and the requested line SHALL win over the reading place the page restored for its document. The requested line SHALL belong to a document and an age, and the session SHALL post it only to a visible page that shows that document, and only within 5 seconds, and the line SHALL take the anchor except in the if-off-screen mode, where the editor leads.
- New: When a session holds a requested line, Markdown OKF Studio SHALL post it once to a visible page that shows the document, as soon as the page is ready, and let it win over the reading place the page restored for its document.

### SwRS-MDOKFSTUDIO-WORK-037

- Old: When a text editor of an eligible Markdown file, or a side of a text diff whose real file is one, reports a selection change of kind Command with one selection that Studio did not expect, the host SHALL read it as a jump to the line of that selection in the real file, and SHALL never read a Keyboard, a Mouse or a no-kind change, or a change with several selections, as a jump.
- New: When a text editor of an eligible Markdown file reports a selection change of kind Command with one selection that Studio did not expect, the host SHALL read it as a jump to the line of that selection, and never read a keyboard, a mouse or a kindless change as a jump.

### SwRS-MDOKFSTUDIO-WORK-038

- Old: When a jump moves a Markdown text editor to a line, the side preview that follows the active editor SHALL show the line marker on that line of the jump's document, posting it only to a visible page that shows that document within five seconds and dropping it after that, whichever of the jump and the switch of document comes first.
- New: When a jump moves a Markdown text editor to a line, Markdown OKF Studio SHALL show the line marker on that line of the jump's document in the side preview that follows the active editor.

### SwRS-MDOKFSTUDIO-WORK-039

- Old: When the side preview marks the line of a jump, it SHALL ask the page to scroll only when the line is off screen and leave the scroll anchor to the editor while scrolling the preview with the editor is on, and SHALL ask the page to scroll the line to the reading line and take it as its anchor while that setting is off.
- New: When the side preview marks the line of a jump, Markdown OKF Studio SHALL scroll the page only when the line is off screen while scrolling the preview with the editor is on, and scroll the line to the reading line as the anchor while that setting is off.

### SwRS-MDOKFSTUDIO-WORK-040

- Old: While the side preview shows a line marker, the host SHALL tell the page to remove it when the text editor edits the marked document or when the side preview switches to another document, and SHALL keep it through scrolls and cursor moves.
- New: While the side preview shows a line marker, the host SHALL tell the page to remove it when the text editor edits the marked document or the side preview switches to another document, and keep it through scrolls and cursor moves.

### SwRS-MDOKFSTUDIO-WORK-041

- Old: When the reader moves the cursor with the keyboard or the mouse, or the editor reports a selection change of no kind, the side preview SHALL NOT show the line marker.
- New: When the reader moves the cursor with the keyboard or the mouse, or the editor reports a selection change of no kind, Markdown OKF Studio SHALL NOT show the line marker in the side preview.

### SwRS-MDOKFSTUDIO-WORK-042

- Old: When a link, Back or Next followed in the side preview that follows the editor opens another document at a line, the side preview SHALL mark that line once, and SHALL mark nothing for an anchor link or a Back or Next inside the same document.
- New: When a link, Back or Next followed in the side preview that follows the editor opens another document at a line, Markdown OKF Studio SHALL mark that line once, and mark nothing for an anchor link or a move inside the same document.

### SwRS-MDOKFSTUDIO-WORK-043

- Old: When the line marker is requested on a line of a pipe table, the page SHALL mark the row of that line, the header row for the delimiter line, wherever the table sits (top level, quote, alert, admonition, list item or tab item), and SHALL mark the top of the enclosing block for a line of a list-table, a captioned table, a raw HTML table or a line past the last row.
- New: When the line marker is requested on a line of a pipe table, the page SHALL mark the row of that line, or the header row for the delimiter line, wherever the table sits.

### SwRS-MDOKFSTUDIO-WORK-044

- Old: When the line marker is requested on a line inside a tab item that is not shown, the page SHALL select that tab and every hidden tab around the line, outermost first, the way a click does (the sets of the sync group follow, the focus does not move), unfold a folded section or a closed dropdown around the tab set first, and mark the exact paragraph or code line inside the shown tab, and SHALL select no tab for the tab-set line, nor for a later placement of the marker.
- New: When the line marker is requested on a line inside a tab item that is not shown, the page SHALL select every hidden tab around the line, outermost first, as a click does, and mark the exact line inside the shown tab.

### SwRS-MDOKFSTUDIO-WORK-045

- Old: When the line marker is requested on a line of the front matter, the page SHALL mark the properties table row of the property that holds the line (a multi-line value included) and expand a collapsed properties table first, and SHALL mark the top of the properties table, leaving a collapsed table collapsed, for a line that is no property line (a fence, a comment, a blank line).
- New: When the line marker is requested on a line of the front matter, the page SHALL mark the properties table row of the property that holds the line, expanding a collapsed properties table first.

### SwRS-MDOKFSTUDIO-WORK-046

- Old: When the extension activates and the user or the workspace settings hold the retired setting open.markdownFilesInStudio turned on, the extension SHALL write the workbench.editorAssociations entry *.md naming the Studio editor in that scope before it removes the retired setting from that scope, leave every other entry untouched, remove the leftover retired settings, and show nothing to the reader.
- New: When the extension activates and the user or workspace settings hold the retired setting that opened Markdown files in Studio, Markdown OKF Studio SHALL write the editor association for *.md naming the Studio editor in that scope, then remove the retired settings, showing nothing to the reader.

### SwRS-MDOKFSTUDIO-WORK-047

- Old: When the reader follows a link to a Markdown file, or Back or Next to a place in another Markdown file, in a Studio tab, the extension SHALL hand the target's line or anchor to the Studio tab that shows the target: it SHALL reveal a Studio tab of the target already open in any group in its own group instead of opening a second one (except in the Studio pane of a source/Studio pair, where the target opens in that pane), and SHALL hand a pending line to a new Studio tab once, removing it as soon as it is delivered.
- New: When the reader follows a link to a Markdown file, or Back or Next to a place in another one, in a Studio tab, Markdown OKF Studio SHALL hand the line or anchor of the target to the Studio tab that shows it, revealing one already open in any group instead of opening a second.

### SwRS-MDOKFSTUDIO-WORK-048

- Old: When the reader follows a link from a Studio tab to a Markdown file, the extension SHALL record the move in the Studio tab's navigation history only when the target opens in a Studio tab, sharing that history with a Studio tab the link created and appending the move to the own history of a Studio tab already open.
- New: When the reader follows a link from a Studio tab to a Markdown file, Markdown OKF Studio SHALL record the move in the navigation history of the Studio tab only when the target opens in a Studio tab, sharing that history with a tab the link created.

### SwRS-MDOKFSTUDIO-WORK-049

- Old: When the reader runs Open in Studio at This Line on a Markdown text editor, the extension SHALL open a Studio tab of the file in the text editor's group with the caret's line revealed and marked, and SHALL close no tab.
- New: When the reader runs Open in Studio at This Line on a Markdown text editor, Markdown OKF Studio SHALL open a Studio tab of the file in the group of the text editor with the caret's line revealed and marked, and close no tab.

### SwRS-MDOKFSTUDIO-WORK-050

- Old: When a new editor group opens whose only tab is a Studio tab of the Markdown document that the Studio tab active in the previously active group shows, and no source/Studio pair exists, the extension SHALL replace the Studio tab of the lower column by the text editor of the document and make the two groups the source/Studio pair.
- New: When a new editor group opens whose only tab is a Studio tab of the document the previously active Studio tab shows, and no source/Studio pair exists, Markdown OKF Studio SHALL replace the Studio tab of the lower column by the text editor of the document and make the two groups the pair.

### SwRS-MDOKFSTUDIO-WORK-051

- Old: While the source/Studio pair is linked, when a Markdown document other than the pair's becomes the active tab of one of its panes, the extension SHALL show that document in each pane in the pane's role, with the tab kind of the opening, and SHALL ignore non-Markdown documents, diffs and other groups.
- New: While the source/Studio pair is linked, when another Markdown document becomes the active tab of one of its panes, Markdown OKF Studio SHALL show that document in each pane in the role of the pane, ignoring non-Markdown documents, diffs and other groups.

### SwRS-MDOKFSTUDIO-WORK-052

- Old: When the reader presses the Anchor button in the Studio pane of the source/Studio pair, the extension SHALL switch scrolling together and document following at once, keep the button enabled while the pair exists, and show the Studio pane's document in the source pane when the link is turned on.
- New: When the reader presses the Anchor button in the Studio pane of the source/Studio pair, Markdown OKF Studio SHALL switch scrolling together and document following at once, keeping the button enabled while the pair exists.

### SwRS-MDOKFSTUDIO-WORK-053

- Old: After a window reload, when the group at the stored source column holds a Markdown text tab and the group at the stored Studio column holds a Studio tab, the extension SHALL restore the source/Studio pair without opening, moving or closing a tab, and SHALL otherwise drop the stored record.
- New: After a window reload, when the group at the stored source column holds a Markdown text tab and the group at the stored Studio column holds a Studio tab, Markdown OKF Studio SHALL restore the pair without opening, moving or closing a tab, and drop the stored record otherwise.

### SwRS-MDOKFSTUDIO-WORK-054

- Old: When one group of the source/Studio pair closes or a pane has no tab left in its role, the extension SHALL end the pair without closing or opening a tab, and SHALL keep the pair while Open as Text or Open in Studio leaves a tab of the role in the pane.
- New: When one group of the source/Studio pair closes or a pane has no tab left in its role, Markdown OKF Studio SHALL end the pair without closing or opening a tab, keeping it while Open as Text or Open in Studio leaves a tab of the role in the pane.

### SwRS-MDOKFSTUDIO-WORK-055

- Old: While a preview shows a document, the extension SHALL watch the folders of the files its render reads (the shown document, the files of its last good render, the linked targets of its frontmatter and the PlantUML includes it served) with one non-recursive watch per folder, shared by the previews of that folder, never a watch of the whole resource root, and SHALL drop an event of any other file before any file system call.
- New: While a preview shows a document, Markdown OKF Studio SHALL watch the folders of the files its render reads with one non-recursive watch per folder, shared by the previews of that folder, never the whole resource root, and drop an event of any other file before any file system call.

### SwRS-MDOKFSTUDIO-WORK-056

- Old: (new requirement)
- New: When VS Code loads the extension manifest, Markdown OKF Studio SHALL declare that it supports the VS Code Agents window, so that VS Code enables it there without a user setting.

### SwRS-MDOKFSTUDIO-WORK-057

- Old: (new requirement)
- New: When a newer edit, a cancel or a closed preview supersedes a render in progress, Markdown OKF Studio SHALL stop that render.

### SwRS-MDOKFSTUDIO-WORK-058

- Old: (new requirement)
- New: When VS Code restores several panels, Markdown OKF Studio SHALL let only the newest follow the active editor, the older ones becoming fixed previews titled with the bare file name.

### SwRS-MDOKFSTUDIO-WORK-059

- Old: (new requirement)
- New: Markdown OKF Studio SHALL share one render between previews of the same document, revision and render options, and defer the render of a hidden panel until it is shown.

### SwRS-MDOKFSTUDIO-WORK-060

- Old: (new requirement)
- New: When the reader switches back to a document, Markdown OKF Studio SHALL restore its reading state, keeping the state of the 200 most recently used documents.

### SwRS-MDOKFSTUDIO-WORK-061

- Old: (new requirement)
- New: When a setting has nothing stored, or a stored or boot value of the page is absent or of the wrong type, Markdown OKF Studio SHALL read the setting as its default.

### SwRS-MDOKFSTUDIO-WORK-062

- Old: (new requirement)
- New: While the page is in preview mode, Markdown OKF Studio SHALL switch to edit mode when E is pressed alone outside any text field.


## swrs embed

### SwRS-MDOKFSTUDIO-EMBED-001

- Old: When the page shows a local image or media, the web host SHALL ask the application for its address, and when the page reports that it failed to load SHALL ask once more for a fresh address, then leave the failure.
- New: When the page shows a local image or media, the host SHALL ask the application for its address, and ask once more for a fresh address when the page reports that the first one failed.

### SwRS-MDOKFSTUDIO-EMBED-002

- Old: When the application gives no find function, the web host SHALL search for files by listing the folder of the document and matching the pattern there, and SHALL search nowhere else.
- New: When the application gives no find function, the host SHALL search for files by listing the folder of the document and matching the pattern there, and nowhere else.

### SwRS-MDOKFSTUDIO-EMBED-003

- Old: When the page copies or pastes text, the web host SHALL use the clipboard of the browser, and SHALL answer the page that the copy failed when the clipboard refuses.
- New: When the page copies or pastes text, the host SHALL use the browser clipboard and answer the page that the copy failed when the clipboard refuses.

### SwRS-MDOKFSTUDIO-EMBED-004

- Old: When the host names controls to hide, the page SHALL not show the toolbar buttons, the Problems link and the paste of an image that those controls stand for, and SHALL show every other control as before.
- New: When the host names controls to hide, the page SHALL hide the toolbar buttons, the Problems link and the image paste that those controls stand for, and show every other control as before.

### SwRS-MDOKFSTUDIO-EMBED-005

- Old: When the host names a mode other than read-write, the page SHALL show no Edit button, SHALL not enter edit mode by the shortcut or a restored edit mode, and SHALL leave edit mode when the mode changes, and the session SHALL neither read nor write the stored edit mode.
- New: When the host names a mode other than read-write, Markdown OKF Studio SHALL show no Edit button, refuse the edit shortcut and a restored edit mode, leave edit mode when the mode changes, and neither read nor write the stored edit mode.

### SwRS-MDOKFSTUDIO-EMBED-006

- Old: When a flush of one session is asked, the session SHALL have its page write the typed text of the open block, wait for the document to be saved, and report whether this finished within the flush bound, without acting on another session.
- New: When a flush of one session is asked, Markdown OKF Studio SHALL have its page write the typed text of the open block, wait for the document to be saved, and report whether this finished within the flush bound, without acting on another session.

### SwRS-MDOKFSTUDIO-EMBED-007

- Old: When the document of a web host is edited, the host SHALL record one undo step per edit batch, SHALL undo and redo them by the keys the application forwards, SHALL drop the redo steps after a new edit and SHALL clear the history when the application sets a text.
- New: When the document of a web host is edited, Markdown OKF Studio SHALL record one undo step per edit batch, undo and redo the steps by the keys the application forwards, drop the redo steps after a new edit, and clear the history when the application sets a text.

### SwRS-MDOKFSTUDIO-EMBED-008

- Old: When the web host runs, it SHALL read no comment file and answer none from the application, and SHALL name the author of a comment from the user name the application gave, or Anonymous.
- New: When the Studio runs, the host SHALL read no comment file and answer none from the application, naming the author of a comment from the user name the application gave, or Anonymous.

### SwRS-MDOKFSTUDIO-EMBED-009

- Old: When an application calls createStudio with a container and a document, the Studio SHALL show that text, SHALL load nothing before the call, SHALL report each change of the text it makes through onChange, and SHALL refuse options that are not valid.
- New: When an application creates a Studio with a container and a document, Markdown OKF Studio SHALL show that text, load nothing before the call, report each change of the text it makes, and refuse options that are not valid.

### SwRS-MDOKFSTUDIO-EMBED-010

- Old: When the application sets a text, the Studio SHALL do nothing for the text it already shows, SHALL replace it without reporting a change and with a cleared undo history, and SHALL keep the new text aside and ask before replacing it when a block being edited or a typed text would be lost.
- New: When the application sets a text, Markdown OKF Studio SHALL do nothing for the text it already shows, replace it silently with a cleared undo history, and hold the new text and ask first when an open edit would be lost.

### SwRS-MDOKFSTUDIO-EMBED-011

- Old: When the application refreshes a Studio, changes its theme or changes its mode, the Studio SHALL read the files it shows again, SHALL repaint with the new theme, or SHALL apply the new mode, without recreating the page.
- New: When the application asks a Studio to read its files again or changes its theme or its mode, Markdown OKF Studio SHALL read the files again, repaint with the new theme or apply the new mode, without recreating the page.

### SwRS-MDOKFSTUDIO-EMBED-012

- Old: When the application disposes a Studio, the Studio SHALL write the text being edited and report the final text, then release everything it holds and resolve, and when the text cannot be written within the flush bound it SHALL reject and stay usable.
- New: When the application ends a Studio, Markdown OKF Studio SHALL write the text being edited, report the final text and release everything it holds, and reject and stay usable when the text cannot be written within the flush bound.

### SwRS-MDOKFSTUDIO-EMBED-013

- Old: When the document links to a file or an external address, the Studio SHALL hand the target to the application through onOpen and SHALL open nothing itself.
- New: When the document links to a file or an external address, Markdown OKF Studio SHALL hand the target to the application and open nothing itself.

### SwRS-MDOKFSTUDIO-EMBED-014

- Old: When the Studio keeps a preference, it SHALL store it under its own key prefix in the browser storage, and SHALL keep it in memory for the life of the instance when the storage is missing or refuses.
- New: When the Studio keeps a preference, Markdown OKF Studio SHALL store it under its own key prefix in the browser storage, or in memory for the life of the instance when the storage is missing or refuses.

### SwRS-MDOKFSTUDIO-EMBED-015

- Old: When a key reaches the Studio that it does not handle, the Studio SHALL hand it back to the application as a synthetic keydown on the container, and when the key is the save key it SHALL first write the open block and report the text, never saving a file itself.
- New: When a key reaches the Studio that it does not handle, Markdown OKF Studio SHALL hand it back to the application as a synthetic keydown on the container, first writing the open block and reporting the text when it is the save key, and never saving a file itself.

### SwRS-MDOKFSTUDIO-EMBED-016

- Old: When several Studios exist in one browser window, the web host SHALL start one render worker with the first of them, share it between them one render at a time, keep it when one of them is disposed, and stop it when the last one is disposed or when the render in flight is aborted.
- New: When several Studios exist in one browser window, the host SHALL start one render worker with the first, share it one render at a time, keep it when one is disposed, and stop it with the last one or when the render in flight is aborted.

### SwRS-MDOKFSTUDIO-EMBED-017

- Old: When a web application imports the embed package, the package SHALL load only its thin entry file until createStudio is first called, and SHALL create no frame, no worker and no listener at import time.
- New: When a web application imports the embed package, Markdown OKF Studio SHALL load only the thin entry file until createStudio is first called, creating no frame, no worker and no listener at import time.

### SwRS-MDOKFSTUDIO-EMBED-018

- Old: When a web application is built with Vite against the embed package, the package SHALL give each engine (Mermaid, Vega, PlantUML, draw.io, Excalidraw, the KaTeX styles) a chunk of its own, requested only for a document that needs it and once for all the instances of the page.
- New: When a web application is built with Vite against the embed package, Markdown OKF Studio SHALL give each engine a chunk of its own, requested only for a document that needs it and once for all the instances of the page.

### SwRS-MDOKFSTUDIO-EMBED-019

- Old: The embed package SHALL load no file by URL: its build SHALL fail on import.meta.url in the output or on a file that is neither JavaScript nor on the allowed list, and styles, fonts and engine code SHALL be strings inside its JavaScript.
- New: Markdown OKF Studio SHALL load no file by URL: its build fails on import.meta.url in the output or on a file that is neither JavaScript nor on the allowed list, and styles, fonts and engine code are strings inside its JavaScript.

### SwRS-MDOKFSTUDIO-EMBED-020

- Old: When the application's page is served under a content policy without unsafe-eval and the assets origin sends no Access-Control header, the embed package SHALL render every engine and the images of the application's files with no policy violation, the frontmatter schema validation included, and the package SHALL fail its build when a bundled input of the host or of the render worker evaluates a string as code without being listed.
- New: When the application's page is served under a content policy without unsafe-eval and the assets origin sends no Access-Control header, Markdown OKF Studio SHALL render every engine and the images of the application's files with no policy violation, schema validation included.

### SwRS-MDOKFSTUDIO-EMBED-021

- Old: When a page message of a type that changes the document reaches a session whose mode does not allow it, the session SHALL refuse it with an answer the page already shows and apply no edit, and SHALL allow every message of a type that changes nothing in every mode.
- New: When a page message of a type that changes the document reaches a session whose mode does not allow it, Markdown OKF Studio SHALL refuse it with an answer the page already shows and apply no edit, while allowing every message that changes nothing in every mode.

### SwRS-MDOKFSTUDIO-EMBED-022

- Old: When a host offers a notice, a confirmation, a file picker, a key hand-back or an image failure to the page, the page and the host SHALL exchange these as messages that each have a validator and a gate classification, and the VS Code host SHALL ignore the page's answers it has no handler for.
- New: When a host offers a notice, a confirmation, a file picker, a key hand-back or an image failure to the page, the page and the host SHALL exchange them as messages that each have a validator and a gate classification.

### SwRS-MDOKFSTUDIO-EMBED-023

- Old: When the web host reads, lists, finds or addresses a file, it SHALL ask the application only for a path under the project root, never for a comment file, and SHALL refuse every write, rename and delete.
- New: When a file is read, listed, found or addressed, the host SHALL ask the application only for a path under the project root and never for a comment file, and refuse every write, rename and delete.

### SwRS-MDOKFSTUDIO-EMBED-024

- Old: When the web host loads the page, it SHALL load it as the srcdoc of an iframe sandboxed with allow-scripts only, with a content policy that lists the origins of the image and media addresses the application gave, and no self origin.
- New: When the page is loaded, the host SHALL load it as the srcdoc of an iframe sandboxed with allow-scripts only, under a content policy that lists the origins of the image and media addresses the application gave and no self origin.

### SwRS-MDOKFSTUDIO-EMBED-025

- Old: (new requirement)
- New: When a bundled input of the host or of the render worker evaluates a string as code without being listed, Markdown OKF Studio SHALL fail its build.


## swrs delivery

### SwRS-MDOKFSTUDIO-DELIV-001

- Old: When a maintainer builds the Pages site, the build SHALL write the Requirements home at requirements/ that draws the chain from use case to test and where each marker sits (@implements_req in the code, @tests_req with a SwRS scenario in a test of any level, @tests_req with a StRS path on the simulated VS Code host and @accepts_req with a StRS path in real VS Code) and shows the figures of active requirements from the okfreq report, or states that the report was not generated when it is missing or unreadable, without failing the build, and SHALL keep requirements.html as a redirect to it. The figures SHALL include the StRS paths tested and accepted, the StRS covered and the SwRS scenarios tested; without the trace file the tested and accepted counts of paths and scenarios SHALL read n/a.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write a Requirements home that draws the chain from use case to test with the place of each marker, and shows the figures of active requirements from the okfreq report or states that the report was not generated.

### SwRS-MDOKFSTUDIO-DELIV-002

- Old: When the repository is checked, the writing skill for Studio SHALL contain only examples that the preview pipeline renders without a diagnostic or an unresolved directive, and that cover the syntaxes the skill lists.
- New: When the repository is checked, Markdown OKF Studio SHALL hold in the writing skill only examples that the preview pipeline renders without a diagnostic or an unresolved directive, and that cover the syntaxes the skill lists.

### SwRS-MDOKFSTUDIO-DELIV-003

- Old: When the repository is checked, the packaging SHALL provide a Claude Code plugin and marketplace, an Agent Plugins 1.0.0 plugin.json valid against its published JSON Schema, a Codex marketplace, a Codex plugin manifest with a complete interface object and a GitHub Copilot marketplace catalog, all resolving to the single folder of each skill (the writing skill and the review skill) with no copy, and SHALL keep the manifests out of the VSIX.
- New: When the repository is checked, Markdown OKF Studio SHALL provide the plugin and marketplace manifests of Claude Code, Codex and GitHub Copilot, all resolving to the single folder of each skill with no copy, and keep the manifests out of the VSIX.

### SwRS-MDOKFSTUDIO-DELIV-004

- Old: When a release version is set, the version script SHALL write the same version to package.json, package-lock.json, every plugin manifest and the plugin entry of the GitHub Copilot marketplace catalog in one commit with no Signed-off-by trailer, and the repository check SHALL fail when any of these versions differs from package.json.
- New: When a release version is set, Markdown OKF Studio SHALL write the same version to package.json, package-lock.json, every plugin manifest and the Copilot marketplace entry in one commit with no Signed-off-by trailer, and fail its check when any of them differs.

### SwRS-MDOKFSTUDIO-DELIV-005

- Old: Every push to main SHALL run the heavy jobs (`integration`, `acceptance`, `stress` and `perf`); when the push changes the package version, the CI workflow SHALL tag the commit only when they all succeed, and a push without a version change SHALL still run the tag step and create no tag.
- New: When a push to main changes the package version, Markdown OKF Studio SHALL tag the commit only after its heavy jobs (integration, acceptance, stress and perf) all succeed, and tag nothing for a push without a version change.

### SwRS-MDOKFSTUDIO-DELIV-006

- Old: The repository check SHALL fail when the package version has no valid notes file under docs/releases-notes/, and the release job SHALL publish that file as the GitHub release notes with its images attached to the release.
- New: When a version is released, Markdown OKF Studio SHALL fail its check when the package version has no valid notes file under docs/releases-notes/, and publish that file as the GitHub release notes with its images.

### SwRS-MDOKFSTUDIO-DELIV-007

- Old: When a maintainer builds the Pages site from the okfreq report, the build SHALL write the Requirements home with the three layers, the areas and the figures, and one page per active area that lists the use cases of the area, each use case shown with its full ID, without a page for a retired requirement. The page of a use case SHALL list each declared path with the files that test it and accept it, or its acceptance waiver and the reason.
- New: When a maintainer builds the Pages site from the okfreq report, Markdown OKF Studio SHALL write the Requirements home with the three layers, the areas and the figures, and one page per active area that lists its use cases with their full IDs, and none for a retired requirement.

### SwRS-MDOKFSTUDIO-DELIV-008

- Old: When a use case has a Main paths section, the viewer SHALL draw its page as a joined map in SVG at its natural size, with each state shared by several paths drawn once, one stroke per path on a shared step, a pill showing the full ID and the test count of each behaviour, a line above the map saying what a path, a situation and a step are, a legend naming each path, a phone list of the same states and behaviours, and a sentence comparing the ways through the map with the behaviours tested one by one, with no text or pill overlapping another, and when it has no Main paths the page SHALL say the paths are not written yet.
- New: When a use case has a Main paths section, Markdown OKF Studio SHALL draw its page as a joined map in SVG, with each shared state drawn once and each path told apart, with a legend, a phone list and a sentence comparing the paths with the behaviours tested.

### SwRS-MDOKFSTUDIO-DELIV-009

- Old: When a maintainer builds the Pages site, the viewer SHALL write one page per active SwRS that shows its rule, where it sits in the paths of its use case (naming the use case by its full ID), its scenarios, and the files that implement and test it at the commit of the build. With the trace file, the page SHALL list the tests of each declared scenario and mark an untested one missing.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write one page per active SwRS that shows its rule, its place in the paths of its use case, its scenarios, and the files that implement and test it, listing the tests of each scenario and marking an untested one missing.

### SwRS-MDOKFSTUDIO-DELIV-010

- Old: When a requirement is superseded, deprecated or archived, the viewer SHALL list it on the page of its parent with a link to its replacement, hide it until the History button is on, and write no page for it; the link to its replacement shows the full ID of the replacement.
- New: When a requirement is superseded, deprecated or archived, Markdown OKF Studio SHALL list it on the page of its parent with a link to its replacement, hide it until the History button is on, and write no page for it.

### SwRS-MDOKFSTUDIO-DELIV-011

- Old: When a maintainer builds the Pages site, the build SHALL write a search index of the areas, use cases, behaviours and files, with the retired requirements flagged so the page shows them only when History is on.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write a search index of the areas, use cases, behaviours and files, flagging retired requirements so the page shows them only when History is on.

### SwRS-MDOKFSTUDIO-DELIV-012

- Old: When a maintainer builds the Pages site, the build SHALL write one social picture for the index of the viewer and one for each feature category, give each page of the viewer the Open Graph and Twitter tags that point to the picture of its category (the index's own picture on the index), with its own share title and a description without inline-code backticks or link syntax, and give the requirements.html page the tags of the index.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write a social picture for the viewer index and each feature category, and give each page the Open Graph and Twitter tags that point to the picture of its category, with its own share title and description.

### SwRS-MDOKFSTUDIO-DELIV-013

- Old: When a maintainer builds the Pages site, every page and every social picture SHALL use the cream palette of the extension, every page SHALL carry the one site header (the logo and the links Home, Contributing, How we ship, How we test, Gallery, Videos, Performance and Requirements, plus the breadcrumb on the requirements pages), and no page SHALL have a dark palette, a prefers-color-scheme dark rule or a theme switch, and every table SHALL span the width of its column with its headers aligned left, scrolling in its own box when it is wider than the column.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL give every page and social picture the cream palette of the extension and every page the one site header, with no dark palette or theme switch, and every table the width of its column.

### SwRS-MDOKFSTUDIO-DELIV-014

- Old: When a maintainer builds the Pages site and a use case (StRS) has a Use case diagram section holding a Mermaid fence, the build SHALL draw the diagram as an inline SVG in the site's colours on the page of the use case, under the user need, readable without JavaScript, and SHALL stop with the use case id and Mermaid's message when a fence cannot be drawn.
- New: When a use case has a Use case diagram section with a Mermaid fence, Markdown OKF Studio SHALL draw it as an inline SVG in the site's colours under the user need, readable without JavaScript, and stop the build naming the use case when a fence cannot be drawn.

### SwRS-MDOKFSTUDIO-DELIV-015

- Old: When a maintainer runs the requirements lint, it SHALL parse the Mermaid fence of the Use case diagram section of every StRS with the project's Mermaid, using the same section and fence as the site, and SHALL fail naming the file, the line, the StRS id and Mermaid's message for each fence that does not parse.
- New: When a maintainer runs the requirements lint, Markdown OKF Studio SHALL parse the Mermaid fence of the Use case diagram of every StRS with the project's Mermaid, and fail naming the file, line, StRS id and Mermaid's message for each fence that does not parse.

### SwRS-MDOKFSTUDIO-DELIV-016

- Old: When the reader presses Play path N on a use case map, the viewer SHALL light, in path order, every step of path N and every state at their ends, the steps and states that path N shares with other paths included, with a token in the colour of path N, and when the reader has asked for reduced motion it SHALL do nothing.
- New: When the reader presses Play path N on a use case map, Markdown OKF Studio SHALL light, in path order, every step of path N and the states at their ends, with a token in the colour of path N, and do nothing when the reader asked for reduced motion.

### SwRS-MDOKFSTUDIO-DELIV-017

- Old: When a reader types the full ID, the short ID or the bare number of a use case or a behaviour in the search of the site requirements viewer, in any case and with or without the leading zeros of its number, the page SHALL list the requirements that ID names before any other hit, and Enter SHALL open the first.
- New: When a reader types the full ID, short ID or bare number of a use case or behaviour in the viewer search, Markdown OKF Studio SHALL list the requirements that ID names before any other hit, in any case and with or without leading zeros, and open the first on Enter.

### SwRS-MDOKFSTUDIO-DELIV-018

- Old: When the build writes a use case page or a behaviour page, it SHALL name the requirements of that page by their full ID in the eyebrow, the tab title, the share title, every crumb, and the accessible name and links of the pager.
- New: When the build writes a use case page or a behaviour page, Markdown OKF Studio SHALL name the requirements of that page by their full ID in the eyebrow, tab title, share title, crumbs, and the accessible name and links of the pager.

### SwRS-MDOKFSTUDIO-DELIV-019

- Old: The release script SHALL add to each line of the Unreleased section of CHANGELOG.md the short SHA-1 of the commit on the base that added it, as the first item of the line's reference group, and SHALL write nothing when a line's commit is not on the base or the file has uncommitted changes.
- New: When the release script runs, Markdown OKF Studio SHALL add to each line of the Unreleased section of CHANGELOG.md the short SHA-1 of the commit on the base that added it, and write nothing when a line's commit is not on the base or the file has uncommitted changes.

### SwRS-MDOKFSTUDIO-DELIV-020

- Old: When a maintainer builds the Pages site, an image of a page that shows a feature clip's GIF (docs/demo-video/clips/<clip>/<clip>.gif with <clip>.webm beside it) SHALL become a looping, muted, autoplaying video of the WebM with the poster and the GIF as fallback, and the site SHALL carry the clip's WebM, GIF and poster.
- New: When a page shows a feature clip's GIF, Markdown OKF Studio SHALL turn it into a looping, muted, autoplaying video of the clip's WebM with the poster and the GIF as fallback, and carry the WebM, GIF and poster in the site.

### SwRS-MDOKFSTUDIO-DELIV-021

- Old: Each screenshot of the site gallery SHALL have the URL `gallery.html#<capture id>`, with the capture id built from the scenario and step ids, so that opening it shows that screenshot, moving to another screenshot changes it, Back and Forward show the screenshots seen, and an unknown id shows a notice and no viewer.
- New: Markdown OKF Studio SHALL give each screenshot of the site gallery its own URL, built from the scenario and step ids, that opens that screenshot, with Back and Forward showing the screenshots seen and an unknown id showing a notice and no viewer.

### SwRS-MDOKFSTUDIO-DELIV-022

- Old: When a maintainer runs the marker check, it SHALL read the scenarios of every requirement and fail, naming the file, the line, the rule and the marker, on a marker whose #S<n> fragment names a scenario its target does not declare, on a marker without a fragment on a target that declares scenarios, on a fragment on a target that declares none, on an @accepts_req outside test/integration/ (except for the StRS of the release, the site and the built VSIX) or on a SwRS, on a @tests_req StRS marker under test/integration/ that is not on the baseline, and on an @implements_req marker with a fragment.
- New: When a maintainer runs the marker check, Markdown OKF Studio SHALL read the scenarios of every requirement and fail, naming file, line, rule and marker, on a marker whose scenario fragment is not declared, missing or unexpected, or on an acceptance marker outside its bench or on a SwRS.

### SwRS-MDOKFSTUDIO-DELIV-023

- Old: When a maintainer builds the Pages site, the site build SHALL write videos.html with the presentation video first, then one card per clip folder that holds <clip>.webm. Each card is a video with controls, preload="none", no autoplay and, when the folder holds poster.png, that poster. On that page, a click on the picture of a video that is neither loaded nor started plays it.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write videos.html with the presentation video first, then one card per clip folder that holds a WebM, each a video with controls, no preload and no autoplay, a click on an unloaded picture playing it.

### SwRS-MDOKFSTUDIO-DELIV-024

- Old: When a maintainer runs `just check`, the repository check SHALL run its independent steps at the same time, write one log per step under out/reports/check/, report one line per finished step with its result and time, print the whole log of a failed step, end with a summary and the total time, and exit non-zero when a step failed or the run was interrupted.
- New: When a maintainer runs the repository check, Markdown OKF Studio SHALL run its independent steps at the same time, write one log per step, report one line per finished step, print the log of a failed step, end with a summary and the total time, and exit non-zero on a failure or an interruption.

### SwRS-MDOKFSTUDIO-DELIV-025

- Old: When a maintainer builds the Pages site, the site SHALL hold a Performance page that shows, for each KPI of the latest heavy run's kpi.json, the median time, the maximum, their ratio and whether the maximum is met.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL write a Performance page that shows, for each KPI of the latest heavy run, the median time, the maximum, their ratio and whether the maximum is met.

### SwRS-MDOKFSTUDIO-DELIV-026

- Old: When a maintainer builds the Pages site, the build SHALL render no page from a Markdown file under docs/performance/, and SHALL still render the other Markdown files of docs/.
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL render no page from a Markdown file under docs/performance/ and still render the other Markdown files of docs/.

### SwRS-MDOKFSTUDIO-DELIV-027

- Old: The embed package SHALL be named markdown-okf-schema-studio-embed, carry the version of the extension, declare no dependency and ship the project licence and a third-party notice with one entry per bundled package.
- New: Markdown OKF Studio SHALL name its embed package markdown-okf-schema-studio-embed, give it the version of the extension and no dependency, and ship the project licence and a third-party notice with one entry per bundled package.

### SwRS-MDOKFSTUDIO-DELIV-028

- Old: While the current version has no tag, the release notes check SHALL refuse release notes with no Embedding API section when docs/embed/api.d.ts differs from its content at the previous version tag.
- New: While the current version has no tag, Markdown OKF Studio SHALL refuse release notes with no Embedding API section when docs/embed/api.d.ts differs from its content at the previous version tag.

### SwRS-MDOKFSTUDIO-DELIV-029

- Old: The package SHALL declare images/logo.png, a PNG of 256 by 256 pixels, as its extension icon.
- New: Markdown OKF Studio SHALL declare images/logo.png, a square PNG, as its extension icon.

### SwRS-MDOKFSTUDIO-DELIV-030

- Old: The repository SHALL pin Node.js 24 in its .nvmrc file, resolve every package of its lock file over https from registry.npmjs.org with no user name, password or token, and depend on @plantuml/core at one exact version, 1.2026.6 or later, and not at a range.
- New: Markdown OKF Studio SHALL pin Node.js 24 in its .nvmrc file, resolve every package of its lock file over https from the official npm registry with no credential, and depend on @plantuml/core at one exact version.

### SwRS-MDOKFSTUDIO-DELIV-031

- Old: The package SHALL keep the folder out/bundle, which holds the built-in engine bundle and its licence, in the VSIX and exclude only build leftovers.
- New: Markdown OKF Studio SHALL keep the folder out/bundle, which holds the built-in engine bundle and its licence, in the VSIX and exclude only build leftovers.

### SwRS-MDOKFSTUDIO-DELIV-032

- Old: When the package step has written the VSIX, the package step SHALL scan every entry of the VSIX with the vendored gitleaks rules and the two marketplace token rules, and SHALL fail on a finding.
- New: When the package step has written the VSIX, Markdown OKF Studio SHALL scan every entry of the VSIX with the vendored gitleaks rules and the two marketplace token rules, and fail on a finding.

### SwRS-MDOKFSTUDIO-DELIV-033

- Old: When the security scan runs, the security scan SHALL run the pinned gitleaks binary on the committed files and on the unpacked VSIX, and SHALL fail on a finding that no allowance of the gitleaks configuration names by file and rule.
- New: When the security scan runs, Markdown OKF Studio SHALL run the pinned gitleaks binary on the committed files and on the unpacked VSIX, and fail on a finding that no allowance of the gitleaks configuration names by file and rule.

### SwRS-MDOKFSTUDIO-DELIV-034

- Old: When the package step has written the VSIX, the package step SHALL fail and name each entry of the VSIX that matches no pattern of the package content allowlist.
- New: When the package step has written the VSIX, Markdown OKF Studio SHALL fail and name each entry of the VSIX that matches no pattern of the package content allowlist.

### SwRS-MDOKFSTUDIO-DELIV-035

- Old: (new requirement)
- New: When CI runs the acceptance, visual, integration, stress and performance jobs, Markdown OKF Studio SHALL split them into shards and parts, keep the artifacts of each, and cancel the runs of a superseded pull request.

### SwRS-MDOKFSTUDIO-DELIV-036

- Old: (new requirement)
- New: When a maintainer builds the Pages site, Markdown OKF Studio SHALL list on the page of a use case each declared path with the files that test it and accept it, or its acceptance waiver and the reason.

### SwRS-MDOKFSTUDIO-DELIV-037

- Old: (new requirement)
- New: When the requirements lint runs, Markdown OKF Studio SHALL fail it on an in-force requirement whose description does not hold exactly one obligation keyword or holds more than 60 words, unless the exception list names that requirement for that rule.
