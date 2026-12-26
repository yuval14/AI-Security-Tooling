#!/usr/bin/env python3
"""Independent exhaustive checker: does not import the generator or its functions."""
from pathlib import Path
from itertools import product
import hashlib, json, sys, copy
ROOT=Path(__file__).resolve().parent
FIELDS=("authenticated","authorized_role","same_tenant","valid_object","valid_request","target_match")
PATHS=("edge","direct","local")
def verify(cert):
    def need(x, why):
        if not x: raise ValueError(why)
    need(cert.get("schema")==1,"schema")
    for file,key in (("model.py","model_sha256"),("SPEC.md","spec_sha256")):
        need(cert.get(key)==hashlib.sha256((ROOT/file).read_bytes()).hexdigest(),"binding mismatch "+file)
    # Exact domain completeness; no duplicated or omitted states.
    expected={(p,)+b for p in PATHS for b in product([False,True],repeat=6)}
    seen=set(); forbidden_witness=benign_witness=0
    need(cert.get("state_count")==192 and len(cert.get("rows",[]))==192,"size")
    for row in cert["rows"]:
        s=row["state"]
        need(set(s)==set(FIELDS)|{"path"} and all(type(s[k]) is bool for k in FIELDS),"state type")
        state=(s["path"],)+tuple(s[k] for k in FIELDS)
        need(state in expected and state not in seen,"duplicate/unknown state");seen.add(state)
        b,g=row["baseline"],row["protected"]
        need(type(b) is bool and type(g) is bool,"outcome type")
        # Independent definition by explicit semantic cases, not generator function.
        illegitimate=(not s["authenticated"] or not s["authorized_role"] or not s["same_tenant"]
                      or not s["valid_object"] or not s["valid_request"])
        need(b==s["valid_request"],"baseline semantics")
        need(not (g and (illegitimate or not s["target_match"])),"safety/activation")
        if not illegitimate and s["target_match"]:
            need(g and b,"benign preservation"); benign_witness+=1
        if illegitimate and b and s["target_match"]:
            need(not g,"prevention");forbidden_witness+=1
    need(seen==expected,"incomplete domain")
    need(forbidden_witness>0 and benign_witness==3,"vacuity")
    return {"states":len(seen),"baseline_forbidden_witnesses":forbidden_witness,"benign_witnesses":benign_witness,
            "properties":["safety","benign preservation","activation binding","nonvacuity","domain completeness"]}
def main():
    cert=json.loads((ROOT/"certificate.json").read_text())
    results=verify(cert)
    rejected=[]
    # Mutation tests exercise bypass, legitimate overblocking, omission, duplicate and model/spec mismatch.
    mutations={}
    bypass=copy.deepcopy(cert)
    row=next(x for x in bypass["rows"] if x["state"]["path"]=="direct" and x["baseline"] and not x["protected"] and x["state"]["target_match"])
    row["protected"]=True;mutations["direct-path bypass"]=bypass
    deny=copy.deepcopy(cert);next(x for x in deny["rows"] if x["protected"])["protected"]=False;mutations["benign overblock"]=deny
    omit=copy.deepcopy(cert);omit["rows"].pop();mutations["missing state"]=omit
    dup=copy.deepcopy(cert);dup["rows"][-1]=dup["rows"][0];mutations["duplicate state"]=dup
    swap=copy.deepcopy(cert);swap["model_sha256"]="0"*64;mutations["wrong model hash"]=swap
    spec=copy.deepcopy(cert);spec["spec_sha256"]="0"*64;mutations["wrong spec hash"]=spec
    mismatch=copy.deepcopy(cert);next(x for x in mismatch["rows"] if not x["state"]["target_match"] and all(x["state"][k] for k in FIELDS[:-1]))["protected"]=True;mutations["stale target activation"]=mismatch
    for label,mut in mutations.items():
        try:verify(mut)
        except ValueError:rejected.append(label)
        else:raise RuntimeError("accepted false certificate: "+label)
    results["negative_tests_rejected"]=rejected
    results["limitations"]="Finite abstract specification only. No executable guard binary, actual CVE, topology verification, checker soundness theorem, timing, concurrency or production proof."
    print(json.dumps(results,indent=2))
if __name__=="__main__":
    main()
