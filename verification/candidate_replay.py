from fractions import Fraction as F
import random
def raw(p,L): return tuple(sum(a*x for a,x in zip(row,p))+b for row,b in L)
def clip(p): return tuple(max(F(0),x) for x in p)
def interp(a,b,t): return tuple(x+t*(y-x) for x,y in zip(a,b))
def split(a,b,L):
    a,b=raw(a,L),raw(b,L)
    roots={F(0),F(1)}
    for u,v in zip(a,b):
        if u*v<0: roots.add(u/(u-v))
    z=[clip(interp(a,b,t)) for t in sorted(roots)]
    return list(zip(z,z[1:]))
def line(a,b):
    if a[0]==b[0]: return 1,a[0],F(0)
    v=(b[1]-a[1])/(b[0]-a[0])
    return 0,v,a[1]-v*a[0]
def merge(s):
    groups={}; out=[]
    for a,b in s:
        if a==b: out.append((a,b));continue
        k=line(a,b)
        groups.setdefault(k,[]).append(tuple(sorted((a,b))))
    for spans in groups.values():
        spans.sort()
        a,b=spans[0]
        for c,d in spans[1:]:
            if c>b: out.append((a,b));a,b=c,d
            else: b=max(b,d)
        out.append((a,b))
    return out,len(groups)
def reach(initial,layers,use_merge):
    spans=[initial]
    for k,L in enumerate(layers,1):
        spans=[t for a,b in spans for t in split(a,b,L)]
        if use_merge:
            spans,n=merge(spans)
            assert n<=1+2*k and len(spans)<=1+2*k*k
    return spans
def limits(s,coeff):
    y=[sum(a*b for a,b in zip(p,coeff)) for ab in s for p in ab]
    return min(y),max(y)
r=random.Random(3281)
for k in range(800):
    def rand(): return F(r.randrange(-4,5),r.randrange(1,5))
    init=tuple(tuple(rand() for _ in range(2)) for _ in range(2))
    L=[[(tuple(rand() for _ in range(2)),rand()) for _ in range(2)] for _ in range(r.randrange(1,12))]
    s=reach(init,L,True); t=reach(init,L,False)
    for c in ((1,0),(0,1),(rand(),rand())):
        assert limits(s,c)==limits(t,c)
tent= [((F(2),F(0)),F(0)),((F(2),F(0)),F(-1))]
fold= [((F(1),F(-2)),F(0)),((F(0),F(0)),F(0))]
assert limits(reach(((F(0),F(0)),(F(1),F(0))),[tent,fold]*100,True),(1,0))==(0,1)
print("800 exact rational comparisons and 100 repeated tent folds passed.")
