from itertools import count

def solve(target, budget):
    # Enumerate signed integers in expanding finite domains.
    for k in range(budget):
        x = 0 if k == 0 else ((k+1)//2)*(1 if k%2 else -1)
        if x*x == target:
            return dict(status='SOLVED', target=target, witness=x, rank=k)
    return dict(status='UNRESOLVED', target=target, checked=budget)

def verify(target, cert):
    # Independent witness check; no invocation of search.
    x=cert.get('witness')
    return cert.get('status')=='SOLVED' and cert.get('target')==target and type(x) is int and x*x==target

if __name__=='__main__':
    for n in range(101):
        c=solve(n*n, 2*n+1)
        assert verify(n*n,c)
        assert not verify(n*n,{**c,'witness':n+1})
    assert solve(2,1000)['status']=='UNRESOLVED'
    assert solve(100,10)['status']=='UNRESOLVED'
    print('PASS: 101 witnesses, 101 tamper rejections, 2 budget cases')
