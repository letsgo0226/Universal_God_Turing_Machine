def verify(worlds,budget,c):
 if c.get('worlds')!=worlds or c.get('budget')!=budget:return False
 # Independent finite prefix reconstruction by sorting a sufficiently large square.
 pool=sorted(([a,b] for a in range(-budget,budget+1) for b in range(-budget,budget+1)),key=lambda p:(max(map(abs,p)),*p))[:budget]
 groups=[]; remaining=[]
 for a,b in pool:
  first=next((i for i,w in enumerate(worlds) if any(a*x+b!=y for x,y in w)),None)
  if first is None:remaining.append([a,b])
  groups.append(first)
 removed=[[p for p,g in zip(pool,groups) if g==i] for i in range(len(worlds))]
 status='UNIQUE_IN_PREFIX' if len(remaining)==1 else 'AMBIGUOUS' if remaining else 'NO_MATCH_IN_PREFIX'
 return c.get('remaining')==remaining and c.get('removed')==removed and c.get('status')==status
