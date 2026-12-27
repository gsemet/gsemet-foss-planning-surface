"""How many chantier commands the kit's reader and this study's reader find, and shell calls that name the CLI yet hold none."""
from lib import *
for g, agents in everything().items():
    for role in ("cr-driver", "stack-driver", "foreman"):
        T = [t for a in agents if a["role"] == role for c in a["calls"] for t in c["tools"] if t["command"]]
        print(g, role, "kit", sum(t["kit"] for t in T), "study", sum(len(t["chantier"]) for t in T), "shell calls naming the CLI with no command found",
              sum(1 for t in T if not t["chantier"] and re.search(r"chantier(?:\.py)?[\"']?\s+(?:--\w+\s+\S+\s+)*(note|phase|brief|next|help|ship|gate|push|status|lease|round|handback)\b|\$\{?C\w*\}?[\"']?\s+(note|phase|brief|next|help|ship|gate|push|status|lease|round|handback)\b", t["command"])))
