"""Edit one field of one CR in the scratch project's batch record (a prepared state, as the
tests' World.edit does). Usage: edit_record.py <batch.json> <cr> <field> <json value>"""
import json, sys
path, cr, field, value = sys.argv[1:]
data = json.loads(open(path, encoding="utf-8").read())
c = next(x for x in data["crs"] if x["id"] == cr)
print(f"{cr}.{field}: {c.get(field)!r} -> {json.loads(value)!r}")
c[field] = json.loads(value)
open(path, "w", encoding="utf-8").write(json.dumps(data))
