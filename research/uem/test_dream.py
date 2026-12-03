from dream import solve,encode,D
from dream_verify import verify
from itertools import permutations,product
import json
cases=0;tamper=0
for n in range(1,4):
 for a,b in product(permutations(range(n)),repeat=2):
    obs=[[0,j,x,f.index(x)] for j,f in [(1,a),(2,b)] for x in range(n)]
    c=solve(n,obs);assert c['status']=='UNIQUE' and verify(n,obs,c)
    assert json.loads(D(encode(c)))==c
    assert solve(n,obs+[obs[0]])['remaining']==c['remaining']
    assert solve(n,obs+[obs[0]])['law']==c['law']
    for key,val in [('remaining',[]),('law',None),('mirror',[]),('removed',[]),('status','INCONSISTENT')]:
        assert not verify(n,obs,{**c,key:val});tamper+=1
    cases+=1
examples={'empty':[], 'complementary':[[0,1,0,1],[1,2,1,2]], 'duplicate':[[0,1,0,1],[0,1,0,1]], 'cycle_conflict':[[0,1,0,1],[1,2,1,2],[0,2,0,0]]}
report={k:solve(3,v) for k,v in examples.items()}
assert [len(c['remaining']) for c in report.values()]==[36,4,12,0]
for k,c in report.items():assert verify(3,examples[k],c)
open('dream_certificate.json','w').write(json.dumps(report,indent=2))
print(f'PASS: {cases} exhaustive latent configurations, {tamper} tamper rejections, 4 scenario certificates; roundtrip and duplicate fixed-point checks for every configuration')
