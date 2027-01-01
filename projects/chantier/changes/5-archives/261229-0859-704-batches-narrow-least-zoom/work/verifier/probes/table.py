import json
import sys

for line in open(sys.argv[1], encoding="utf-8"):
    if not line.startswith("{"):
        print(line.rstrip())
        continue
    m = json.loads(line)
    if "down" in m:
        print(f"{m['lang']} {m['win']} down-inView={m['down']} z={m['z']} stored={m['stored']}")
        continue
    w = sorted(set(m["widths"]))
    print(
        f"{m['lang']} {m['win']} s{m['step']} box={m['box']} inView={m['inView']} w={w} sum={m['sumInView']} "
        f"cut={len(m['cut'])} z={m['z']} st={m['stored']} zoom={m['zoom']['out']}/{m['zoom']['in']} H={m['headH']} "
        f"L={m['headLines']} figs={[f for f in m['figs'] if not f[1] or f[2] != 'shown']} other={m['headOtherCut']} "
        f"bands={list(m['bands'].values())} off={m['progressMidOff']}/{m['view']} pv={m['progressVisible']} "
        f"lines={m['maxLines']} burst={m['burstSeen']}/{m['bursts']} chip={m['chipSeen']}/{m['chipAfterIcon']} "
        f"dots={m['legend']['dots']}{'' if m['legend']['moreShown'] else '(hidden)'} lg={m['legend']['shown']} "
        f"side={m['sideScroll']} BAD={ {k: v for k, v in m['bad'].items()} }"
    )
    if m.get("step") == 0:
        print("    perCol", m["perCol"], "namesCut", m["namesCut"], "titleHolds", m["titleHolds"], "mark", m["mark"])
