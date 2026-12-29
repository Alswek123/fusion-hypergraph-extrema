"""Enumerate mixed templates on 5-9 labels. Python 3.10+, standard library."""
from itertools import combinations, permutations
from math import comb, factorial
from random import Random
from decide import obstruction

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def witness(p,t):
    n=p+2*t+int(p>=4 or (p,t)==(3,1))
    if n<5:
        return []
    if t==0:
        return [(0,i+1) for i in range(p)]
    if p==3 and t==1:
        return [(0,1,2),(0,3),(1,4),(2,5)]
    if p>=4:
        return ([(j,j+1,t+1+j) for j in range(t)] +
                [(0,2*t+1+j) for j in range(p-2)] +
                [(t,n-2),(n-2,n-1)])
    if p==0:
        return [(j,(j+1)%t,t+j) for j in range(t)]
    return ([(0,1)] + [(j,(j+1)%(t+1),t+j) for j in range(1,t+1)] +
            [(2,2*t+1+j) for j in range(p-1)])

def check(d):
    V=tuple(range(d))
    faces=[s for k in (2,3) for s in combinations(V,k)]
    bit={t:1<<j for j,t in enumerate(faces)}
    def encode(rows):
        r=0
        for e in rows:
            r|=bit[tuple(sorted(e))]
        return r
    def both(S):
        return [s for k in (2,3) for s in combinations(S,k)]
    def path(S):
        return [S[i:i+k] for k in (2,3) for i in range(len(S)-k+1)]
    def rest(S):
        return tuple(j for j in V if j not in S)
    def generate():
        for j in V:
            yield "A",encode(both(rest((j,))))
        for xy in combinations(V,2):
            yield "B",encode([s for s in faces if (xy[0] in s)==(xy[1] in s)])
        for o in permutations(V):
            if o[0]<o[-1]:
                yield "P",encode(path(o))
        for J in combinations(V,3):
            O=rest(J)
            for ij in combinations(J,2):
                yield "C",encode(both(J)+both(O)+[ij+(v,) for v in O])
            for order in permutations(O):
                yield "D",encode(list(combinations(J,2))+
                    list(combinations(J+(order[0],),3))+path(order))
        for k in range(4,d//2+1):
            for A in combinations(V,k):
                if 2*k==d and 0 not in A: continue
                yield "E"+str(k),encode(both(A)+both(rest(A)))
    reps={}
    seen=set()
    for name,mask in generate():
        assert mask not in seen
        seen.add(mask)
        reps.setdefault(name,mask)
    ecount=sum(comb(d,j) for j in range(4,d-3))//2
    assert len(seen)==(d+comb(d,2)+factorial(d)//2+3*comb(d,3)+
                       factorial(d)//6+ecount)
    for name,mask in reps.items():
        assert sum(mask&h==mask for h in seen)==1,name
    def test(code,expect):
        tests=[tuple(v+1 for v in e) for e in faces if bit[e]&code]
        ans=obstruction(d,tests)
        assert bool(ans)==expect,(d,tests,ans)
        if not ans:return
        k,args=ans
        def interval(e,o):
            return set(e)<=set(o) and max(map(o.index,e))-min(map(o.index,e))==len(e)-1
        for e in tests:
            S=set(e)
            if k=="A": assert args not in e
            elif k=="B":assert (args[0] in e)==(args[1] in e)
            elif k=="P":assert interval(e,args)
            elif k=="C":assert S<=set(args) or S.isdisjoint(args) or (len(e)==3 and set(args[:2])<=S)
            elif k=="D":
                J,o=args
                assert S<=set(J) or interval(e,o) or (len(e)==3 and S<=set(J)|{o[0]})
            elif k=="E":assert any(S<=set(A) for A in args)
            else:raise AssertionError(k)
    witnesses=0
    for p in range(d+1):
        for t in range(d//2+1):
            tests=witness(p,t)
            if p+2*t+int(p>=4 or (p,t)==(3,1))!=d: continue
            code=encode(tests)
            assert code.bit_count()==p+t
            assert sum(len(e)==2 for e in tests)==p
            assert all(code&h!=code for h in seen),(p,t)
            test(code,False)
            witnesses+=1
    rng=Random(d)
    count=0
    for h in reps.values():
        test(h,True)
        count+=1
        for s in faces:
            if not h & bit[s]:
                test(h|bit[s],False)
                count+=1
        for _ in range(80):
            pi=rng.sample(V,d)
            code=encode([tuple(pi[v] for v in e) for e in faces
                         if h & bit[e] and rng.randrange(4)])
            test(code,True)
            count+=1
    if d<=7:
        for _ in range(2000):
            code=encode(rng.sample(faces,rng.randrange(2,2*d)))
            test(code,any(code&h==code for h in seen))
            count+=1
    print("decision comparisons",count)
    print("labels",d,"templates",len(seen),"types up to relabelling",len(reps),
          "witnesses",witnesses)

for d in range(5,10):
    check(d)
