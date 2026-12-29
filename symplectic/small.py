"""N=16. Exhaustion through loss eight. Run with Python 3.10+ and NumPy.

Uses the translation lemma and singleton bound, but no classification
of the admissible orbit types to generate candidates. The test is always
the number of distinct row sums on blocks. Omega must be a singleton
by the support argument and is suppressed throughout.
"""
from collections import Counter
from itertools import product, combinations
from functools import lru_cache
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions')
V = tuple(range(16))

def Q(x):
    return ((x & (x >> 1)) & 5).bit_count() % 2

def B(x,y):
    return Q(x ^ y) ^ Q(x) ^ Q(y)

def span(xs):
    D = {0}
    for x in xs:
        if x not in D:
            D |= {z ^ x for z in D}
    return frozenset(D)

def flats():
    seen = {frozenset([0])}
    L = list(seen)
    for A in L:
        for v in V:
            if v not in A:
                D = A | {x ^ v for x in A}
                if D not in seen:
                    seen.add(D)
                    L.append(D)
    assert len(L)==67
    return L

def moves(P):
    return span(i ^ C[0] for C in P for i in C)

def norm(P):
    return tuple(sorted(tuple(sorted(C)) for C in P))

def shadow(P):
    # Each entry is (1 - sign)/2. Block sizes are common to all rows.
    cells = {}
    for y in V:
        key = tuple(sum(Q(y ^ x) for x in C) for C in P)
        cells.setdefault(key, []).append(y)
    return norm(cells.values())

def invariant(D):
    F = [w for w in V if not any(B(w,d) for d in D)]
    @lru_cache(None)
    def orbits(x):
        # A block through x lies in x+D. Include all its F-translates.
        rest = [x ^ h for h in D if h]
        for m in range(1<<len(rest)):
            S = [x]+[v for i,v in enumerate(rest) if m>>i&1]
            C = {tuple(sorted(u ^ z for u in S)) for z in F}
            U = {x for R in C for x in R}
            if len(U) == len(C)*len(S):
                yield_cost = len(U)-len(C)
                options[x].append((tuple(C),U,yield_cost))
        return options[x]
    options = [[] for x in V]
    def rec(free,P,cost):
        if not free:
            if moves(P)==D:
                yield norm(P)
            return
        for R,U,k in orbits(min(free)):
            if cost+k<=8 and U<=free:
                yield from rec(free-U,P+R,cost+k)
    yield from rec(set(V),(),0)

def matchings(L):
    if not L:
        yield ()
        return
    for j in range(1,len(L)):
        for R in matchings(L[1:j]+L[j+1:]):
            yield ((L[0],L[j]),)+R

def full_direction_check():
    # D=V has <=1 singleton. Loss <=8 leaves a perfect matching,
    # or one singleton and one triple together with six pairs.
    # By translations and transitivity of Sp on nonzero vectors,
    # assume the edge 01, or singleton 0 and a triple through 1.
    Qarray=np.array([[Q(x^y) for y in V] for x in V],dtype=np.uint32)
    def test(R, singleton):
        # R indices the 16 labels in consecutive blocks. Use two bits
        # for each count of negative signs (block size at most three).
        rows = np.zeros((len(R),16),dtype=np.uint32)
        for j in range(16):
            slot = (0 if j==0 else max(1,j//2)) if singleton else j//2
            rows += Qarray[R[:,j]] << (2*slot)
        rows.sort(axis=1)
        ok = np.flatnonzero((rows[:,1:] != rows[:,:-1]).sum(axis=1)==7)
        for i in ok:
            T = tuple(map(int,R[i]))
            P = (((T[0],),T[1:4]) if singleton else ())
            P += tuple(T[j:j+2] for j in range(4 if singleton else 0,16,2))
            assert len(shadow(P))==8
            assert len(moves(P))<16, P
    reps=0
    # Batch by the second pair. Apply a fixed perfect-matching list
    # on 12 positions to the remaining labels in increasing order.
    pattern = np.array(list(matchings(tuple(range(12)))),dtype=np.uint8).reshape(-1,12)
    R = np.empty((len(pattern),16),dtype=np.uint8)
    for j in V[3:]:
        tail = [v for v in V[3:] if v!=j]
        M = np.asarray(tail)[pattern]
        R[:,:4] = [0,1,2,j]
        R[:,4:] = M
        test(R,False)
        reps += len(R)
    assert reps==135135
    print('full D, perfect matching representatives',reps)
    reps=0
    for j,k in combinations(V[2:],2):
        tail = [v for v in V[2:] if v not in (j,k)]
        R[:,:4] = [0,1,j,k]
        R[:,4:] = np.asarray(tail)[pattern]
        test(R,True)
        reps+=len(R)
    assert reps==945945
    print('full D, singleton/triple representatives',reps)

def affine_pair(P):
    f = {x:C[0]^C[-1]^x for C in P for x in C}
    g = [f[x]^f[0] for x in V]
    return all(g[x^y]==(g[x]^g[y]) and B(x,y)==B(g[x],g[y]) for x,y in product(V,repeat=2))

def inspect(P,E):
    assert shadow(E)==P
    assert moves(E)==moves(P)
    m,n=max(map(len,P)),max(map(len,E))
    if m<=2 and n<=2:
        assert affine_pair(P)
        return 'affine'
    D=moves(P)
    assert len(D)==4
    F = [x for x in V if not any(B(x,v) for v in D)]
    if m==n==3:
        assert len(D.intersection(F))==1
        singles=[C[0] for C in P if len(C)==1]
        assert len(singles)==4
        assert all(len(C)==1 or frozenset(x^C[0] for x in C)<D for C in P)
        return 'triple'
    assert D.issubset(F)
    if m==2:
        assert n==4
        return 'reverse'
    assert m==4
    single=next(C[0] for C in P if len(C)==1)
    special=next(C[0] for C in P if len(C)==4)
    for C in P:
        if len(C)==1:
            assert C[0]^single in F
        elif len(C)==4:
            assert all(x^C[0] in D for x in C)
        else:
            assert len(C)==2
            assert B(C[0]^C[1],C[0]^(special if n==4 else single))==0
    return 'exceptional' if n==4 else 'forward'

def main():
    full_direction_check()
    found=set()
    checked=Counter()
    tally=Counter()
    for D in flats():
        if len(D)==16:
            continue
        for P in invariant(D):
            checked[len(D)] += 1
            E=shadow(P)
            if len(P)==len(E):
                assert P not in found
                found.add(P)
                tally[16-len(P),inspect(P,E)]+=1
    print('proper D candidates by size of D',sorted(checked.items()))
    for (loss,name),number in sorted(tally.items()):
        print('loss',loss,name,number)
    assert tally=={(0,'affine'):1,(4,'affine'):30,(6,'affine'):240,
        (7,'exceptional'):180,(8,'affine'):105,(8,'triple'):80,
        (8,'forward'):180,(8,'reverse'):180}
    print('PARTITION_PASS',len(found))

if __name__=='__main__':
    main()
