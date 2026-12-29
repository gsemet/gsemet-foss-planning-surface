# Plugin install in Claude Code gets LFS pointers and skips packages

Noted by the CR-724 install check of the plugin in Claude Code (not caused by it): some files arrive as Git LFS pointers, and packages were not installed because of `overrides`. To reproduce and decide whether users of the plugin are affected.
