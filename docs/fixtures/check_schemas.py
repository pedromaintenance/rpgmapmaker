"""Validação documental independente; não integra o editor."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

root = Path(__file__).resolve().parents[1]
schemas = {p.name.removesuffix(".schema.json"): json.loads(p.read_text(encoding="utf-8"))
           for p in (root / "schemas").glob("*.schema.json")}
registry = Registry().with_resources((s["$id"], Resource.from_contents(s)) for s in schemas.values())
for schema in schemas.values():
    Draft202012Validator.check_schema(schema)
cases = json.loads((root / "fixtures" / "cases.json").read_text(encoding="utf-8"))["cases"]
failed = []
for case in cases:
    validator = Draft202012Validator(schemas[case["schema"]], registry=registry)
    actual = validator.is_valid(case["instance"])
    ok = actual == case["expected"]["structural"]
    print(case["id"], "PASS" if ok else "FAIL")
    if not ok:
        failed.append(case["id"])
print(f"{len(cases)-len(failed)}/{len(cases)} expectativas satisfeitas")
raise SystemExit(bool(failed))
