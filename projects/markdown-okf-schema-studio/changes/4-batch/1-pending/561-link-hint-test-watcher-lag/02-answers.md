# Answers (Chief of Staff, autonomous)

1. Re-render inside the waitFor (refresh command at most once a second until the link resolves), as recommended.
2. Use the temporary, uncommitted 3 s delay patch as the proof; no committed hook, no src/ change.
3. The product gap (preview not refreshed when a link target is created outside the editor) is not part of this CR; filed as a separate P3 idea later.
