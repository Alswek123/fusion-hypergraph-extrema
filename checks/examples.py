"""Independent finite tests for the single-set and simultaneous fusion results."""
from itertools import combinations
from math import comb

def certificate(d,pts,label):
    n=len(pts)
    C=[[label(u,v) for v in pts] for u in pts]
    cells=[[[j for j in range(n) if C[i][j]==a] for a in range(d+1)] for i in range(n)]
    B=[[sum(1<<j for j in c) for c in row] for row in cells]
    P={}
    for i in range(n):
        for j in range(n):
            t=tuple(tuple((x&y).bit_count() for y in B[j]) for x in B[i])
            assert P.setdefault(C[i][j],t)==t
    assert len(P)==d+1
    def fuses(T):
        # Multiply ALL pairs of relations in the proposed fused basis.
        T=set(T)
        blocks=[(i,) for i in range(d+1) if i not in T]+[tuple(T)]
        for A in blocks:
            for B in blocks:
                if len({sum(P[c][x][y] for x in A for y in B) for c in T})!=1:return False
        return True
    def partition_fuses(parts):
        parts = [(0,)] + parts
        for A in parts:
            for B in parts:
                for T in parts:
                    if len({sum(P[c][x][y] for x in A for y in B) for c in T}) != 1:
                        return False
        return True
    return fuses, partition_fuses

def partitions(n):
    if n==0:
        yield []
        return
    for pi in partitions(n-1):
        yield pi+[(n,)]
        for i in range(len(pi)):
            yield pi[:i]+[pi[i]+(n,)]+pi[i+1:]
def exception():
    d=5
    f=(0,1,3,6,7,4,5,2)
    pts=[(u,x) for u in range(8) for x in range(8)]
    def product(u,v):
        def rot(u):return ((u<<1)&7)|(u>>2)
        return (rot(u)&rot(rot(v)))^(rot(v)&rot(rot(u)))
    def label(pt,qt):
        u,x=pt;v,y=qt
        if pt==qt:return 0
        if u==v:return 3
        if x^y==product(u,v):return 1
        if ((u^v)&(x^y)).bit_count()%2==0:return 2
        if x^y==f[u]^f[v]:return 4
        return 5
    fuses, partition_fuses=certificate(d,pts,label)
    triples=[x for x in combinations(range(1,6),3) if fuses(x)]
    print('Exceptional example on 64 vertices',triples)
    assert triples==[(1,2,3),(1,2,4),(1,2,5),(3,4,5)]

    checked = accepted = 0
    for parts in partitions(d):
        model = any(1 in P and 2 in P for P in parts) or ((1,) in parts and (2,) in parts)
        assert model == partition_fuses(parts)
        checked += 1
        accepted += model
    assert checked == 52 and accepted == 20
    print("64 vertices, all partitions checked",checked,"fusions",accepted)

def check_graph(d,p=7):
    # Labels 0 = diagonal, 1..d-1 = direction groups, d = cross-copy.
    pts=[(b,x,y) for b in range(2) for x in range(p) for y in range(p)]
    def label(u,v):
        b,x,y=u; c,s,t=v
        if b!=c:return d
        if (x,y)==(s,t):return 0
        slope=p if x==s else (t-y)*pow((s-x)%p,-1,p)%p
        return 1+slope%(d-1)
    fuses, partition_fuses=certificate(d,pts,label)
    n=len(pts)
    assert not fuses((1,d))
    counts=[]
    for k in range(2,d-1):
        ok=[S for S in combinations(range(1,d+1),k) if fuses(S)]
        assert len(ok)==comb(d-1,k) and all(d not in S for S in ok)
        counts.append(len(ok))
    print('Direct construction',d,'vertices',n,'counts for 2 through d-2',counts)


def odd_example():
    # Brouwer-Pasechnik distance relations, with distance 3 split as in
    # van Dam, Koolen and Xiong (arXiv:2604.06538, section 5.2).
    from itertools import product
    L=list(product(range(3),repeat=3))
    phi=(0,5,7,12,19,11,26,15,22,18,10,14,4,8,24,16,21,2,9,25,20,23,13,3,6,1,17)
    assert sorted(phi)==list(range(27))
    def sub(u,v):
        return tuple((x-y)%3 for x,y in zip(u,v))
    def cross(u,v):
        return tuple((u[(j+1)%3]*v[(j+2)%3]-u[(j+2)%3]*v[(j+1)%3])%3 for j in range(3))
    dif=[[sub(u,v) for v in L] for u in L]
    ortho={(u,v) for u in L for v in L if sum(x*y for x,y in zip(u,v))%3==0}
    assert all((dif[x][y],dif[phi[x]][phi[y]]) not in ortho for x,y in combinations(range(27),2))
    cr=[[cross(u,v) for v in L] for u in L]
    def label(p,r):
        u,x=p
        v,y=r
        if u==v: return 0 if x==y else 3
        h=dif[y][x]
        if h==cr[u][v]:return 1
        if (dif[v][u],h) in ortho:return 2
        if h==dif[phi[v]][phi[u]]:return 4
        if h==dif[phi[u]][phi[v]]:return 5
        return 6
    fuses,check=certificate(6,list(product(range(27),repeat=2)),label)
    checked=accepted=0
    for parts in partitions(6):
        model=any(1 in P and 2 in P for P in parts) or ((1,) in parts and (2,) in parts)
        assert model==check(parts)
        accepted+=model
        checked+=1
    assert checked==203 and accepted==67
    counts=[sum(fuses(S) for S in combinations(range(1,7),k)) for k in range(2,7)]
    assert counts==[7,8,7,4,1]
    print("729 vertices, all partitions checked",checked,"fusions",accepted,"level counts",counts)

if not __debug__:
    raise RuntimeError("Use Python without -O")
exception()
odd_example()
for n in range(5,10):
    check_graph(n)


"""Independent finite checks of pair-deletion gluing and the exterior inequalities."""
from itertools import combinations
from fractions import Fraction
from math import comb

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0

# Build all proposed local hypergraphs using exact edge masks on ambient k-sets.
# Backtrack on deletions checking every restriction to a two-vertex deletion.
for k in range(3,7):
    d=2*k
    V=set(range(d))
    edges=list(map(set,combinations(range(d),k)))
    bit=[1<<i for i in range(len(edges))]
    def mask(fn):
        return sum(m for e,m in zip(edges,bit) if fn(e))
    miss=[mask(lambda e:i not in e) for i in V]
    pairs={p:mask(lambda e:len(e.intersection(p))!=1) for p in combinations(range(d),2)}
    models=[]
    for x in range(d):
        poss={miss[x]&miss[y] for y in V-{x}}
        poss.update(miss[x]&m for p,m in pairs.items() if x not in p)
        models.append(sorted(poss))
    found=[]
    def append(x=0,known=0,ones=0):
        if x==d:
            found.append(ones)
            return
        for M in models[x]:
            if not (known&miss[x]&(ones^M)):
                append(x+1,known|miss[x],ones|M)
    append()
    assert len(found)==comb(d,2) and set(found)==set(pairs.values())
    print("two-deletion gluing",d,k,len(found),"global graphs, all pair patterns")

checks=0
for k in range(3,31):
    for d in range(2*k,3*k+6):
        M=C(d-2,k)+C(d-2,k-2)
        gap=Fraction(M,C(d,k))-Fraction(k-1,2*k-1)
        assert gap==Fraction(k*(d-2*k+1)*(d-2*k),(2*k-1)*d*(d-1))
        for a in range(2*k-1,d-2):
            b=d-a
            total=0
            for f in range(min(k,b-2)+1):
                x,y,z=(C(a,k-f-j) for j in range(3))
                max_possible=1 if f==k else max(x,2) if f==k-1 else max((x if f!=1 else 0)+z,y)
                assert max_possible<=x+z and (f!=1 or max_possible<x+z)
                total+=max_possible*C(b-2,f)
            assert total<M
            checks+=1
print("strict exterior upper bounds verified",checks)

print("CHECKS_COMPLETE")
