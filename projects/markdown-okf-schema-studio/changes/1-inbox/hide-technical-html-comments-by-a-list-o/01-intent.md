# Intent

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/828

## Why

Tools such as MarkSpec write HTML comments as technical markers. Studio shows each one as a gray
"comment" chip, which reads as review feedback. Turning `preview.showComments` off also hides the
real feedback.

## What

A user setting (working name `markdownOkfSchemaStudio.preview.hiddenComments`) holds a list of
prefixes. An HTML comment whose trimmed text starts with one of them gets no chip and no empty row.

## Behaviour

- `markspec:` hides `markspec:begin`, `markspec:end` and `markspec:end-list`.
- Case-sensitive, no wildcard syntax. A comment that only mentions the prefix further on stays.
- An empty entry is ignored.
- The list is empty by default and adds to the built-in tool comments, which stay hidden.
- TODO chips and review threads are never hidden by the list.
- Only the comment is hidden: the content between two markers stays shown.
- The Markdown source is unchanged, also after an edit in the visual editor.
- The marker stays visible in inline code and fenced code blocks.
