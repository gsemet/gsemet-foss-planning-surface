Thanks for the clear report. Accepted, as a setting rather than a fixed marker:

- A list of prefixes: an HTML comment whose text starts with one of them gets no `comment` badge in the preview. Adding `markspec:` hides `markspec:begin`, `markspec:end` and `markspec:end-list`; adding `markspec:end-list` hides only that one.
- Matching is case-sensitive.
- The list is empty by default. Ordinary comments, TODO badges and review threads keep their current behaviour.
- Your Markdown source is not changed, and the marker stays visible in code spans and code blocks.

No date yet; the pull request will be linked here.
