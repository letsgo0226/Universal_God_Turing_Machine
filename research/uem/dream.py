"""Finite synthetic worlds; no claims about actual dreams."""
from itertools import permutations
from parallel import encode,D
import json

def solve(n, observations):
    if type(n) is not int or not 1<=n<=5: raise ValueError('domain')
    if any(len(o)!=4 or any(type(v) is not int for v in o) or not(0<=o[0]<3 and 0<=o[1]<3 and 0<=o[2]<n and 0<=o[3]<n) for o in observations): raise ValueError('observation')
    # Shared latent labels; world zero fixes the gauge.
    p=list(permutations(range(n)))
    pool=[(tuple(range(n)),a,b) for a in p for b in p]
    def predict(f,i,j,x): return f[j].index(f[i][x])
    active=list(range(len(pool))); removed=[]; mirror=[]
    for i,j,x,y in observations:
        bad=[k for k in active if predict(pool[k],i,j,x)!=y]
        removed.append(bad); rejected=set(bad); active=[k for k in active if k not in rejected]
        mirror.append(active[0] if active else None)
    return dict(n=n,observations=observations,remaining=active,removed=removed,mirror=mirror,law=[list(p) for p in pool[active[0]]] if active else None,status='UNIQUE' if len(active)==1 else 'AMBIGUOUS' if active else 'INCONSISTENT')
