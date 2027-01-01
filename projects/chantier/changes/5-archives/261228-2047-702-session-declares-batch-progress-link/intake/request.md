# A session declares where its batch's progress can be read

A session declares where its batch's progress can be read

Request of the G3code session (a custom T3 Code UI), relayed on 2026-12-28 as asked by the user. Priority left to the user. Not grilled.

Need: in G3code, the thread of a Chief of Staff shows the running batch's % by itself, with no click or setting. The session writes in its thread where the progress is; G3code finds the declaration and reads the Board (API v1: `board.get` every minute, `project.state` once per batch).

Declaration, asked format: one line, a bare address (no Markdown link, no code block):
- the Board's read-only link (the `read-only:` one, `?k=<read_key>`), never the private link;
- then `&p=<project id>`, or `&p=*` for a session that follows every project of the surface;
- then the fragment `#t3progress`.

When: at the opening of a batch, and when a session takes or takes back the seat with a batch running; again if the address, port or key changes (the thread's last declaration wins); not at each report.

Points:
- a Board listening on the network gives the network address; one listening locally gives the local one;
- preferably the CLI prints the ready line, so the model does not compose it;
- no example key and no fake declaration in a reply of the thread;
- with no running Board or no read key, write nothing.

Acceptance: after a batch opens, the thread holds a declaration whose address opens the project's page read-only in a browser.
