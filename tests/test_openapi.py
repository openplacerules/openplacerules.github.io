"""OpenAPI 3.1 check for the static API (/api/v1/).

1. web/api/v1/openapi.json is a valid OpenAPI 3.1 document (official OAS 3.1 JSON Schema, vendored in
   tests/vendor/oas-3.1-schema.json) and every component schema is a valid JSON Schema 2020-12.
2. Every path's response schema matches the files the build writes: all index/list/country files,
   every place file and every near tile.
"""
import glob, json, os, subprocess, sys, tempfile
import jsonschema
from jsonschema import Draft202012Validator

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = json.load(open(os.path.join(ROOT, "web", "api", "v1", "openapi.json")))
oas = json.load(open(os.path.join(ROOT, "tests", "vendor", "oas-3.1-schema.json")))

Draft202012Validator.check_schema(oas)
errs = sorted(Draft202012Validator(oas).iter_errors(spec), key=lambda e: list(e.path))
for e in errs:
    print("OPENAPI", "/".join(map(str, e.path)), e.message[:200])
assert not errs, "openapi.json is not a valid OpenAPI 3.1 document"
assert spec["openapi"].startswith("3.1.")
for name, s in spec["components"]["schemas"].items():
    Draft202012Validator.check_schema(s)

out = tempfile.mkdtemp(prefix="pr-openapi-")
import atexit, shutil
atexit.register(shutil.rmtree, out, True)
env = dict(os.environ, SITE_URL="https://openplacerules.org")
subprocess.run(["node", os.path.join(ROOT, "scripts", "build_static.js"), out], check=True, env=env, capture_output=True)
subprocess.run(["node", os.path.join(ROOT, "scripts", "build_growth.js"), out], check=True, env=env, capture_output=True)
api = os.path.join(out, "api", "v1")

def validator_for(path_key):
    ref = spec["paths"][path_key]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
    # The OpenAPI document is the schema resource, so "#/components/schemas/..." refs resolve inside it.
    return Draft202012Validator({"$ref": ref, "components": spec["components"]})

checks = {
    "/index.json": [os.path.join(api, "index.json")],
    "/places.json": [os.path.join(api, "places.json")],
    "/places/{id}.json": sorted(glob.glob(os.path.join(api, "places", "*.json"))),
    "/countries.json": [os.path.join(api, "countries.json")],
    "/countries/{cc}.json": sorted(glob.glob(os.path.join(api, "countries", "*.json"))),
    "/near/index.json": [os.path.join(api, "near", "index.json")],
    "/near/{lat}/{lng}.json": sorted(glob.glob(os.path.join(api, "near", "*", "*.json"))),
}
assert set(checks) == set(spec["paths"]), "every documented path is checked"
total = fail = 0
for key, files in checks.items():
    v = validator_for(key)
    assert files, key
    for f in files:
        total += 1
        doc = json.load(open(f))
        for e in v.iter_errors(doc):
            fail += 1
            if fail <= 20:
                print("MISMATCH", key, os.path.relpath(f, api), "/".join(map(str, e.path)), e.message[:160])
# a wrong document must fail, so the schemas are not vacuous
assert not validator_for("/near/{lat}/{lng}.json").is_valid({"version": "v1"})
assert not validator_for("/places.json").is_valid(dict(json.load(open(os.path.join(api, "places.json"))), places=[{"id": "x"}]))
print(f"openapi check: valid OpenAPI {spec['openapi']}, {len(spec['paths'])} paths, {total} files, {fail} mismatches")
sys.exit(1 if fail else 0)
