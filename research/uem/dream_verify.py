"""Separate exhaustive verifier, using direct maps rather than latent labels."""
from itertools import permutations,product
from math import factorial

def verify(n,obs,c):
    if not 1<=n<=5 or c.get('n')!=n or c.get('observations')!=obs:return False
    ps=list(permutations(range(n))); groups=[[] for _ in obs]; survivors=[]
    for k,(a,b) in enumerate(product(ps,repeat=2)):
        f=(tuple(range(n)),a,b)
        maps={(i,j):tuple(next(y for y in range(n) if f[j][y]==f[i][x]) for x in range(n)) for i,j in product(range(3),repeat=2)}
        if any(maps[j,l][maps[i,j][x]]!=maps[i,l][x] for i,j,l,x in product(range(3),range(3),range(3),range(n))):return False
        fail=next((t for t,(i,j,x,y) in enumerate(obs) if maps[i,j][x]!=y),None)
        if fail is None:survivors.append(k)
        else:groups[fail].append(k)
    active=set(range(factorial(n)**2)); mirror=[]
    for g in groups:
        active.difference_update(g);mirror.append(min(active) if active else None)
    for g in reversed(groups):
        if active.intersection(g):return False
        active.update(g)
    law=None
    if survivors:
        a,b=divmod(survivors[0],len(ps));law=[list(range(n)),list(ps[a]),list(ps[b])]
    return active==set(range(factorial(n)**2)) and c.get('remaining')==survivors and c.get('removed')==groups and c.get('mirror')==mirror and c.get('law')==law and c.get('status')==('UNIQUE' if len(survivors)==1 else 'AMBIGUOUS' if survivors else 'INCONSISTENT')
