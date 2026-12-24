"""C2: a role the shipped file cannot hold (added to the prepared view) appears in "Outside the flows"."""

import copy
import json

from lib import Board

b = Board()
seen = []


def prepared(route):
    res = route.fetch()
    body = res.json()
    view = body.get("data", body)
    for host in view["hosts"].values():
        extra = copy.deepcopy(next(r for r in host["roles"] if r["role"] == "coder"))
        extra["role"] = "prepared-newcomer"
        host["roles"].append(extra)
    seen.append(True)
    route.fulfill(response=res, body=json.dumps(body))


b.page.route("**/api/v1/call/config.get", prepared)
b.open(hash_="&transport=http")
print("prepared view served:", bool(seen))
for host in ("t3code", "claude", "copilot"):
    b.host(host)
    roles = [r["role"] for r in b.view()["hosts"][host]["roles"]]
    for flow in ("specify", "build", "study", "deliver", "outside"):
        cards = b.page.locator(f'[data-flow="{flow}"] [data-role-card]').evaluate_all(
            "els => els.map(e => e.dataset.roleCard)"
        )
        if flow in ("study", "outside"):
            print(host, flow, cards)
    every = b.page.locator("[data-role-card]").evaluate_all("els => els.map(e => e.dataset.roleCard)")
    print(host, "newcomer cards:", every.count("prepared-newcomer"), "| all cards:", len(every),
          "| board's own roles:", len(roles), "| study-driver:", "study-driver" in every)
b.focus("prepared-newcomer")
print("editor of the newcomer:", " ".join(b.text('[data-flow="outside"] .ed').split())[:90])
print("page errors:", b.errors)
b.close()
