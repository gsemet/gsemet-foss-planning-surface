# Two crafted documents still stall or crash the preview parser

Two crafted documents still stall the preview, noted by CR-729 and not fixed there: a heading after many unclosed note fences (parser, mystUnclosedFences.ts) takes minutes and then fails, and a very large number of nested emphasis markers on one line overflows. No exact reproduction is written in this public repository before the fix ships.
