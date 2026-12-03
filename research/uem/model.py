from fractions import Fraction

def run(n, observations):
    if type(n) is not int or not 1 <= n <= 4096: raise ValueError('domain')
    states = list(range(n)); trace = []
    for mask, value in observations:
        if type(mask) is not int or mask < 0 or value not in (0,1): raise ValueError('observation')
        removed = [x for x in states if (x & mask).bit_count()%2 != value]
        trace.append(removed)
        states = [x for x in states if x not in removed]
    return dict(n=n, observations=observations, remaining=states, removed=trace,
                status='SOLVED' if len(states)==1 else 'UNRESOLVED' if states else 'INCONSISTENT')

def verify(n, observations, c):
    if c.get('n') != n or c.get('observations') != observations: return False
    expected = [x for x in range(n) if all(sum(int(b) for b in bin(x & m)[2:])%2==v for m,v in observations)]
    if c.get('remaining') != expected: return False
    if c.get('status') != ('SOLVED' if len(expected)==1 else 'UNRESOLVED' if expected else 'INCONSISTENT'): return False
    groups = c.get('removed', [])
    if len(groups)!=len(observations): return False
    for i,(m,v) in enumerate(observations):
        if groups[i] != [x for x in range(n) if all((x&a).bit_count()%2==b for a,b in observations[:i]) and (x&m).bit_count()%2!=v]: return False
    return sorted(expected+[x for g in groups for x in g])==list(range(n))

def choose(n, observations):
    states=run(n,observations)['remaining']
    if len(states)<=1: return None
    return min(range(1,1<<(n-1).bit_length()),key=lambda m: abs(len(states)-2*sum((x&m).bit_count()%2 for x in states)))

def test():
    count=0
    for n in range(2,33):
        for hidden in range(n):
            obs=[]
            while (m:=choose(n,obs)) is not None:
                obs.append((m,(hidden&m).bit_count()%2))
            c=run(n,obs)
            assert c['remaining']==[hidden] and verify(n,obs,c)
            assert not verify(n,obs,{**c,'remaining':[]})
            count+=1
    assert run(8,[(1,0),(1,0)])['remaining']==run(8,[(1,0)])['remaining']
    assert run(8,[(0,0)])['remaining']==list(range(8))
    assert run(8,[(1,0),(1,1)])['status']=='INCONSISTENT'
    print(f'PASS: {count} adaptive cases, {count} tamper cases, 3 counterexamples')
if __name__=='__main__': test()
