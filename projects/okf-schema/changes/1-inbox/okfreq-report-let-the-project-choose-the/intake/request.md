# okfreq report: let the project choose the home-page example

Requested by the Markdown Studio CoS (relayed 2026-12-23; it says the owner answered 'Réglage dans okfreq').

The requirements report home page (okfreq/html_pages.py:_example, chosen in okfreq/html_model.py around line 859, as of 0.20.0) takes the first active SwRS with scenarios, code and tests as 'A real example'. Let the project choose it:
1. A setting naming the example requirement id (fall back to today's rule when unset or unusable).
2. The two marker excerpts syntax-coloured, with the file's line numbers and the marker line highlighted.

Why: markdown-okf-schema-studio had this before moving to the okfreq 0.20 report and lost it. Its follow-up CR waits for the release that carries it: tell the Studio CoS (thread 0bbfdcd2-8d70-41c5-811d-b96c7506e217) the version when it is out. Priority and scheduling are the owner's.