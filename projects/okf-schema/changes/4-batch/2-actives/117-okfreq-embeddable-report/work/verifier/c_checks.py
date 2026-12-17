import json, sys, jsonschema
from okf_schema.okfreq.html_manifest import manifest_schema
m=json.load(open(sys.argv[1],encoding="utf-8"))
jsonschema.Draft202012Validator(manifest_schema()).validate(m); print("manifest valid against manifest_schema():", sys.argv[1])
ex=json.load(open(sys.argv[2],encoding="utf-8")); print("checked-in schema == manifest_schema():", ex==manifest_schema())
