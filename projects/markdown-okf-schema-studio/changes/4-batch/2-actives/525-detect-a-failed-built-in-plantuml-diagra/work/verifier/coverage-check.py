# Verifier's coverage check of the corpus against DIAG-032 at the commit (rows 123-135, Known issues 144,145,148,149,150),
# the fixture, the Chromium test, the start kinds and the 44 themes. Reads a results.json; ignores extra_ cases.
import json, sys, re, collections, itertools
R = json.load(open(sys.argv[1], encoding="utf8"))
C = {c["id"]: c for c in R["cases"] if not c["id"].startswith("extra_")}
ids = set(C)
print("cases:", len(C), "| themes in results:", len(R["themes"]), "| engine:", R["engine"], "| commit:", R["commit"])
kind = lambda c: R["renders"][c + "@light"]["truth"]
cnt = collections.Counter((C[i]["group"], kind(i).split(" ")[2] if kind(i).startswith("error") else "-") for i in ids)
print("per group/kind (per mode):", dict(sorted(cnt.items())))
miss = []
def need(label, lst):
    m = [i for i in lst if i not in ids]
    print(f"{label}: {len(lst)-len(m)}/{len(lst)} present", ("MISSING " + str(m[:8])) if m else "")
kinds = ["banner", "unsupported", "json", "yaml", "ebnf"]
need("row 123 banner forms", ["base_banner","s1_class_body","s1_empty","s1_sketchy_outline","s1_option_handwritten","s1_skinparam_handwritten"])
need("row 124 unsupported words", ["base_unsupported"] + [f"s2_{w}" for w in "board bpm chen chronology crash def dot files flow git gitgraph hcl latex sprites wire".split()])
need("row 125", ["base_json","base_yaml","s3_json5","s3_jsonc","s3_yaml5","s3_yamlc"])
need("row 126", ["base_ebnf","s4_ebnf2","s4_ebnfx"])
need("row 127 chars U+0001..U+0020 (U+000A, U+000D end a line)", [f"s5_char_U{n:04X}" for n in range(1, 0x21) if n not in (10, 13)] + ["s5_char_U00A0"])
need("row 127 comment", [f"s5_comment_{k}" for k in ("json","yaml","ebnf")])
need("row 127 start words", [f"s5_word_{w}_{e}" for w in ("JSON5","json_x","jsonyaml","EBNF123") for e in ("end","noend")])
need("row 127 not start", ["s5_neg_backslash","s5_neg_upper","s5_neg_space"] + [f"s5_neg_{c}_{p}" for c in ("U200B","U0085","U0000") for p in ("start","comment")] + [f"s5_neg_{c}_comment" for c in ("U2003","U3000","UFEFF","U202F")])
need("row 128", [f"s6_{c}_{f}" for c in ("U2003","U3000","UFEFF","U202F") for f in ("json_valid","uml_valid","json","yaml","ebnf","json_spaces")])
need("row 129", ["s7_puml_start","s7_puml_comment"])
need("row 130 more than message", [f"s8_{k}_{f}" for k in kinds for f in "title blueprint style_background skinparam_background sketchy_shapes header legend title_header_legend_blueprint before_comment before_block_comment before_theme before_option before_variable before_skinparam before_front_matter before_blank before_comment_blank".split()])
need("row 131", [f"s9_{k}_title" for k in kinds if k != "unsupported"] + ["s9_unsupported_title"] + [f"s9_{k}_{x}" for k in kinds for x in ("comment","comment_before")])
places = "json_value yaml_value title json_title note message salt creole mindmap_root wbs_root mainframe header footer legend caption comment terminal special ebnf_comment".split()
have = sorted({re.match(r"r_(.+?)_(banner|unsupported|json|yaml|ebnf)$", i).group(1) for i in ids if re.match(r"r_(?!hand|style|other|suffix).+_(banner|unsupported|json|yaml|ebnf)$", i)})
print("row 132 places present:", have, "| spec places missing from corpus:", [p for p in places if p not in have])
need("row 132 hand and style", [f"r_hand_{h}_{k}" for h in ("sketchy_outline","option_handwritten","skinparam_handwritten") for k in kinds] + [f"r_style_{k}" for k in kinds])
need("row 133", [f"r_other_{x}" for x in "uml_json yaml_json json_yaml uml_ebnf json_ebnf".split()])
need("row 134", [f"r_suffix_{x}" for x in "json5 yamlx ebnf2 uml5 salt5".split()])
need("row 135 include", [f"inc_{k}_{s}" for k in ("uml","json","yaml","ebnf") for s in ("first","memory","changed")])
need("KI148 a..k", [f"k148a_{k}_{p}" for k in ("json","yaml") for p in ("legend","header","footer")] + ["s9_unsupported_title","k148b_unsupported_legend"] + [f"k148c_empty_{x}" for x in ("variable","log","if","procedure")] + [f"k148d_{k}" for k in kinds] + [f"k148e_{x}" for x in "banner banner_title json yaml ebnf_terminal ebnf_title ebnf_comment".split()] + [f"k148f_{k}" for k in kinds] + [f"k148g_{k}_{p}" for k in kinds for p in ("plain","variable")] + [f"k148h_{k}" for k in kinds] + [f"k148i_{k}_{p}" for k in kinds for p in ("variable","function")] + [f"k148j_{k}" for k in kinds] + [f"k148k_{k}" for k in kinds])
need("KI149", [f"k149_participant_{x}" for x in ("banner","unsupported")] + [f"k149_{f}_{k}" for f in ("variable_twice","function_twice","joined") for k in kinds] + [f"inc_alarm_{k}_{s}" for k in ("uml","ebnf") for s in ("first","memory")] + [f"k149_escape_{e}_{k}" for e in ("u","entity") for k in kinds] + ["k149_terminals_ebnf","k149_split_json","k149_split_yaml","k149_strings_ebnf","k149_strings_json","k149_strings_uml"])
need("KI145 empty @startuml drawn", [f"k145_empty_{x}" for x in "skinparam style scale theme_plain title header footer caption legend mainframe".split()] + [f"k148c_empty_{x}_drawn" for x in "title legend header footer caption mainframe".split()])
need("KI150, KI144", ["k150_double_semicolon","k144_yaml_flow_open","k144_yaml_flow_map_open"])
need("valid per kind", [f"valid_{x}" for x in "chart creole ebnf gantt json mindmap nwdiag packetdiag project regex salt uml wbs yaml".split()])
fix = [i for i in ids if i.startswith("fix_")]; cf = [i for i in ids if i.startswith("chtfail_")]; cd = [i for i in ids if i.startswith("chtdrawn_")]
print("fixture entries:", len(fix), "| chtfail:", len(cf), "| chtdrawn:", len(cd))
print("fixture fail/drawn:", collections.Counter(C[i]["group"] for i in fix))
themes = R["themes"]; print("themes:", len(themes))
per = collections.Counter()
for t in themes:
    for i in ids:
        if i.startswith(f"theme_{t}_"): per[t] += 1
print("cases per theme (min,max):", min(per.values()), max(per.values()), "| themes with cases:", len(per))
for t in themes[:0]: pass
tk = collections.Counter(re.match(r"theme_.+?_(fail_banner|fail_unsupported|fail_json|fail_yaml|fail_ebnf|inside_unsupported|drawn_uml|drawn_json|drawn_yaml|drawn_ebnf|empty|writes_\w+)$", i).group(1) for i in ids if i.startswith("theme_"))
print("theme case kinds:", dict(tk))
