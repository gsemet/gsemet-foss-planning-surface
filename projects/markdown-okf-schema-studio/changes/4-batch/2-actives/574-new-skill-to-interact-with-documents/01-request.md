i want a skill /writing-for-markdown-okf-studio:review which will monitor file changes (the agent edit some files or point to some files), and will block on a python script (portable, with uv, using ineline metadata if needed) until a change is made in a file (with a delay of ~10s) to react and see if the change is a comment or a remark and ask in the chat.

`/writing-for-markdown-okf-studio:review` by default react and ask questions in the current agent chat. It can choose to continue to monitor the file , do what the user asked in comment (research, update, fix typos,...) or leave.

`/writing-for-markdown-okf-studio:review inline` directly respond in the markdown file, respecting the comment syntax (the agent uses a cli provided by the skill to write inside the markdown). After reaction it will wait again for user feedback. use `argument-hint:` to give possible argument options.
