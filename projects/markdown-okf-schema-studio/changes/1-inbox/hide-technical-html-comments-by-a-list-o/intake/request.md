# Hide technical HTML comments by a list of prefixes in settings

Setting that hides technical HTML comments by prefix (GitHub issue #828).

A user setting holds a list of prefixes. An HTML comment whose trimmed text starts with one of them
shows no comment chip in Studio. Example: `markspec:` hides `markspec:begin`, `markspec:end` and
`markspec:end-list`.

Source: https://github.com/gsemet/markdown-okf-schema-studio/issues/828
Owner's request, 2026-12-27: file it in the running batch.
