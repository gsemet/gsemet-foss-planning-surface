# Review skill: watch Markdown files and react to the user's comments

Source: the owner's request (01-request.md, 2026-12-09). A skill `review` that monitors the files the agent edited or was pointed to, blocks on a portable Python script (run with `uv`, inline metadata if needed) until a file changes (about 10 s after the last change), then reacts. Default mode reacts in the agent chat; `inline` mode answers inside the Markdown file in the Studio comment syntax through a CLI the skill ships. After each reaction it waits again for user feedback. `argument-hint:` offers the options.
