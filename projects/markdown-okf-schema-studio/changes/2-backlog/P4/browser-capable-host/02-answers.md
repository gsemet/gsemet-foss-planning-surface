# Answers

Short name: `web-host`

Source: issue https://github.com/gsemet/markdown-okf-schema-studio/issues/413. Related: 2-backlog/P4/studio-render-in-claude-desktop (blocked).

Found at grill (main 011f0f5e): the issue's lot 1 is nearly delivered: no `fs`, `child_process` or `crypto` import and no sync file access left in src/core and src/session; NODE_DEBT holds only src/core/path/hostPath.ts (the path shim's module); commits 2271e89f (WebCrypto) and 7b8339e9 (one path module). Lots 2 to 5 remain.

## Series 1 (2026-12-01)

1. web-host-Q1, first step: "Pas maintenant met ça de côté". Set aside: no CR runs now; stays in the inbox, grilled in part.
2. web-host-Q2, first host: "A. Banc autonome d'abord". When it resumes: the standalone harness (a fake parent over MemoryFileSystem: Playwright tests, a GitHub Pages demo) before T3 Code.
