"""Generate a public synthetic checkpoint; no network, credentials or private data."""
import json
from parallel import solve as affine
from verifier import verify as verify_affine
from dream import solve
from dream_verify import verify
def checkpoint():
    w=[[[0,1]],[[1,3]]]
    a=affine(w,25)
    obs=[[0,1,0,1],[1,2,1,2]]
    d=solve(3,obs)
    if not verify_affine(w,25,a) or not verify(3,obs,d):
        raise RuntimeError("certificate failure")
    return {"schema":1,"synthetic":True,"affine":a,"dream":d,"publication":"review_required"}
if __name__=="__main__":
    print(json.dumps(checkpoint(),sort_keys=True))
