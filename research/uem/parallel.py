import json,itertools

def G(b):
 n=1
 for x in b:n=257*n+x+1
 return n

def D(n):
 if type(n)!=int or n<1:raise ValueError('code')
 b=[]
 while n>1:n,r=divmod(n-1,257);b.append(r)
 if n!=1:raise ValueError('code')
 return bytes(reversed(b))

def laws():
 for r in itertools.count():
  for a in range(-r,r+1):
   for b in range(-r,r+1):
    if max(abs(a),abs(b))==r:yield [a,b]

def solve(worlds,budget):
 pool=list(itertools.islice(laws(),budget)); history=[]; active=pool[:]
 for world in worlds:
  removed=[p for p in active if any(p[0]*x+p[1]!=y for x,y in world)]
  history.append(removed);active=[p for p in active if p not in removed]
 return dict(budget=budget,worlds=worlds,remaining=active,removed=history,status='UNIQUE_IN_PREFIX' if len(active)==1 else 'AMBIGUOUS' if active else 'NO_MATCH_IN_PREFIX')

def encode(c):return G(json.dumps(c,sort_keys=True,separators=(',',':')).encode())

if __name__=='__main__':
 from verifier import verify
 cases={'single':[[[0,1]]],'complementary':[[[0,1]],[[1,3]]],'duplicate':[[[0,1]],[[0,1]]],'conflict':[[[0,1]],[[0,2]]]}
 report={}
 for k,w in cases.items():
  c=solve(w,25);assert verify(w,25,c);assert json.loads(D(encode(c)))==c
  assert not verify(w,25,{**c,'remaining':[[999,999]]})
  report[k]=c
 assert [len(c['remaining']) for c in report.values()]==[5,1,5,0]
 for n in range(256):assert D(G(bytes([n])))==bytes([n])
 print(json.dumps(report,indent=2))
