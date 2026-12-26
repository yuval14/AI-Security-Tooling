#!/usr/bin/env python3
"""Finite abstract guard model. No actual product, CVE, exploit, or production patch."""
from itertools import product
from pathlib import Path
import json, hashlib
ROOT=Path(__file__).resolve().parent
PATHS=("edge", "direct", "local")
BITS=("authenticated","authorized_role","same_tenant","valid_object","valid_request","target_match")
def states():
    for path, bits in product(PATHS, product((False,True), repeat=len(BITS))):
        yield dict(zip(("path",)+BITS, (path,)+bits))
def baseline(s):
    # Model a defect: syntactically valid requests can cause the protected effect.
    return s["valid_request"]
def patched(s):
    # A scoped guard at every modeled entry path; mismatch blocks activation.
    if not s["target_match"]:
        return False
    return all(s[x] for x in BITS[:-1])
def generate():
    rows=[dict(state=s, baseline=baseline(s), protected=patched(s)) for s in states()]
    result={"schema":1,"scope":"finite Boolean abstract authorization model, 3 modeled paths",
            "state_count":len(rows),"model_sha256":hashlib.sha256((ROOT/"model.py").read_bytes()).hexdigest(),
            "spec_sha256":hashlib.sha256((ROOT/"SPEC.md").read_bytes()).hexdigest(),"rows":rows}
    (ROOT/"certificate.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    generate()
