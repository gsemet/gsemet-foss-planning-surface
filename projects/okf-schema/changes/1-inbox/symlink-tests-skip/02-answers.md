# Answers

Short name: `symlink-skip`

1. symlink-skip-Q1: **When to skip.** A: only when creating a symlink is refused (a probe at test-session start); the Linux, macOS and Windows CI jobs keep running them.
2. symlink-skip-Q2: **Skip message.** A: the cause and both remedies (on Windows: enable Developer Mode or use an elevated session).
3. symlink-skip-Q3: **Where the rule lives.** A: one shared helper used by every test file that creates symlinks.
Destination: running batch batch-02.
