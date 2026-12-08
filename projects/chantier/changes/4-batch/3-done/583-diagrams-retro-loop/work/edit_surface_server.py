"""CR-583: surface-server: the board's Griller and a logged-in client's command (D), and the
corrections of the audit (F), all against AGENTS.md and docs/hosts.md."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

SVG = "surface-server.svg"
TEXTS = "surface-server-texts.md"
MONO = 'font-family="ui-monospace, Menlo, monospace"'

NEW_BOXES = f"""  <rect x="320" y="596" width="600" height="84" rx="10" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.8"/>
  <text x="338" y="618" font-size="15" font-weight="700" fill="#713f12">🔥 The board's Griller, a headless run the server starts</text>
  <g font-size="12.5" fill="#334155">
    <text x="338" y="638">for a holder of the private key, one run per message typed in the board</text>
    <text x="338" y="654">on an item of the inbox, the backlog or 3-ready only; it writes only in that CR's folder</text>
    <text x="338" y="670">on a host where it is implemented, which T3 Code is not</text>
  </g>

  <rect x="320" y="692" width="600" height="84" rx="10" fill="#ffffff" stroke="#1e3a8a" stroke-width="1.8"/>
  <text x="338" y="714" font-size="15" font-weight="700" fill="#1e3a8a">💻 A logged-in client's command</text>
  <g font-size="12.5" fill="#334155">
    <text x="338" y="734">after <tspan {MONO}>chantier login</tspan>, a client's chantier command runs on the server's machine</text>
    <text x="338" y="750">behind the private key; it edits and records what it would when run locally</text>
    <text x="338" y="766">not <tspan {MONO}>serve, webui, watch, live, login, logout, gate, push</tspan> or <tspan {MONO}>help</tspan></text>
  </g>

  <g font-size="12.5" fill="#475569" text-anchor="middle" font-style="italic">
    <text x="620" y="802">The server never edits a batch itself: only a logged-in client's command does.</text>
    <text x="620" y="820">It messages no session: the Griller's run gets a fixed brief and the words typed.</text>
  </g>
"""

OLD_STATEMENT = """  <text x="620" y="614" font-size="12.5" fill="#475569" text-anchor="middle" font-style="italic">The server never edits a batch and never messages an agent.</text>
"""

OLD_DESC_PLAN = (
    "the server reads it and edits only the backlog and the configuration, "
    "through the CLI's own commands, never a batch."
)
NEW_DESC_PLAN = (
    "the server reads it and, on its own, edits only the backlog and the configuration, "
    "through the CLI's own commands, never a batch; besides, its Griller writes in one CR's folder, "
    "and a logged-in client's command changes what it would when run locally."
)

OLD_DESC_JOBS = "within 5 minutes of a change. It reads the files cheaply:"
NEW_DESC_JOBS = (
    "within 5 minutes of a change. For a holder of the private key it also starts the board's Griller, "
    "a headless run on an item of the inbox, the backlog or 3-ready only, which writes only in that CR's "
    "folder, on a host where it is implemented (T3 Code is not one); and it runs, on its own machine and "
    "behind the private key, the command of a client logged in with chantier login (any but serve, webui, "
    "watch, live, login, logout, gate, push and help). It never edits a batch itself, only such a command "
    "does, and it messages no session: the Griller's run gets a fixed brief and the words typed. "
    "It reads the files cheaply:"
)

OLD_DESC_WATCH = (
    "Each session's watcher subscribes to the events of its project, reads only that project's "
    "journal lines and wakes its session."
)
NEW_DESC_WATCH = (
    "Each session's watcher subscribes to the events of its project, gets only that project's "
    "journal lines and wakes its session; the Chief of Staff's also reads the open batch's record."
)

OLD_DESC_HUB = "which reads the forge read-only at most every 20 s"
NEW_DESC_HUB = (
    "which reads the forge read-only at most every 20 s, while a client is subscribed "
    "(or always, when started with --forge-always),"
)

edits = [
    (SVG, 'viewBox="0 0 1240 850" width="1240" height="850"', 'viewBox="0 0 1240 1040" width="1240" height="1040"'),
    (SVG, '<rect width="1240" height="850" fill="#f8fafc"/>', '<rect width="1240" height="1040" fill="#f8fafc"/>'),
    (SVG, 'width="640" height="530" rx="14"', 'width="640" height="728" rx="14"'),
    (SVG, "· one process, four jobs", "· one process, six jobs"),
    (
        SVG,
        "at most every 20 s, and only while a client is subscribed; runs no git, messages no agent",
        "at most every 20 s, while a client is subscribed (or --forge-always); runs no git, messages no agent",
    ),
    (SVG, OLD_STATEMENT, NEW_BOXES),
    (SVG, 'width="220" height="110" rx="10" fill="#e0e7ff"', 'width="220" height="140" rx="10" fill="#e0e7ff"'),
    (
        SVG,
        """    <text x="1012" y="212">reads only its project's</text>
    <text x="1012" y="228">journal lines (events topic),</text>
    <text x="1012" y="244">and wakes its session</text>
""",
        """    <text x="1012" y="212">gets only its project's</text>
    <text x="1012" y="228">journal lines (events topic),</text>
    <text x="1012" y="244">and wakes its session; the</text>
    <text x="1012" y="260">Chief of Staff's also reads</text>
    <text x="1012" y="276">the open batch's record</text>
""",
    ),
    (SVG, '<line x1="620" y1="642" x2="620" y2="688"', '<line x1="620" y1="840" x2="620" y2="886"'),
    (
        SVG,
        '<text x="634" y="670" font-size="12.5" fill="#475569">reads the files, appends journal lines, edits the backlog</text>',
        '<text x="634" y="868" font-size="12.5" fill="#475569">reads the files, appends journal lines, edits the backlog and the configuration</text>',
    ),
    (SVG, '<rect x="300" y="690" width="640"', '<rect x="300" y="888" width="640"'),
    (SVG, '<text x="320" y="718"', '<text x="320" y="916"'),
    (SVG, '<text x="320" y="745">', '<text x="320" y="943">'),
    (SVG, '<text x="320" y="765">', '<text x="320" y="963">'),
    (
        SVG,
        '<text x="320" y="785">the server reads it and edits only the backlog and the configuration,</text>',
        '<text x="320" y="983">on its own the server edits only the backlog and the configuration;</text>',
    ),
    (
        SVG,
        '<text x="320" y="805">through the CLI\'s own commands</text>',
        '<text x="320" y="1003">also: its Griller in one CR\'s folder, and a logged-in client\'s command</text>',
    ),
]

for name in (SVG, TEXTS):
    edits += [
        (name, OLD_DESC_PLAN, NEW_DESC_PLAN),
        (name, OLD_DESC_HUB + " and", NEW_DESC_HUB + " and"),
        (name, OLD_DESC_JOBS, NEW_DESC_JOBS),
        (name, OLD_DESC_WATCH, NEW_DESC_WATCH),
    ]

edits += [
    (TEXTS, "· one process, four jobs", "· one process, six jobs"),
    (
        TEXTS,
        "at most every 20 s, and only while a client is subscribed; runs no git, messages no agent",
        "at most every 20 s, while a client is subscribed (or --forge-always); runs no git, messages no agent",
    ),
    (
        TEXTS,
        """```md
The server never edits a batch and never messages an agent.
```
""",
        """```md
🔥 The board's Griller, a headless run the server starts

for a holder of the private key, one run per message typed in the board
on an item of the inbox, the backlog or 3-ready only; it writes only in that CR's folder
on a host where it is implemented, which T3 Code is not
```

```md
💻 A logged-in client's command

after chantier login, a client's chantier command runs on the server's machine
behind the private key; it edits and records what it would when run locally
not serve, webui, watch, live, login, logout, gate, push or help
```

```md
The server never edits a batch itself: only a logged-in client's command does.
It messages no session: the Griller's run gets a fixed brief and the words typed.
```
""",
    ),
    (
        TEXTS,
        """reads only its project's
journal lines (events topic),
and wakes its session
""",
        """gets only its project's
journal lines (events topic),
and wakes its session; the
Chief of Staff's also reads
the open batch's record
""",
    ),
    (
        TEXTS,
        "reads the files, appends journal lines, edits the backlog\n```",
        "reads the files, appends journal lines, edits the backlog and the configuration\n```",
    ),
    (
        TEXTS,
        """the server reads it and edits only the backlog and the configuration,
through the CLI's own commands
""",
        """on its own the server edits only the backlog and the configuration;
also: its Griller in one CR's folder, and a logged-in client's command
""",
    ),
]

if __name__ == "__main__":
    apply(edits)
