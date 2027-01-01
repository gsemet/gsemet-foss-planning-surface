# Release 1.19.0: retro

| What cost time | Root cause | Process fix (proposed) |
| --- | --- | --- |
| Open VSX refused the publication after the Marketplace and GitHub had 1.19.0 | The publisher account has no signed Eclipse publisher agreement, as the registry's message says. Why it was accepted for earlier versions was not checked | Check the Open VSX publisher agreement before the version PR is merged |
| The single `just preflight` failed on `out/site-cards` | Filed in the inbox; waived by the owner for 1.19.0 only | The filed fix |
