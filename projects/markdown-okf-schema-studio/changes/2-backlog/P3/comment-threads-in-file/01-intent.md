# Review comment threads and range anchors stored in the Markdown file
issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/604

GitHub issue 604, by the owner, who asked on 2026-12-03 to grill it and implement it directly. It
takes over this backlog item of 2026-11-27.

Today review threads live in `<name>.comments.json`, anchored by line, quote, prefix and suffix. The
Markdown and that file drift apart when a plain editor or an agent rewrites the document, and an
agent cannot work with them without special tools. This change makes the Markdown file the source of
truth: hidden HTML-comment markers delimit the commented range, and a hidden HTML comment below the
passage holds the thread, its resolution state and its messages. Ordinary Markdown readers show
neither. For the user, commenting works as before.

Settled in the grill ([02-answers.md](02-answers.md)):

- one format, the issue's `COMMENT` form, for range comments and for what `<!-- THREAD` does today;
  the old `THREAD` comments are still read;
- no migration command: existing `.comments.json` threads are still displayed, the file is no longer
  a place to write new threads; the first action on such a thread moves it into the Markdown and
  removes it from the JSON file;
- `preview.showComments`, on by default, turns the whole feature on or off (off: no display and no
  creation, the file untouched);
- a comment is written like any Studio edit, into the open document, saved by the user or autosave;
- code blocks, diagrams and tables are anchored around the whole block; comments on a part of them
  are a separate item (`comments-on-a-part-of-a-diagram-an-image`).

The issue's expected behaviour stands for the rest (orphaned threads with a diagnostic and never
re-attached silently, message text that cannot close the metadata block or render as HTML, edits of
only the relevant ranges that never overwrite a concurrent external save). Where an answer differs
from the issue (its migration path), the answer wins.

The writing skill, the user documentation and the requirements change with it.
