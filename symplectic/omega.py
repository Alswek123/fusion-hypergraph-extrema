"""Independent row-sum tests for the recursive fusions. Python 3.10+, NumPy."""
from itertools import combinations
from collections import Counter
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

def matrix(r):
    """Return s times O for Q(u,v)=u.v, s=2^r."""
    s=1<<r
    n=s*s
    out=np.zeros((n+1,n+1),np.int32)
    chars=np.array([(-1)**((x>>r)&x).bit_count() for x in range(n)], np.int32)
    # Restrict the left argument of the dot product to its r bits.
    assert chars.sum()==s
    y=np.arange(n)
    out[:-1,:-1]=chars[y[:,None]^y[None,:]]
    out[-1,-1]=s
    return out

def norm(P):
    return tuple(sorted(tuple(sorted(S)) for S in P))

def test(A,parts):
    P=norm(parts)
    assert sorted(x for S in P for x in S)==list(range(len(A)))
    sums=np.column_stack([A[:,S].sum(axis=1,dtype=np.int32) for S in P])
    row=np.ascontiguousarray(sums).view(np.dtype((np.void,sums.dtype.itemsize*len(P)))).ravel()
    distinct,idx=np.unique(row,return_inverse=True)
    assert len(distinct)==len(P)
    cells={}
    for i,b in enumerate(idx.ravel()):
        cells.setdefault(int(b),[]).append(i)
    return norm(cells.values())

def best(r,reverse=False):
    """Take D the first two coordinate axes in the low r bits."""
    if r==0:
        return [(0,1)]
    if r==1:
        return [(0,1,4),(2,3)]
    n=4**r
    P=[]
    for x in range(n):
        v=(x>>r)&3
        if v:
            # displacement L(v) for the anisotropic matrix or its transpose
            h=([0,3,2,1] if reverse else [0,1,3,2])[v]
            if x < (x^h):
                P.append((x,x^h))
    def lift(t):
        if t==n//16:
            return [n]
        a=t% (1<<(r-2))
        b=t>>(r-2)
        return [(a<<2)+(b<<(r+2))+j for j in range(4)]
    for S in best(r-2,reverse):
        P.append(tuple(i for t in S for i in lift(t)))
    return P

def small_omega():
    # At N=16 loss <=10 forces four elements in the Omega block
    # and pairs on the remainder by the elementary support bound.
    # Enumerate all 4-sets first. The partner of a potential Omega
    # block X must be the support of H 1_X. Each remaining pair
    # must cancel on that support. These tests use no recursion.
    A=matrix(2)
    V=set(range(16))
    found=set()
    tried=0
    omega=0
    for X in combinations(sorted(V),4):
        sums=A[:-1,X].sum(axis=1)
        if not set(sums)<={0,4}:
            continue
        Y=np.flatnonzero(sums)
        assert len(Y)==4
        omega+=1
        valid={(x,y) for x,y in combinations(sorted(V-set(X)),2)
               if np.all(A[Y,x]+A[Y,y]==0)}
        def cover(U):
            if not U:
                yield ()
                return
            x=min(U)
            for y in sorted(U-{x}):
                if (x,y) in valid:
                    for R in cover(U-{x,y}):
                        yield ((x,y),)+R
        for R in cover(V-set(X)):
            tried+=1
            P=norm(R+(X+(16,),))
            M=np.column_stack([A[:,S].sum(axis=1) for S in P])
            if len(np.unique(M,axis=0))==len(P):
                assert test(A,test(A,P))==P
                found.add(P)
    assert len(found)==120 and norm(best(2)) in found
    print("N=16 eligible Omega sets",omega,"candidates",tried,"fusions",len(found))

def singles(r):
    A=matrix(r)
    n=len(A)-1
    # Exhaust all single mergers in V. A partition with Omega joined
    # and T retained also needs the extra zero row on T.
    count=0
    for t in range(n+1):
        for T in combinations(range(n),t):
            k=len({tuple(A[i,j] for j in T) for i in range(n)})
            assert (k==t+1)==(t in (0,1,n-1))
            if 1<=t<n:assert k>t
            count+=1
    print("single-merger complements",count)

if __name__=='__main__':
    for r in range(6):
        A=matrix(r)
        P=best(r)
        assert test(A,P)==norm(best(r,True))
        n=4**r
        assert len(P)==(2*n)//5+1
        print("N",n,"loss",n+1-len(P),"block sizes",sorted(Counter(map(len,P)).items()))
    small_omega()
    singles(2)
    print("OMEGA_PASS")
